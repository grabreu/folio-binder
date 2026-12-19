from urllib.parse import parse_qs, urljoin, urlparse

from playwright.sync_api import Page

from folio_binder.binding import Viewer


class PlaywrightViewer(Viewer):
    def __init__(
        self, browser_page: Page, viewer_url: str, image_selector: str
    ) -> None:
        self.browser_page = browser_page
        self.viewer_url = viewer_url
        self.image_selector = image_selector

    def get_total_pages(self, probe_page: int) -> int:
        self.browser_page.goto(f"{self.viewer_url}?page={probe_page}")
        query = parse_qs(urlparse(self.browser_page.url).query)

        return int(query["page"][0])

    def download_page(self, page: int) -> bytes:
        self.browser_page.goto(f"{self.viewer_url}?page={page}")

        selector = self.image_selector.replace("{page}", str(page))
        source = self.browser_page.locator(selector).get_attribute("src")

        if source is None:
            raise ValueError(f"Page {page} has no image source")

        response = self.browser_page.request.get(urljoin(self.browser_page.url, source))

        if not response.ok:
            raise ValueError(f"Page {page} download failed: {response.status}")

        return response.body()
