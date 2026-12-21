"""NodeKit 本地面板：粘贴节点 -> 去重列表（凭据打码）-> 测速 -> 导出。仅绑定 127.0.0.1。"""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from nodekit import parse_text, dedupe, speed_test, EXPORTERS

HERE = Path(__file__).parent
PAGE = (HERE / "panel.html").read_text(encoding="utf-8") if (HERE / "panel.html").exists() else "<h1>NodeKit</h1>"
NAV = (HERE / "nav" / "index.html")


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):  # quiet
        pass

    def _send(self, body, ctype="application/json; charset=utf-8", code=200):
        data = body.encode() if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self._send(PAGE, "text/html; charset=utf-8")
        elif self.path == "/nav" and NAV.exists():
            self._send(NAV.read_text(encoding="utf-8"), "text/html; charset=utf-8")
        elif self.path == "/api/health":
            self._send(json.dumps({"ok": True, "tool": "nodekit"}))
        else:
            self._send(json.dumps({"error": "not found"}), code=404)

    def do_POST(self):
        length = int(self.headers.get("Content-Length") or 0)
        try:
            payload = json.loads(self.rfile.read(length) or b"{}")
        except json.JSONDecodeError:
            return self._send(json.dumps({"error": "bad json"}), code=400)
        nodes = dedupe(parse_text(str(payload.get("text", ""))))
        if self.path == "/api/parse":
            self._send(json.dumps({"count": len(nodes),
                                   "nodes": [n.masked() for n in nodes]}, ensure_ascii=False))
        elif self.path == "/api/speed":
            nodes = speed_test(nodes, timeout=float(payload.get("timeout", 3)))
            self._send(json.dumps({"count": len(nodes),
                                   "nodes": [n.masked() for n in nodes]}, ensure_ascii=False))
        elif self.path == "/api/export":
            fmt = payload.get("format", "clash")
            if fmt not in EXPORTERS:
                return self._send(json.dumps({"error": "bad format"}), code=400)
            self._send(EXPORTERS[fmt](nodes), "text/plain; charset=utf-8")
        else:
            self._send(json.dumps({"error": "not found"}), code=404)


def serve(port=8765):
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"NodeKit panel: http://127.0.0.1:{port}/  (Ctrl+C 停止)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    serve()
