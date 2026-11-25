"""Check whether capstone evidence covers its main promises."""
checks = {
    "user task has an owner": True,
    "one end-to-end test was reproduced": True,
    "rollback was tested": False,
}
for name, verified in checks.items():
    status = "PASS" if verified else "FAIL"
    print(f"{status} | {name}")
