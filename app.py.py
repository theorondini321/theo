import http.server
import socketserver
import os
import json
import urllib.parse

PORT = 8000
PHOTO_DIR = 'fotos'
VALID_EXTENSIONS = {'.png', '.jpg', '.jpeg', '.webp', '.gif'}

class PhotoRequestHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/photos':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.end_headers()
            try:
                files = sorted(
                    f for f in os.listdir(PHOTO_DIR)
                    if os.path.isfile(os.path.join(PHOTO_DIR, f))
                    and os.path.splitext(f)[1].lower() in VALID_EXTENSIONS
                )
            except FileNotFoundError:
                files = []

            urls = [f'{PHOTO_DIR}/{urllib.parse.quote(f)}' for f in files]
            self.wfile.write(json.dumps(urls).encode('utf-8'))
        else:
            super().do_GET()

if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    with socketserver.TCPServer(('', PORT), PhotoRequestHandler) as httpd:
        print(f'Serving project on http://localhost:{PORT}')
        httpd.serve_forever()
