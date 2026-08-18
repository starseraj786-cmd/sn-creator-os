import json, threading, time, urllib.request
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
PORT=18947
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body=b'{"status":"ok"}' if self.path=='/health' else b'not found'
        self.send_response(200 if self.path=='/health' else 404)
        self.send_header('Content-Type','application/json')
        self.send_header('Content-Length',str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def log_message(self,*args): pass
httpd=ThreadingHTTPServer(('127.0.0.1',PORT),Handler)
thread=threading.Thread(target=httpd.serve_forever,daemon=True)
thread.start()
time.sleep(.1)
e={'listener_created':True,'thread_alive':thread.is_alive()}
with urllib.request.urlopen(f'http://127.0.0.1:{PORT}/health',timeout=2) as r:
    e['health_status']=r.status
    e['health_body']=r.read().decode()
httpd.shutdown(); httpd.server_close(); thread.join(2)
e['clean_shutdown']=not thread.is_alive()
print(json.dumps(e,indent=2))
