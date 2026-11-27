from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class ServeXHandler(SimpleHTTPRequestHandler):
    server_version = "serveX/1.0"

    def __init__(self, *args, directory=None, extra_headers=None, cors=False, no_listing=False, no_cache=False, **kwargs):
        self.extra_headers = extra_headers or []
        self.cors = cors
        self.no_listing = no_listing
        self.no_cache = no_cache
        super().__init__(*args, directory=directory, **kwargs)

    def end_headers(self):
        if self.cors:
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Access-Control-Allow-Methods", "GET, HEAD, OPTIONS")
            self.send_header("Access-Control-Allow-Headers", "*")
        if self.no_cache:
            self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
            self.send_header("Pragma", "no-cache")
        for header in self.extra_headers:
            name, value = header.split(":", 1)
            self.send_header(name.strip(), value.strip())
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(204)
        self.end_headers()

    def list_directory(self, path):
        if self.no_listing:
            self.send_error(403, "directory listing is disabled")
            return None
        return super().list_directory(path)


class ServeXServer(ThreadingHTTPServer):
    allow_reuse_address = True
    daemon_threads = True


def create_server(host, port, directory, headers=None, cors=False, no_listing=False, no_cache=False):
    root = Path(directory).expanduser().resolve()
    if not root.is_dir():
        raise ValueError(f"directory does not exist: {root}")
    handler = partial(ServeXHandler, directory=str(root), extra_headers=headers or [], cors=cors, no_listing=no_listing, no_cache=no_cache)
    server = ServeXServer((host, port), handler)
    server.directory = root
    return server
