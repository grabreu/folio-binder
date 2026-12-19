# folio-binder

[![pipeline](https://github.com/grabreu/folio-binder/actions/workflows/pipeline.yml/badge.svg?branch=main)](https://github.com/grabreu/folio-binder/actions/workflows/pipeline.yml)
[![License](https://img.shields.io/github/license/grabreu/folio-binder)](LICENSE)

Command line tool that downloads the page images of a web viewer and binds them into one PDF. Planned: the command does not run the flow yet.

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
uv run folio-binder
```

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
