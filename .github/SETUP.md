# GitHub setup

Use this alongside the shared `SETUP.md` checklist.

- [ ] Enable Discussions; the issue chooser and support-question form link there.
- [ ] Enable private vulnerability reporting or set a private contact in `docs/SECURITY.md`.
- [ ] Review `.github/CODEOWNERS`. An organization must assign a visible team
  with write access rather than the organization account itself.
- [ ] Replace the placeholder in `.github/workflows/ci.yml` with real project
  build and test commands before requiring that check for merges.
- [ ] Configure branch protections or rulesets after confirming the real checks run.
- [ ] Extend `.github/workflows/lint.yml` with the project's own linters.

Generation did not apply labels, enable features, or change repository settings.
