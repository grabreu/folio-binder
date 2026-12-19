import time
from urllib.parse import parse_qs, urljoin, urlparse

from playwright.sync_api import Page, TimeoutError

from folio_binder.binding import Viewer


class PlaywrightViewer(Viewer):
    def __init__(
        self,
        browser_page: Page,
        viewer_url: str,
        image_selector: str,
        pause_seconds: float = 1,
    ) -> None:
        self.browser_page = browser_page
        self.viewer_url = viewer_url
        self.image_selector = image_selector
        self.pause_seconds = pause_seconds

    def get_total_pages(self, probe_page: int) -> int:
        self.browser_page.goto(f"{self.viewer_url}?page={probe_page}")
        self.browser_page.wait_for_url(lambda url: self._page_number(url) != probe_page)

        return self._page_number(self.browser_page.url)

    def download_page(self, page: int) -> bytes:
        time.sleep(self.pause_seconds)
        self.browser_page.goto(f"{self.viewer_url}?page={page}")

        source = self.browser_page.locator(self._selector(page)).get_attribute("src")

        if source is None:
            raise ValueError(f"Page {page} has no image source")

        response = self.browser_page.request.get(urljoin(self.browser_page.url, source))

        if not response.ok:
            raise ValueError(f"Page {page} download failed: {response.status}")

        return response.body()

    def is_signed_in(self) -> bool:
        self.browser_page.goto(f"{self.viewer_url}?page=1")

        try:
            self.browser_page.locator(self._selector(1)).wait_for(timeout=5000)
        except TimeoutError:
            return False

        return True

    def _selector(self, page: int) -> str:
        return self.image_selector.replace("{page}", str(page))

    def _page_number(self, url: str) -> int:
        return int(parse_qs(urlparse(url).query)["page"][0])
