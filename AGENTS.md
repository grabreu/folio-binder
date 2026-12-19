# AGENTS.md

Guidelines for AI coding agents working in this repository.
Humans: see [README.md](README.md).

## Project context

Command line tool that downloads the page images of a web viewer and binds them into one PDF. Python, Playwright and `img2pdf`. Only the project skeleton exists so far.

| Path            | What              |
| --------------- | ----------------- |
| `src`           | The tool          |
| `tests`         | Tests             |
| `docs/adr`      | Decision records  |
| `docs/runbooks` | Manual procedures |

## Before you start

1. Read the [README](README.md).
2. Check `docs/adr` for decisions related to your change.

## Ground rules

- **Language:** all code, comments, docs, commit messages and PR descriptions in English.
- **Secrets:** never commit secrets, tokens or a saved browser session.
- **Sign-in:** the user signs in by hand in the browser; the tool never sees the password.
- **Dependencies:** do not add new packages without a clear reason stated in the PR.
- **Decisions:** add an ADR for a new pattern.

## Do not

- Push directly to `main`, force-push, or rewrite history.
- Edit workflows in `.github/workflows` unless the task is about CI/CD.
- Edit accepted ADRs. Supersede them with a new ADR instead.

## Verifying changes

Run the checks in the [README](README.md#commands).

## Conventions

- Commits: [Conventional Commits](https://www.conventionalcommits.org), e.g. `docs: update readme`.
- Branches: `<type>/<short-description>`, e.g. `docs/update-readme`.
- Docs: update the README when behavior, commands or configuration change.
