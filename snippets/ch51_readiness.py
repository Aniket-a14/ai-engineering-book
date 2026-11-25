def readiness(database_ok, model_configured):
    if not database_ok:
        return "not_ready: database"
    if not model_configured:
        return "not_ready: model_config"
    return "ready"
print(readiness(True, True))
print(readiness(False, True))
