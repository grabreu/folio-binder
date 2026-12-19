from pathlib import Path
from typing import Annotated

import typer
from playwright.sync_api import sync_playwright

from folio_binder.binding import bind
from folio_binder.pdf import build_pdf
from folio_binder.storage import LocalPageStorage
from folio_binder.viewer import PlaywrightViewer

DEFAULT_PROFILE = Path.home() / ".folio-binder" / "profile"


def bind_command(
    viewer_url: Annotated[str, typer.Argument(help="Viewer URL, without ?page=")],
    output: Annotated[Path, typer.Option(help="PDF file to create")],
    image_selector: Annotated[
        str, typer.Option(help="CSS selector of the image, with {page}")
    ] = "img[alt='Página {page}']",
    probe_page: Annotated[
        int, typer.Option(help="Page number past the last one")
    ] = 99999,
    pause: Annotated[
        float, typer.Option(min=0, help="Seconds to wait before each download")
    ] = 1,
    profile: Annotated[
        Path, typer.Option(help="Folder that keeps the browser session")
    ] = DEFAULT_PROFILE,
    headless: Annotated[bool, typer.Option(help="Hide the browser window")] = False,
) -> None:
    page_storage = LocalPageStorage(output.with_suffix(""))

    with sync_playwright() as playwright:
        context = playwright.chromium.launch_persistent_context(
            profile, headless=headless
        )
        viewer = PlaywrightViewer(context.new_page(), viewer_url, image_selector, pause)

        while not viewer.is_signed_in():
            input("Sign in and press Enter")

        bind(viewer, page_storage, build_pdf, probe_page, output)

        context.close()


def main() -> None:
    typer.run(bind_command)
