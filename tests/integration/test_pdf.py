from pathlib import Path

import pikepdf
from PIL import Image

from folio_binder.pdf import build_pdf


def test_builds_one_page_per_image_in_order(tmp_path: Path) -> None:
    images = [tmp_path / "0001.jpg", tmp_path / "0002.jpg"]
    Image.new("RGB", (100, 200)).save(images[0])
    Image.new("RGB", (200, 100)).save(images[1])
    output = tmp_path / "book.pdf"

    build_pdf(images, output)

    with pikepdf.open(output) as pdf:
        sizes = [(page.mediabox[2], page.mediabox[3]) for page in pdf.pages]
    assert len(sizes) == 2
    assert sizes[0][0] < sizes[0][1]
    assert sizes[1][0] > sizes[1][1]
