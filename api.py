from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class handler_class(BaseHTTPRequestHandler):
    def _set_headers(self, status=200):
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()

    def _send_errors(self, status=500):
        self.send_error(status, "Something went wrong at Server", "Server is Down")


    def do_GET(self):
        print("Path => ", self.path)
        if self.path == '/':
            self._set_headers()
            response = {"message":"This is Dictionary Data Type"}
            self.wfile.write(json.dumps(response).encode())

        elif self.path == '/health':
            self._set_headers()
            response = {"health": "Healthy"}
            self.wfile.write(json.dumps(response).encode())

        # elif self.path == "" 

        else:
            self._send_errors()



    def do_POST(self):
        if self.path == '/post':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            loaded_data = json.loads(post_data.decode('utf-8'))

            self._set_headers()
            response = {"type": "Dictionary", "data": loaded_data}
            self.wfile.write(json.dumps(response).encode())
        else:
            self._send_errors()


def run(server=HTTPServer, handler=handler_class):
    print("Starting Server")
    address = ('', 8000)
    s = server(address, handler)
    print("Server is running at port 8000")
    s.serve_forever()


if __name__ == "__main__":
    run()