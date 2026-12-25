import http.server
import json
import os
import socketserver

class RequestHandler(http.server.BaseHTTPRequestHandler):
    def send_json(self, status, data):
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode('utf-8'))

    def do_GET(self):
        if self.path == '/health':
            self.send_json(200, {"status": "ok"})
        else:
            self.send_json(404, {"error": "Not Found"})

    def do_POST(self):
        if self.path == '/sum':
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length)
            try:
                data = json.loads(body)
                if not isinstance(data.get('numbers'), list):
                    raise ValueError("numbers must be a list")
                
                numbers = data['numbers']
                total = 0
                for n in numbers:
                    if not isinstance(n, (int, float)):
                        raise ValueError("all elements must be numbers")
                    total += n
                
                self.send_json(200, {"sum": total})
            except (json.JSONDecodeError, ValueError) as e:
                self.send_json(400, {"error": str(e)})
        else:
            self.send_json(404, {"error": "Not Found"})

def run(port=8765):
    server_address = ('', port)
    httpd = socketserver.TCPServer(server_address, RequestHandler)
    httpd.serve_forever()

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8765))
    run(port)