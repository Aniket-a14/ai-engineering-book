import importlib.util, platform, shutil, subprocess, sys
checks = {
    "Python 3.11+": sys.version_info >= (3, 11),
    "Git available": shutil.which("git") is not None,
    "httpx installed": importlib.util.find_spec("httpx") is not None,
}
docker = shutil.which("docker")
checks["Docker service"] = bool(docker and subprocess.run([docker, "info"], capture_output=True, timeout=10).returncode == 0)
ollama = shutil.which("ollama")
if ollama:
    result = subprocess.run([ollama, "list"], capture_output=True, text=True)
    models = result.stdout if result.returncode == 0 else ""
    checks["Ollama chat model"] = "qwen3:1.7b" in models
    checks["Ollama embedding model"] = "nomic-embed-text" in models
else:
    checks["Ollama chat model"] = False
    checks["Ollama embedding model"] = False
print(f"OS: {platform.system()}")
for name, ok in checks.items():
    print(f"{'PASS' if ok else 'CHECK'} {name}")
