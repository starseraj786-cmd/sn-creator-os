def do_GET(self):
    if self.path == '/health':
        self.send_json(200, {'status': 'ok'})

    elif self.path == '/ready':
        self.send_json(200, {'status': 'ready'})

    elif self.path == '/':
        index_file = WEB / "index.html"

        if index_file.exists():
            body = index_file.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_json(404, {'error': 'index.html not found'})

    else:
        self.send_json(404, {'error': 'not found'})
