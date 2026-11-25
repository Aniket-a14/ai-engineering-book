ALLOWED = {"lookup_order", "search_notes"}

def authorise(tool_name, user_can_access):
    if tool_name not in ALLOWED:
        return False, "tool is not allow-listed"
    if not user_can_access:
        return False, "user is not authorised"
    return True, "approved for this request"

for name, access in [("lookup_order", True), ("run_shell", True), ("lookup_order", False)]:
    allowed, reason = authorise(name, access)
    print(f"{name}: {'allow' if allowed else 'deny'} ({reason})")
