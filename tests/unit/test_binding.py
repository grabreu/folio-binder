from pathlib import Path
from unittest.mock import Mock, call, create_autospec

import pytest

from folio_binder.binding import (
    PageStorage,
    PdfBuilder,
    Viewer,
    bind,
)

viewer = create_autospec(Viewer, instance=True)
page_storage = create_autospec(PageStorage, instance=True)
pdf_builder = create_autospec(PdfBuilder, instance=True)


def test_binds_every_page_into_the_pdf() -> None:
    viewer = create_autospec(Viewer, instance=True)
    viewer.get_total_pages.return_value = 3
    viewer.download_page.side_effect = lambda page: f"image {page}".encode()
    page_storage = create_autospec(PageStorage, instance=True)
    page_storage.has_page.return_value = False
    pdf_builder = Mock(spec=PdfBuilder)

    bind(viewer, page_storage, pdf_builder, probe_page=99999, output=Path("book.pdf"))

    viewer.get_total_pages.assert_called_once_with(99999)
    assert page_storage.save_page.call_args_list == [
        call(1, b"image 1"),
        call(2, b"image 2"),
        call(3, b"image 3"),
    ]
    page_storage.page_paths.assert_called_once_with(3)
    pdf_builder.assert_called_once_with(
        page_storage.page_paths.return_value, Path("book.pdf")
    )


def test_downloads_only_the_missing_pages() -> None:
    viewer = create_autospec(Viewer, instance=True)
    viewer.get_total_pages.return_value = 3
    page_storage = create_autospec(PageStorage, instance=True)
    page_storage.has_page.side_effect = lambda page: page == 2
    pdf_builder = Mock(spec=PdfBuilder)

    bind(viewer, page_storage, pdf_builder, probe_page=99999, output=Path("book.pdf"))

    assert viewer.download_page.call_args_list == [call(1), call(3)]


def test_rejects_a_total_of_one_page() -> None:
    viewer = create_autospec(Viewer, instance=True)
    viewer.get_total_pages.return_value = 1
    page_storage = create_autospec(PageStorage, instance=True)
    pdf_builder = Mock(spec=PdfBuilder)

    with pytest.raises(ValueError, match="total of 1"):
        bind(
            viewer,
            page_storage,
            pdf_builder,
            probe_page=99999,
            output=Path("book.pdf"),
        )

    viewer.download_page.assert_not_called()
    pdf_builder.assert_not_called()
