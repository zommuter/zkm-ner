"""Spec test for roadmap:bc31 -- `uv.lock` must be TRACKED, not gitignored.

RED as authored (relay review 2026-10-23). `.gitignore` line 4 has ignored
`uv.lock` since the 2026-05-10 scaffold commit `e633c72`, and zkm-ner is the
only one of 18 zkm plugins that does: every sibling tracks its lockfile.

Why it is a defect and not a preference: the fleet bump rule is
bump-includes-lockfile, and `relay/scripts/version-bump.sh` implements it with a
plain `git add -- uv.lock` guarded only by the file existing. On an ignored path
that `git add` exits non-zero, so the bump aborts AFTER the relay merge has
already landed. Measured in `~/.claude/logs/relay-integrate.log` on 2026-10-23:
three zkm-ner integrations (15:39 handoff, 16:30 review, 17:15 review) each ended

    integrate.sh HANDBACK[version-bump] code=24
    The following paths are ignored by one of your .gitignore files: uv.lock
    version-bump.sh: bump to v0.19.1 ABORTED

so no checkpoint was minted, `last_strong_ckpt` stayed at
`relay-ckpt-20260712-2123`, and the audit window never advanced -- the pool
re-dispatched `review` on the same already-audited window three times.

The fix is to drop the `uv.lock` line from `.gitignore` and commit the lockfile.
The paired hardening of version-bump.sh (skip or `-f` an ignored lockfile rather
than dying) is routed to dotclaude-skills as routed:47b1 and is NOT this test's
subject.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent


def _git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", *args], cwd=REPO, capture_output=True, text=True, check=False
    )


def _require_git_repo() -> None:
    if _git("rev-parse", "--git-dir").returncode != 0:
        pytest.skip("not a git checkout (sdist/wheel tree)")


def test_uv_lock_is_not_gitignored() -> None:
    """`.gitignore` must not ignore uv.lock -- version-bump.sh stages it."""
    _require_git_repo()
    proc = _git("check-ignore", "-v", "--", "uv.lock")
    assert proc.returncode != 0, (
        "uv.lock is gitignored, so version-bump.sh's `git add -- uv.lock` fails "
        f"and every relay integrate hands back after the merge: {proc.stdout.strip()}"
    )


def test_uv_lock_is_tracked() -> None:
    """The lockfile itself must be in the index, like all 17 sibling plugins."""
    _require_git_repo()
    tracked = _git("ls-files", "--", "uv.lock").stdout.strip()
    assert tracked == "uv.lock", (
        "uv.lock is not tracked; `uv lock` then commit it so a version bump can "
        "stage the manifest and the lockfile in the same commit"
    )
