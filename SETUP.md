# Repository setup

I generated this repository for GitHub at https://github.com/seangalie/precast-cache-test.
Generation changed local files only. It did not create a remote repository,
apply labels, enable features, configure protections, or run destination CI.

## Content

- [ ] Fill in all `[?]` prompts in `README.md` and remove sections that do not apply.
- [ ] Replace `docs/logo.svg` and `docs/screenshot.png`.
- [ ] Fill in the overview, commands, layout, conventions, and boundaries in `AGENTS.md`.
- [ ] Fill in the development steps in `docs/CONTRIBUTING.md`.
- [ ] Set a private reporting address and supported versions in `docs/SECURITY.md`.
- [ ] Replace both `[NOTE: ...]` prompts in `docs/CODE_OF_CONDUCT.md`.
- [ ] Review `CHANGELOG.md`, `.editorconfig`, `.gitignore`, and `.gitattributes`.
- [ ] Add my copyright notice in source headers or a `NOTICE` file, leaving `LICENSE` unchanged.

## Destination

- [ ] Create an empty destination repository with the intended visibility at https://github.com/seangalie/precast-cache-test.
- [ ] Initialize this directory with Git and set the default branch to `main`.
- [ ] Review every file before committing and pushing. No master-template Git history is included.
- [ ] Make the first commit on `main` before installing hooks: the
    hooks refuse commits and merge commits on that branch.
- [ ] Install pre-commit as a development tool, review `.pre-commit-config.yaml`,
    then run `pre-commit install`. Check the files once with
    `SKIP=no-commit-to-branch pre-commit run --all-files`, since the branch guard
    fails on `main` itself, or run `pre-commit run --all-files` from a
    topic branch. Hook environments need network access on the first run;
    generation itself remains offline.
- [ ] Work on short branches from here on. The installed hooks check commit messages
    for Conventional Commits and refuse commits and merge commits on
    `main`. For a deliberate commit there, run
    `SKIP=no-commit-to-branch git commit`.
- [ ] Confirm CI can run `.repo/ci-checks.sh`: Git, Bash, Python with pip/venv,
    and access to the pinned hook/tool sources are required. Hook runtimes are managed
    by pre-commit; no separately installed Go toolchain is required.
- [ ] Set the description, topics, and access permissions on the destination.
- [ ] Review `.github/CODEOWNERS`; no owner is inferred from a group namespace.
- [ ] Replace or extend `.github/workflows/ci.yml` with the project's real build and test commands.
- [ ] Confirm CI works before making checks required in branch protections.
- [ ] Complete `.github/SETUP.md`, then remove both checklists when finished.
