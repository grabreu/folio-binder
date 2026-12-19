from unittest.mock import call, create_autospec

import pytest

from folio_binder.binding import (
    PageStorage,
    Viewer,
    bind,
    discover_total_pages,
    download_missing_pages,
)


def test_returns_the_discovered_total_pages() -> None:
    viewer = create_autospec(Viewer, instance=True)
    viewer.get_total_pages.return_value = 12

    total_pages = discover_total_pages(viewer, probe_page=99999)

    assert total_pages == 12


def test_rejects_a_total_of_one_page() -> None:
    viewer = create_autospec(Viewer, instance=True)
    viewer.get_total_pages.return_value = 1

    with pytest.raises(ValueError, match="total of 1"):
        discover_total_pages(viewer, probe_page=99999)


def test_downloads_only_the_missing_pages() -> None:
    viewer = create_autospec(Viewer, instance=True)
    viewer.download_page.side_effect = lambda page: f"image {page}".encode()
    page_storage = create_autospec(PageStorage, instance=True)
    page_storage.has_page.side_effect = lambda page: page == 2

    download_missing_pages(viewer, page_storage, total_pages=3)

    assert viewer.download_page.call_args_list == [call(1), call(3)]
    assert page_storage.save_page.call_args_list == [
        call(1, b"image 1"),
        call(3, b"image 3"),
    ]


def test_binds_every_discovered_page() -> None:
    viewer = create_autospec(Viewer, instance=True)
    viewer.get_total_pages.return_value = 3
    page_storage = create_autospec(PageStorage, instance=True)
    page_storage.has_page.return_value = False

    bind(viewer, page_storage, probe_page=99999)

    viewer.get_total_pages.assert_called_once_with(99999)
    assert viewer.download_page.call_args_list == [call(1), call(2), call(3)]
