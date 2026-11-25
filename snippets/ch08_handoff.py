from pathlib import Path
from tempfile import TemporaryDirectory

files = {
    "PLAN.md": "# Plan\nAcceptance: preserve existing behaviour.\n",
    "VERIFY.md": "# Verify\nCommand: python3 -m unittest.\n",
    "DECISIONS.md": "# Decisions\nDecision: use the standard library.\n",
}
with TemporaryDirectory() as folder:
    root = Path(folder)
    for name, text in files.items():
        (root / name).write_text(text)
        print(f"wrote {name}")
