from pathlib import Path
import sys
root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("examples/projects/agent-workflow-kit")
checks = {"PLAN.md": "acceptance", "VERIFY.md": "command", "DECISIONS.md": "decision"}
for name, term in checks.items():
    path = root / name
    ok = path.is_file() and term in path.read_text().lower()
    print(f"{'PASS' if ok else 'FAIL'} {name}: needs '{term}'")
