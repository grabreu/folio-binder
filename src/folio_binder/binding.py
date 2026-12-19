from pathlib import Path
from typing import Protocol


class PageStorage(Protocol):
    def has_page(self, page: int) -> bool: ...
    def save_page(self, page: int, image: bytes) -> None: ...
    def page_paths(self, total_pages: int) -> list[Path]: ...


class PdfBuilder(Protocol):
    def __call__(self, images: list[Path], output: Path) -> None: ...


class Viewer(Protocol):
    def get_total_pages(self, probe_page: int) -> int: ...
    def download_page(self, page: int) -> bytes: ...


def _discover_total_pages(viewer: Viewer, probe_page: int) -> int:
    total_pages = viewer.get_total_pages(probe_page)

    if total_pages == 1:
        raise ValueError("Discovered a total of 1 page")

    return total_pages


def _download_missing_pages(
    viewer: Viewer, page_storage: PageStorage, total_pages: int
) -> None:
    for page in range(1, total_pages + 1):
        if page_storage.has_page(page):
            continue

        image = viewer.download_page(page)
        page_storage.save_page(page, image)


def bind(
    viewer: Viewer,
    page_storage: PageStorage,
    pdf_builder: PdfBuilder,
    probe_page: int,
    output: Path,
) -> None:
    total_pages = _discover_total_pages(viewer, probe_page)
    _download_missing_pages(viewer, page_storage, total_pages)
    pdf_builder(page_storage.page_paths(total_pages), output)
