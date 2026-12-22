from pathlib import Path

import img2pdf


def build_pdf(images: list[Path], output: Path) -> None:
    pdf = img2pdf.convert([str(image) for image in images])
    output.write_bytes(pdf)
