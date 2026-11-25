import ast, csv, sys
from pathlib import Path
root = Path(sys.argv[1] if len(sys.argv) > 1 else "examples/snippets/ch09_fixture").resolve()
files = sorted(p for p in root.rglob("*") if p.is_file() and ".git" not in p.parts)
rows = []
for path in files:
    imports = []
    if path.suffix == ".py":
        try:
            tree = ast.parse(path.read_text())
            imports = sorted({n.module or "" for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)})
        except (SyntaxError, UnicodeDecodeError):
            imports = ["PARSE_ERROR"]
    rows.append((path.relative_to(root).as_posix(), ";".join(imports), "discovered", "unread", "", "", ""))
writer = csv.writer(sys.stdout, lineterminator="\n")
writer.writerow(["path", "imports", "coverage", "flag", "understood", "verification_command", "result"])
writer.writerows(rows)
print(f"TOTAL,{len(rows)}")
