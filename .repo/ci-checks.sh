#!/usr/bin/env bash
set -euo pipefail

# Keep hook tooling out of the project's runtime environment.
ci_tmp="$(mktemp -d)"
trap 'rm -rf "$ci_tmp"' EXIT
python3 -m venv "${ci_tmp}/venv"
# Callers can request additional tools, such as ShellCheck for actionlint's
# embedded shell checks. Generated CI only needs pre-commit itself here.
"${ci_tmp}/venv/bin/python" -m pip install --disable-pip-version-check --quiet \
  pre-commit==4.7.0 "$@"
export PATH="${ci_tmp}/venv/bin:${PATH}"
export PRE_COMMIT_HOME="${PRE_COMMIT_HOME:-${ci_tmp}/pre-commit}"
# Docker steps can mount a checkout owned by the runner's host user. Trust only
# this checkout in a temporary Git configuration, leaving user settings untouched.
export GIT_CONFIG_GLOBAL="${ci_tmp}/gitconfig"
git config --global --add safe.directory "$(pwd -P)"
# CI checks out the default branch on pushes, which the local branch guard rejects.
export SKIP="${SKIP:+${SKIP},}no-commit-to-branch"
pre-commit run --all-files --show-diff-on-failure
