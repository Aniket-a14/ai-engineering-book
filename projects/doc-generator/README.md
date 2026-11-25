# Structured document generator

Run `python -m pip install -r requirements.txt` then `PYTHONPATH=. pytest -q`.
The default model is deterministic, so no network or API key is needed. Replace
`MockModel` with a local Ollama adapter only after keeping schema validation.
