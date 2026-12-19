import sys
from pathlib import Path

import pikepdf
import pytest

from folio_binder.cli import main


def test_binds_the_whole_viewer_into_a_pdf(
    viewer_url: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    output = tmp_path / "book.pdf"
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "folio-binder",
            viewer_url,
            "--image-selector",
            'img[alt="Página {page}"]',
            "--output",
            str(output),
            "--profile",
            str(tmp_path / "profile"),
            "--headless",
            "--pause",
            "0",
        ],
    )

    with pytest.raises(SystemExit) as exit_info:
        main()

    assert exit_info.value.code == 0
    with pikepdf.open(output) as pdf:
        assert len(pdf.pages) == 3
