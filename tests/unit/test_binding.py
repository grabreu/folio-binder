from unittest.mock import create_autospec

import pytest

from folio_binder.binding import Viewer, discover_total_pages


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
