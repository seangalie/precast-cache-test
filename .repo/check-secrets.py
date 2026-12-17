#!/usr/bin/env python3
"""Scan exactly the files selected by pre-commit, including during --all-files."""

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def scan(filenames, root=None):
    root = Path.cwd() if root is None else Path(root)
    with tempfile.TemporaryDirectory(prefix="pre-commit-secrets-") as temporary:
        snapshot = Path(temporary)
        for filename in filenames:
            relative = Path(filename)
            if relative.is_absolute() or ".." in relative.parts:
                raise ValueError(f"Expected a repository-relative filename: {filename}")
            source = root / relative
            destination = snapshot / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            if source.is_symlink():
                # Git stores the link text, not the external target's contents.
                destination.write_text(os.readlink(source))
            else:
                shutil.copyfile(source, destination)
        command = ["gitleaks", "dir", "--redact", "--no-banner"]
        for name, flag in ((".gitleaks.toml", "--config"), (".gitleaksignore", "--gitleaks-ignore-path")):
            if (root / name).is_file():
                command.extend([flag, str((root / name).resolve())])
        return subprocess.run([*command, "."], cwd=snapshot, check=False).returncode


if __name__ == "__main__":
    try:
        sys.exit(scan(sys.argv[1:]))
    except (OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
