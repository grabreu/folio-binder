from collections.abc import Iterator
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from io import BytesIO
from threading import Thread
from urllib.parse import parse_qs, urlparse

import pytest
from PIL import Image

LAST_PAGE = 3


class FakeSiteHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        url = urlparse(self.path)

        if url.path.startswith("/images/"):
            page = url.path.removeprefix("/images/").removesuffix(".jpg")
            image = BytesIO()
            Image.new("RGB", (int(page) * 10, 100)).save(image, "JPEG")
            self._send("image/jpeg", image.getvalue())
            return

        page_number = int(parse_qs(url.query)["page"][0])

        if page_number > LAST_PAGE:
            self.send_response(HTTPStatus.FOUND)
            self.send_header("Location", f"{url.path}?page={LAST_PAGE}")
            self.end_headers()
            return

        html = f'<img alt="Página {page_number}" src="/images/{page_number}.jpg">'
        self._send("text/html; charset=utf-8", html.encode())

    def log_message(self, format: str, *args: object) -> None:
        pass

    def _send(self, content_type: str, body: bytes) -> None:
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


@pytest.fixture
def viewer_url() -> Iterator[str]:
    server = ThreadingHTTPServer(("127.0.0.1", 0), FakeSiteHandler)
    Thread(target=server.serve_forever, daemon=True).start()

    yield f"http://127.0.0.1:{server.server_port}/book"

    server.shutdown()
    server.server_close()
