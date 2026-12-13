"""Fixtures for red-team tests. Everything here is REAL: a genuine HTTP server on loopback."""
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest


class Hostile:
    """A programmable, real HTTP server. Set .handler(request) -> (status, headers, body_bytes)."""

    def __init__(self):
        self.requests = []          # every request received: dict(path, headers, body)
        self.handler = lambda req: (200, {}, b"{}")
        outer = self

        class H(BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def _serve(self):
                n = int(self.headers.get("Content-Length") or 0)
                body = self.rfile.read(n) if n else b""
                req = {"path": self.path, "headers": dict(self.headers), "body": body}
                outer.requests.append(req)
                try:
                    status, headers, payload = outer.handler(req)
                    self.send_response(status)
                    for k, v in headers.items():
                        self.send_header(k, v)
                    if "Content-Length" not in headers:
                        self.send_header("Content-Length", str(len(payload)))
                    self.end_headers()
                    self.wfile.write(payload)
                except (BrokenPipeError, ConnectionResetError):
                    pass

            do_GET = do_POST = _serve

        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), H)
        self.httpd.daemon_threads = True
        self.port = self.httpd.server_address[1]
        self.url = f"http://127.0.0.1:{self.port}"
        self.thread = threading.Thread(target=self.httpd.serve_forever, kwargs={"poll_interval": 0.02}, daemon=True)
        self.thread.start()

    def reply_json(self, obj, status=200):
        self.handler = lambda req: (status, {"Content-Type": "application/json"}, json.dumps(obj).encode())

    def reply_raw(self, body: bytes, status=200, headers=None):
        self.handler = lambda req: (status, headers or {}, body)

    def reply_llm(self, content):
        self.reply_json({"choices": [{"message": {"content": content}}]})

    def close(self):
        self.httpd.shutdown()
        self.httpd.server_close()


@pytest.fixture
def hostile():
    srv = Hostile()
    yield srv
    srv.close()
