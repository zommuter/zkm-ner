#!/usr/bin/env python3
"""Resync both plugin.yaml copies with pyproject.toml's [project] version.

Usable as a relay ``release_hook`` (``<command> <new-version> <level>``): the two
arguments are accepted for signature compatibility but ignored, because the version is
read from pyproject.toml, which version-bump has already written by then. pyproject.toml
is never edited here.

Prints every repo-relative path it CHANGED, one per line, and nothing else. Idempotent:
a tree already in sync prints nothing and exits 0. Root may be overridden with
``ZKM_NER_ROOT`` (used by the tests).
"""

from __future__ import annotations

import os
import re
import sys
import tomllib
from pathlib import Path

COPIES = ("plugin.yaml", "src/zkm_ner/plugin.yaml")
_VERSION_LINE = re.compile(r"^version:[ \t]*\S.*$", re.MULTILINE)


def main() -> int:
    root = Path(os.environ.get("ZKM_NER_ROOT") or Path(__file__).resolve().parent.parent)
    data = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))
    version = str(data["project"]["version"])
    wanted = f"version: {version}"
    for rel in COPIES:
        path = root / rel
        text = path.read_text(encoding="utf-8")
        new, n = _VERSION_LINE.subn(wanted, text, count=1)
        if n != 1:
            print(f"{rel}: no top-level 'version:' line", file=sys.stderr)
            return 1
        if new != text:
            path.write_text(new, encoding="utf-8")
            print(rel)
    return 0


if __name__ == "__main__":
    sys.exit(main())
