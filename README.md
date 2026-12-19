# folio-binder

[![pipeline](https://github.com/grabreu/folio-binder/actions/workflows/pipeline.yml/badge.svg?branch=main)](https://github.com/grabreu/folio-binder/actions/workflows/pipeline.yml)
[![License](https://img.shields.io/github/license/grabreu/folio-binder)](LICENSE)

Command line tool that downloads the page images of a web viewer and binds them into one PDF. Planned: sign-in, so sites that require it do not work yet.

For lawful content that has no download button.

Docs: [`adr`](docs/adr), [`runbooks`](docs/runbooks).

## Run

Requires [uv](https://docs.astral.sh/uv/).

Once:

```powershell
uv run playwright install chromium
```

Then:

```powershell
uv run folio-binder (Read-Host "Viewer URL") --image-selector (Read-Host "Image selector") --output book.pdf
```

The selector uses `{page}` for the page number, such as `img[alt="Page {page}"]`. Downloaded pages stay in `book/`, next to the PDF, and a new run only downloads the missing ones.

## Commands

```powershell
# checks
uv run ruff format --check
uv run ruff check
uv run mypy
uv run pytest

# update packages without major bumps
uv tree --outdated -d 1
uv lock -P (Read-Host "Package name")
```

## License

Licensed under the [MIT License](LICENSE).
