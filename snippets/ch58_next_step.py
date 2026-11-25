from dataclasses import dataclass


@dataclass
class Check:
    name: str
    evidence: str
    verified: bool = False


def ready(checks):
    missing = [item.name for item in checks if not item.evidence or not item.verified]
    return "ready to review" if not missing else "needs evidence: " + ", ".join(missing)


checks = [
    Check("goal", "user and task written", True),
    Check("run", "command output saved", True),
    Check("failure", "unknown input not tried", False),
]
print(ready(checks))
