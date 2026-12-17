# Contributing

Please discuss substantial changes in the [issue tracker](https://github.com/seangalie/precast-cache-test/issues) before
starting work, and follow the [code of conduct](CODE_OF_CONDUCT.md).

## Development environment

Clone [the repository](https://github.com/seangalie/precast-cache-test), then follow these steps:

> **[?]**
> Add exact dependency installation, build, test, single-test, and lint commands.
> Keep them consistent with `AGENTS.md` and `.github/workflows/ci.yml`.

For the shared development checks, install pre-commit in your development environment,
then explicitly install the local hooks. Run the checks from a topic branch: on
`main` itself the branch guard fails by design.

```sh
pre-commit install
git switch -c improve-export
pre-commit run --all-files --show-diff-on-failure
```

The first run downloads pinned hook sources and their managed runtimes. The hooks
check conflicts, file types, case collisions, file size, secrets, EditorConfig,
shell scripts, and native Actions workflows where applicable. Markdown lint is an
optional audit: `pre-commit run --hook-stage manual rumdl-check --all-files`.
`pre-commit install` also adds a commit-message hook that requires Conventional
Commits, and a check that refuses commits and merge commits on `main`,
so changes go through a branch and a change request. CI runs the automatic checks
through `.repo/ci-checks.sh` and native lint jobs. Forgejo/GitHub skip only the
hooks already covered by their pinned native jobs; local hooks still run the
complete set.

## Reporting issues

Search existing issues before opening a new report. Include the affected version,
environment, reproduction steps, expected result, and actual result.
Use the appropriate bug, feature, improvement, or support template.

Report vulnerabilities privately using the [security policy](SECURITY.md).

## Proposing changes

1. Create a short branch, such as `improve-export`, with at most three hyphen-separated words.
2. Make a focused change and exercise the actual implementation in tests.
3. Use Conventional Commits, such as `fix: handle empty input`.
4. Record user-visible changes under `## [Unreleased]` in `CHANGELOG.md`.
5. Open a [change request](https://github.com/seangalie/precast-cache-test/pulls) using the repository template.

Follow `.editorconfig` and keep lint and tests passing. Describe what you changed,
why, and which checks you ran. Contributions use the project's [license](../LICENSE).
