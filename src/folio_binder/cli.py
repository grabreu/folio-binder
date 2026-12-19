from pathlib import Path
from typing import Annotated

import typer
from playwright.sync_api import sync_playwright

from folio_binder.binding import bind
from folio_binder.pdf import build_pdf
from folio_binder.storage import LocalPageStorage
from folio_binder.viewer import PlaywrightViewer


def bind_command(
    viewer_url: Annotated[str, typer.Argument(help="Viewer URL, without ?page=")],
    image_selector: Annotated[
        str, typer.Option(help="CSS selector of the image, with {page}")
    ],
    output: Annotated[Path, typer.Option(help="PDF file to create")],
    probe_page: Annotated[
        int, typer.Option(help="Page number past the last one")
    ] = 99999,
) -> None:
    page_storage = LocalPageStorage(output.with_suffix(""))

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        viewer = PlaywrightViewer(browser.new_page(), viewer_url, image_selector)

        bind(viewer, page_storage, build_pdf, probe_page, output)

        browser.close()


def main() -> None:
    typer.run(bind_command)
