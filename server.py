from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json, os
WEB=Path(__file__).parent/"web"
class Handler(BaseHTTPRequestHandler):
    def send_json(self,status,payload):
        body=json.dumps(payload,separators=(",",":")).encode()
        self.send_response(status); self.send_header("Content-Type","application/json")
        self.send_header("Content-Length",str(len(body))); self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        if self.path == '/health':
            self.send_json(200, {'status':'ok'})
        elif self.path == '/ready':
            self.send_json(200, {'status':'ready'})
        elif self.path == '/':
            self.send_json(200, {'service':'SN CREATOR OS'})
        else:
            self.send_json(404, {'error':'not found'})
    def log_message(self,*args): pass
if __name__=="__main__":
    ThreadingHTTPServer(("0.0.0.0",int(os.environ.get("PORT","8000"))),Handler).serve_forever()
