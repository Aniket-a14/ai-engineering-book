from pathlib import Path
import re, sys
path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("spec.md")
text = path.read_text() if path.exists() else """User: student taking one course\nGoal: answer from supplied course notes\n- Given a matching note, when asked a question, then show its source\n"""
checks = {
    "goal": bool(re.search(r"^Goal: .+", text, re.M)),
    "user": bool(re.search(r"^User: .+", text, re.M)),
    "acceptance": bool(re.search(r"^- Given .+ when .+ then .+", text, re.M | re.I)),
}
for name, passed in checks.items():
    print(f"{'PASS' if passed else 'FAIL'} {name}")
print("spec ready" if all(checks.values()) else "spec needs work")
