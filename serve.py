#!/usr/bin/env python3
"""Local no-cache HTTP server for the AKTU Semester 3 Study Archive."""
import functools
import http.server
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
HOST = os.environ.get("HOST", "127.0.0.1")
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else int(os.environ.get("PORT", "4174"))


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()


if __name__ == "__main__":
    handler = functools.partial(NoCacheHandler, directory=ROOT)
    server = http.server.ThreadingHTTPServer((HOST, PORT), handler)
    print(f"Serving AKTU Study Archive at http://{HOST}:{PORT}/ (no-cache)", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
