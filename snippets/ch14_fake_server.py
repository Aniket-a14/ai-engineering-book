from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from time import sleep
import httpx
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/401": code, body = 401, b"bad key"
        elif self.path == "/429": code, body = 429, b"slow down"
        else: sleep(0.2); code, body = 200, b"late"
        try:
            self.send_response(code); self.end_headers(); self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError):
            pass  # The slow request's client already gave up.
    def log_message(self, *_): pass
server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_port}"
for path in ("/401", "/429"):
    r = httpx.get(base + path, timeout=1)
    print(f"{path}: HTTP {r.status_code}; retry unchanged: no")
try:
    httpx.get(base + "/slow", timeout=0.05)
except httpx.TimeoutException:
    print("/slow: client timeout")
server.shutdown(); server.server_close()
