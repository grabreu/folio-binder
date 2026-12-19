from collections.abc import Iterator
from io import BytesIO

import pytest
from PIL import Image
from playwright.sync_api import Page, sync_playwright

from folio_binder.viewer import PlaywrightViewer

IMAGE_SELECTOR = 'img[alt="Página {page}"]'


@pytest.fixture
def browser_page() -> Iterator[Page]:
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()

        yield browser.new_page()

        browser.close()


def test_discovers_the_last_page_by_the_redirect(
    browser_page: Page, viewer_url: str
) -> None:
    viewer = PlaywrightViewer(browser_page, viewer_url, IMAGE_SELECTOR)

    total_pages = viewer.get_total_pages(99999)

    assert total_pages == 3


def test_downloads_the_image_of_a_page(browser_page: Page, viewer_url: str) -> None:
    viewer = PlaywrightViewer(browser_page, viewer_url, IMAGE_SELECTOR, pause_seconds=0)

    image = viewer.download_page(2)

    assert Image.open(BytesIO(image)).width == 20


def test_is_not_signed_in_when_the_image_is_missing(
    browser_page: Page, viewer_url: str
) -> None:
    viewer = PlaywrightViewer(browser_page, viewer_url, "img#missing")

    signed_in = viewer.is_signed_in()

    assert signed_in is False


def test_pauses_before_downloading_a_page(
    browser_page: Page, viewer_url: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    pauses: list[float] = []
    monkeypatch.setattr("folio_binder.viewer.time.sleep", pauses.append)
    viewer = PlaywrightViewer(browser_page, viewer_url, IMAGE_SELECTOR, pause_seconds=2)

    viewer.download_page(1)

    assert pauses == [2]
