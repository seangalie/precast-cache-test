# Working on precast-cache-test

Project instructions for coding agents. Human contributors should read
[docs/CONTRIBUTING.md](docs/CONTRIBUTING.md). `CLAUDE.md` imports this file.

## Project overview

> **[?]**
> Describe the project, main languages and frameworks, and entry points.

## Commands

> **[?]**
> Add exact install, build, test, single-test, lint, and format commands.
> Keep them consistent with `.github/workflows/ci.yml`.

- Automatic repository checks: `pre-commit run --all-files --show-diff-on-failure`.
- Markdown audit: `pre-commit run --hook-stage manual rumdl-check --all-files`.
- Install local hooks explicitly with `pre-commit install` after installing the
    development tool. Generation never installs hooks or modifies Git settings.
- A `commit-msg` hook enforces Conventional Commit messages, and
    `no-commit-to-branch` refuses commits and merge commits on `main`. Work on a branch;
    do not bypass either hook unless the maintainer asks.

## Layout

- `docs/`: contributing, security, support, and conduct policies and images.
- `.github/`: GitHub repository configuration.
- `CHANGELOG.md`: release notes in Keep a Changelog format.

> **[?]**
> Add source and test directories and identify generated files.

## Conventions

- Follow `.editorconfig` and the project's existing code style.
- Use Conventional Commits and short branch names without type prefixes or slashes.
- Record user-visible changes under `## [Unreleased]` in `CHANGELOG.md`.
- Use Semantic Versioning and `v`-prefixed tags.
- Pin third-party actions to full commit SHAs and grant only the permissions each workflow needs.
- GitHub matches paths with gitignore-style patterns. Organizations must assign a visible team with write access, not the organization itself.

> **[?]**
> Add language versions, naming conventions, and error handling requirements.

## Boundaries

- Never commit secrets, credentials, or `.env` files.
- Preserve unrelated working-tree and staged changes.
- Do not commit, push, merge, or rewrite history without explicit authorization.
- Leave the text of `LICENSE` unchanged.
- Exercise the actual implementation in tests. Do not weaken checks to make them pass.
- Report precisely which local, CI, and runtime checks passed or remain unverified.
- Report security vulnerabilities privately; see `docs/SECURITY.md`.

> **[?]**
> Add project-specific boundaries, such as schema migrations or public API changes.
