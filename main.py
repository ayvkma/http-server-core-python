import json
from http.server import HTTPServer, BaseHTTPRequestHandler

PORT = 8080

server_address = ('localhost', PORT)

todos = ['Watch Movies', 'Play Soccer', 'Go Shopping']

class CustomRequestHandler(BaseHTTPRequestHandler):
    def __init__(self, request, client_address, server):
        super().__init__(request, client_address, server)
        
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)      
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(todos).encode('utf-8'))
        else:
            self.send_response(404)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"error": "Not Found"}).encode('utf-8'))
    
    def do_POST(self):
        if self.path == '/add':
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length).decode('utf-8')
            body = json.loads(body)
            todos.append(body["todo"])
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"message": "Added Successfully"}).encode('utf-8'))

# HTTP Server
server = HTTPServer(server_address, CustomRequestHandler)

try:
    print(f'SERVER IS LISTENING ON PORT: {PORT}')
    server.serve_forever()
except KeyboardInterrupt:
    server.shutdown()
