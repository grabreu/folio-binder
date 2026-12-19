from pathlib import Path

from folio_binder.storage import LocalPageStorage


def test_saves_the_page_in_a_new_folder(tmp_path: Path) -> None:
    folder = tmp_path / "book"
    page_storage = LocalPageStorage(folder)

    page_storage.save_page(1, b"image")

    assert (folder / "0001.jpg").read_bytes() == b"image"
    assert page_storage.has_page(1)


def test_reports_a_page_not_saved_as_missing(tmp_path: Path) -> None:
    page_storage = LocalPageStorage(tmp_path)

    assert not page_storage.has_page(1)


def test_lists_the_page_paths_in_order(tmp_path: Path) -> None:
    page_storage = LocalPageStorage(tmp_path)

    paths = page_storage.page_paths(3)

    assert paths == [
        tmp_path / "0001.jpg",
        tmp_path / "0002.jpg",
        tmp_path / "0003.jpg",
    ]
