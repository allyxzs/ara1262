
"""Local-only HTTP server (127.0.0.1:12620), standard library only."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from .core import DEMO, panel
from .web import PAGINA_HTML

PORTA = 12620


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, ctype, body):
        data = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/api/health":
            self._send(200, "application/json", json.dumps({"ok": True, "agente": "ara1262", "porta": PORTA}))
        elif self.path == "/api/demo":
            self._send(200, "application/json", json.dumps(panel(DEMO)))
        else:
            self._send(200, "text/html; charset=utf-8", PAGINA_HTML)

    def do_POST(self):
        if self.path != "/api/panel":
            self._send(404, "application/json", json.dumps({"error": "not found"}))
            return
        length = int(self.headers.get("Content-Length", 0))
        try:
            data = json.loads(self.rfile.read(length) or b"{}")
        except json.JSONDecodeError:
            self._send(400, "application/json", json.dumps({"error": "invalid JSON"}))
            return
        self._send(200, "application/json", json.dumps(panel(data)))

    def log_message(self, *args):
        pass


def serve():
    print(f"ARA 1262 at http://127.0.0.1:{PORTA}")
    HTTPServer(("127.0.0.1", PORTA), Handler).serve_forever()
