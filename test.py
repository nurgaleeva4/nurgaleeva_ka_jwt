from http.server import HTTPServer, BaseHTTPRequestHandler

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b'OK')

print("Starting server on port 8000")
HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()