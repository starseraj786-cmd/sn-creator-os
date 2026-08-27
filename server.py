from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json
import os
import mimetypes

BASE = Path(__file__).parent
WEB = BASE / "web"


class Handler(BaseHTTPRequestHandler):

    def send_json(self, status, payload):
        body = json.dumps(payload, separators=(",", ":")).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def serve_file(self, file_path):
        if not file_path.exists() or not file_path.is_file():
            self.send_json(404, {"error": "file not found"})
            return

        body = file_path.read_bytes()
        content_type = mimetypes.guess_type(str(file_path))[0] or "application/octet-stream"

        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path.split("?", 1)[0]

        if path == "/health":
            self.send_json(200, {"status": "ok"})
            return

        if path == "/ready":
            self.send_json(200, {"status": "ready"})
            return

        if path == "/":
            index = WEB / "index.html"

            if index.exists():
                self.serve_file(index)
            else:
                self.send_json(200, {"service": "SN CREATOR OS"})
            return

        requested = (WEB / path.lstrip("/")).resolve()

        try:
            requested.relative_to(WEB.resolve())
        except ValueError:
            self.send_json(403, {"error": "forbidden"})
            return

        if requested.is_file():
            self.serve_file(requested)
        else:
            self.send_json(404, {"error": "not found"})

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
