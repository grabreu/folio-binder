from typing import Protocol


class Viewer(Protocol):
    def get_total_pages(self, probe_page: int) -> int: ...


def discover_total_pages(viewer: Viewer, probe_page: int) -> int:
    total_pages = viewer.get_total_pages(probe_page)

    if total_pages == 1:
        raise ValueError("Discovered a total of 1 page")

    return total_pages
