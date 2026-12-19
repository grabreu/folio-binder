from pathlib import Path

from folio_binder.binding import PageStorage


class LocalPageStorage(PageStorage):
    def __init__(self, folder: Path):
        self.folder = folder

    def has_page(self, page: int) -> bool:
        return self._page_path(page).exists()

    def save_page(self, page: int, image: bytes) -> None:
        self.folder.mkdir(parents=True, exist_ok=True)
        self._page_path(page).write_bytes(image)

    def page_paths(self, total_pages: int) -> list[Path]:
        return [self._page_path(page) for page in range(1, total_pages + 1)]

    def _page_path(self, page: int) -> Path:
        return self.folder / f"{page:04d}.jpg"
