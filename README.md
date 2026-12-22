# tankobon

[![Pipeline](https://github.com/grabreu/tankobon/actions/workflows/pipeline.yml/badge.svg?branch=main)](https://github.com/grabreu/tankobon/actions/workflows/pipeline.yml)
[![License](https://img.shields.io/github/license/grabreu/tankobon)](LICENSE)

Command line tool that downloads the page images of a web viewer and binds them into one PDF.

For lawful content that has no download button.

Docs: [`adr`](docs/adr), [`runbooks`](docs/runbooks).

## Run

Requires [uv](https://docs.astral.sh/uv/).

Once:

```powershell
uv run playwright install chromium
uv tool install --editable .
```

Then:

```powershell
tankobon (Read-Host "Viewer URL") --output (Read-Host "PDF path")
```

The output must end in `.pdf`. Downloaded pages stay in a folder of the same name, next to the PDF, and a new run only downloads the missing ones. It waits 1 second before each download; change it with `--pause`.

The page image is found by `img[alt='Página {page}']`. For another site, pass `--image-selector`, with `{page}` for the page number and single quotes inside it.

If the site asks for sign-in, sign in by hand in the browser window and press Enter. The session is kept in `~/.tankobon/profile`.

## Commands

```powershell
# checks
uv run ruff format --check
uv run ruff check
uv run mypy
uv run pytest

# update packages without major bumps
uv tree --outdated --depth 1
uv lock --upgrade-package (Read-Host "Package name")
```

## License

Licensed under the [MIT License](LICENSE).
