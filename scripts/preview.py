"""Preview the sites on this computer: python scripts/preview.py
Links between the sites go to the local copies instead of the live ones."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PORT = 8000


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/":
            self.send_response(302)
            self.send_header("Location", "/www/")
            self.end_headers()
            return
        page = Path(self.translate_path(path))
        if page.is_dir() and path.endswith("/"):
            page /= "index.html"
        if page.suffix != ".html" or not page.is_file():
            return super().do_GET()
        html = page.read_text(encoding="utf-8")
        for site in ("dan", "tim", "www"):
            html = html.replace(f'<a href="https://{site}.sharlay.com', f'<a href="/{site}')
            html = html.replace(f'<a class="card {site}" href="https://{site}.sharlay.com', f'<a class="card {site}" href="/{site}')
        body = html.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


print(f"Open http://localhost:{PORT}/  (Ctrl+C to stop)", flush=True)
ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
