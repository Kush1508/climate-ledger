import http.server
import socketserver
import sys

PORT = 3003

class NoCacheHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate, max-age=0')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

class ThreadedHTTPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True

if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else PORT
    server = ThreadedHTTPServer(("", port), NoCacheHTTPRequestHandler)
    print(f"Serving at http://localhost:{port} with Threading & No-Cache")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
