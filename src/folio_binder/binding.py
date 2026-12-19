from typing import Protocol


class PageStorage(Protocol):
    def has_page(self, page: int) -> bool: ...
    def save_page(self, page: int, image: bytes) -> None: ...


class Viewer(Protocol):
    def get_total_pages(self, probe_page: int) -> int: ...
    def download_page(self, page: int) -> bytes: ...


def discover_total_pages(viewer: Viewer, probe_page: int) -> int:
    total_pages = viewer.get_total_pages(probe_page)

    if total_pages == 1:
        raise ValueError("Discovered a total of 1 page")

    return total_pages


def download_missing_pages(
    viewer: Viewer, page_storage: PageStorage, total_pages: int
) -> None:
    for page in range(1, total_pages + 1):
        if page_storage.has_page(page):
            continue

        image = viewer.download_page(page)
        page_storage.save_page(page, image)


def bind(viewer: Viewer, page_storage: PageStorage, probe_page: int) -> None:
    total_pages = discover_total_pages(viewer, probe_page)
    download_missing_pages(viewer, page_storage, total_pages)
