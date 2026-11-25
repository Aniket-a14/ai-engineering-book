"""User-managed local memory with provenance and a separate identity file."""
import json
import os
import sqlite3
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).parent
DB = Path(__import__("os").getenv("MEMORY_DB", str(ROOT / "memory.sqlite3")))


def connect(path=DB):
    db = sqlite3.connect(path)
    db.execute("CREATE TABLE IF NOT EXISTS memories (id INTEGER PRIMARY KEY, category TEXT, text TEXT, source TEXT, created TEXT, status TEXT DEFAULT 'active')")
    return db


def remember(text, source, category="preference", consent=False, path=DB):
    if not text.strip() or not source.strip():
        raise ValueError("text and source are required")
    if category == "sensitive" and not consent:
        raise PermissionError("explicit consent required")
    with connect(path) as db:
        db.execute("INSERT INTO memories(category,text,source,created) VALUES(?,?,?,?)",
                   (category, text.strip(), source.strip(), datetime.now(timezone.utc).isoformat()))


def update(memory_id, text, source, path=DB):
    with connect(path) as db:
        db.execute("UPDATE memories SET text=?, source=?, created=?, status='active' WHERE id=?",
                   (text.strip(), source.strip(), datetime.now(timezone.utc).isoformat(), memory_id))


def expire(memory_id, path=DB):
    with connect(path) as db:
        db.execute("UPDATE memories SET status='expired' WHERE id=?", (memory_id,))


def retrieve(query, path=DB):
    words = {word.casefold() for word in query.split() if len(word) > 2}
    with connect(path) as db:
        rows = db.execute("SELECT id,category,text,source,created FROM memories WHERE status='active' ORDER BY id DESC").fetchall()
    hits = [row for row in rows if words & set(row[2].casefold().split())]
    return hits[:3]


def answer(query, path=DB, mode="mock"):
    memories = retrieve(query, path)
    context = "\n".join(f"{row[2]} (source: {row[3]}, saved: {row[4]})" for row in memories)
    if mode == "ollama":
        identity = json.loads((ROOT / "identity.json").read_text(encoding="utf-8"))
        body = json.dumps({"model": os.getenv("OLLAMA_MODEL", "qwen3:1.7b"), "stream": False,
            "messages": [{"role": "system", "content": identity["style"] + " Use only the supplied memories and state when none apply."},
                         {"role": "user", "content": f"Question: {query}\nMemories:\n{context}"}]}).encode()
        req = urllib.request.Request("http://localhost:11434/api/chat", body, {"Content-Type": "application/json"})
        reply = json.loads(urllib.request.urlopen(req, timeout=60).read())["message"]["content"]
    else:
        reply = context or "I do not have a matching memory."
    return {"reply": reply, "memory_ids": [row[0] for row in memories]}


def forget(memory_id, path=DB):
    with connect(path) as db:
        db.execute("DELETE FROM memories WHERE id=?", (memory_id,))


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("command", nargs="?", default="show", choices=["remember", "show", "ask", "forget", "correct", "expire"])
    parser.add_argument("value", nargs="?")
    parser.add_argument("--source", default="user-stated")
    parser.add_argument("--category", default="preference")
    parser.add_argument("--mode", choices=["mock", "ollama"], default="mock")
    parser.add_argument("--consent", action="store_true")
    args = parser.parse_args()
    if args.command == "remember":
        remember(args.value or "", args.source, category=args.category, consent=args.consent)
        print("saved")
    elif args.command == "show":
        print("\n".join(f"{r[0]} | {r[2]} | {r[3]}" for r in retrieve(args.value or "")) or "no matching memories")
    elif args.command == "ask":
        print(json.dumps(answer(args.value or "", mode=args.mode), indent=2))
    elif args.command == "forget":
        forget(int(args.value))
        print("deleted")
    elif args.command == "correct":
        memory_id, text = args.value.split(" ", 1)
        update(int(memory_id), text, args.source)
        print("updated")
    else:
        expire(int(args.value))
        print("expired")


if __name__ == "__main__":
    main()
