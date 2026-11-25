# Document knowledge system

Run `python -m pip install -r requirements.txt`, then `PYTHONPATH=. pytest -q`.
The bundled encoder is a deterministic offline stand-in, not a semantic model.
For local embedding experiments, call `ollama_embed(text)` with Ollama running
and `nomic-embed-text` pulled. Re-ingest after changing the embedding model.
SQLite stores source IDs, text and vectors together for inspectable updates.
