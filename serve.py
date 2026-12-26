import http.server
import socketserver

ROOT = r'D:\个人项目文档\video'
PORT = 8848

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def end_headers(self):
        path = self.path.split('?', 1)[0]
        if path.startswith('/assets/'):
            self.send_header('Cache-Control', 'public, max-age=31536000, immutable')
        elif path == '/' or path.endswith('.html'):
            self.send_header('Cache-Control', 'no-cache')
        super().end_headers()

    def log_message(self, fmt, *args):
        pass

with socketserver.TCPServer(('127.0.0.1', PORT), Handler) as httpd:
    print('serving', ROOT, 'on', PORT, flush=True)
    httpd.serve_forever()
