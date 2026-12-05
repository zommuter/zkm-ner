"""Spec tests for roadmap:ed5282 and roadmap:540b93 -- the two inbound token re-mints.

zkm-ner's ledger tokens ``5a0b`` and ``76fd`` collide with distinct dotclaude-skills
items; under the ratified dotclaude-skills 71a0f4 rules (D27-D29) dotclaude-skills keeps
both tokens and zkm-ner re-mints. The replacement tokens were minted by the handoff that
authored this file (``meeting/append.sh new-ids``, 6 hex, collision-checked):

    5a0b -> 4d6f70     (the N9e closed-loop-denylist item, @owner-gated)
    76fd -> 782f66     (the legacy checkpoint-tag migration, [INPUT - access])

Scope, two deliberate halves:

* **Item ledgers are IN scope** -- ``TODO.md``, ``TODO.archive.md``, ``ROADMAP.md``,
  ``ROADMAP.archive.md``, ``REVIEW_ME.md``. These are the files in which the token
  IDENTIFIES an item, so a stale reference in them is a dangling identifier.
* **Append-only files are OUT of scope by the same ratified rules** -- ``RELAY_LOG.md``,
  ``CHANGELOG.md``, commit messages, git history are never rewritten. That is a rule, not
  a convenience: ``test_remint_*_append_only_history_not_rewritten`` asserts the old
  tokens are STILL there, so "rewrite everything" fails this spec.

The old token survives in-scope only as the provenance form ``formerly-5a0b`` /
``formerly 5a0b``. Every other occurrence is a finding.

Exemption shape (dotclaude-skills id:856b): the re-mint items' OWN text necessarily
quotes the old tokens, so the scan skips the lines of the ID BLOCK owning
``<!-- id:ed5282 -->`` / ``<!-- id:540b93 -->`` -- keyed to the block, never to a file
path, so the exemption keeps holding after ``archive-closed.sh`` moves those items from
``TODO.md`` into ``TODO.archive.md``.

Run from the worktree root (``uv sync`` cannot work in a relay worktree, see CLAUDE.md)::

    ~/src/zkm/plugins/zkm-ner/.venv/bin/python -m pytest tests/test_ledger_id_remint.py -q

Pure stdlib on purpose: no spaCy, no zkm import, no network.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

_REPO_ROOT = Path(__file__).resolve().parent.parent

# Files in which a token IDENTIFIES a ledger item.
ITEM_LEDGERS = (
    "TODO.md",
    "TODO.archive.md",
    "ROADMAP.md",
    "ROADMAP.archive.md",
    "REVIEW_ME.md",
)

# Files the ratified rules forbid rewriting.
APPEND_ONLY = ("RELAY_LOG.md",)

# The re-mint items themselves quote the old tokens; their blocks are exempt.
EXEMPT_OWNERS = ("ed5282", "540b93")


def _read(name: str) -> list[str]:
    path = _REPO_ROOT / name
    if not path.exists():
        return []
    return path.read_text(encoding="utf-8").splitlines()


def _blank(line: str) -> bool:
    return line.strip() == ""


_BLOCK_START = re.compile(r"^(?:[-*+] |#{1,6} )")


def _opens_block(line: str) -> bool:
    """True for an unindented list item or heading, i.e. the start of a new block."""
    return bool(_BLOCK_START.match(line))


def _block_bounds(lines: list[str], i: int) -> tuple[int, int]:
    """Inclusive line range of the markdown block containing line ``i``.

    A block is one unindented list item or heading plus its INDENTED continuation
    lines. Deliberately not "the maximal run of non-blank lines": this repo's
    ``TODO.md`` items sit on consecutive lines with no blank between them, so that
    definition would swallow neighbouring items and exempt them from the scan too
    (measured: it exempted the 76fd item itself).
    """
    start = i
    while start > 0 and not _opens_block(lines[start]):
        start -= 1
    end = i
    while end + 1 < len(lines) and not _blank(lines[end + 1]) and not _opens_block(lines[end + 1]):
        end += 1
    return start, end


def _exempt_line_numbers(lines: list[str]) -> set[int]:
    """Line indices belonging to a block that owns one of EXEMPT_OWNERS.

    Keyed to the owning ``<!-- id:XXXX -->`` comment, so the exemption follows the item
    into ``TODO.archive.md`` instead of expiring at the archive boundary (id:856b).
    """
    exempt: set[int] = set()
    for i, line in enumerate(lines):
        if not any(f"<!-- id:{owner} -->" in line for owner in EXEMPT_OWNERS):
            continue
        start, end = _block_bounds(lines, i)
        exempt.update(range(start, end + 1))
    return exempt


def _stale_references(old_token: str) -> list[str]:
    """Every non-provenance occurrence of ``old_token`` in the item ledgers."""
    findings: list[str] = []
    occurrence = re.compile(re.escape(old_token))
    provenance = re.compile(r"formerly[- ]" + re.escape(old_token))
    for name in ITEM_LEDGERS:
        lines = _read(name)
        exempt = _exempt_line_numbers(lines)
        for i, line in enumerate(lines):
            if i in exempt:
                continue
            allowed = {m.end() - len(old_token) for m in provenance.finditer(line)}
            for match in occurrence.finditer(line):
                if match.start() in allowed:
                    continue
                findings.append(f"{name}:{i + 1}: {line.strip()[:160]}")
    return findings


def _item_line(name: str, new_token: str) -> str:
    pattern = re.compile(r"^- \[[ x~]\] .*<!-- id:" + re.escape(new_token) + r" -->")
    for line in _read(name):
        if pattern.match(line):
            return line
    return ""


def _block_text(name: str, new_token: str) -> str:
    lines = _read(name)
    for i, line in enumerate(lines):
        if f"<!-- id:{new_token} -->" not in line:
            continue
        start, end = _block_bounds(lines, i)
        return "\n".join(lines[start : end + 1])
    return ""


# --------------------------------------------------------------------------- 5a0b


def test_remint_4d6f70_todo_item_carries_new_token_and_keeps_its_gate():  # roadmap:ed5282
    """The N9e item is identified by 4d6f70 and is STILL @owner-gated.

    The second half is load-bearing: re-minting is a ledger edit, and an executor that
    silently dropped the gate marker would make a parked item dispatchable.
    """
    line = _item_line("TODO.md", "4d6f70")
    assert line, "no TODO.md item carries <!-- id:4d6f70 -->"
    head = re.sub(r"^- \[[ x~]\] ", "", line)
    assert head.startswith("@owner-gated"), f"gate marker no longer leads: {head[:80]}"


def test_remint_4d6f70_records_its_provenance():  # roadmap:ed5282
    """The renamed item names the token it replaced, so history stays traceable."""
    block = _block_text("TODO.md", "4d6f70")
    assert block, "no TODO.md block owns <!-- id:4d6f70 -->"
    assert re.search(r"formerly[- ]5a0b", block), "block does not record formerly-5a0b"


def test_remint_4d6f70_no_stale_5a0b_in_item_ledgers():  # roadmap:ed5282
    stale = _stale_references("5a0b")
    assert not stale, "stale 5a0b references (rewrite to 4d6f70):\n" + "\n".join(stale)


def test_remint_4d6f70_append_only_history_not_rewritten():  # roadmap:ed5282
    """regression-guard (passes today): RELAY_LOG.md keeps saying 5a0b.

    The ratified rules forbid rewriting append-only logs, so this guard fails on an
    over-broad search-and-replace rather than on a missed one.
    """
    for name in APPEND_ONLY:
        text = "\n".join(_read(name))
        if not text:
            pytest.skip(f"{name} absent in this checkout")
        assert "5a0b" in text, f"{name} was rewritten; append-only files stay untouched"


# --------------------------------------------------------------------------- 76fd


def test_remint_782f66_todo_item_carries_new_token_and_keeps_its_lane():  # roadmap:540b93
    line = _item_line("TODO.md", "782f66")
    assert line, "no TODO.md item carries <!-- id:782f66 -->"
    head = re.sub(r"^- \[[ x~]\] ", "", line)
    assert head.startswith("[INPUT - access]"), f"lane changed: {head[:80]}"


def test_remint_782f66_roadmap_twin_carries_new_token():  # roadmap:540b93
    """Both views of the one item move together (single-id-two-views, D2).

    A rename on only one side breaks ``orphan-scan.sh --cross-ledger``, which pairs the
    TODO and ROADMAP views by token.
    """
    line = _item_line("ROADMAP.md", "782f66")
    assert line, "no ROADMAP.md item carries <!-- id:782f66 -->"
    assert "[INPUT - access]" in line, f"ROADMAP lane changed: {line[:100]}"


def test_remint_782f66_records_its_provenance():  # roadmap:540b93
    for name in ("TODO.md", "ROADMAP.md"):
        block = _block_text(name, "782f66")
        assert block, f"no {name} block owns <!-- id:782f66 -->"
        assert re.search(r"formerly[- ]76fd", block), f"{name} block lacks formerly-76fd"


def test_remint_782f66_no_stale_76fd_in_item_ledgers():  # roadmap:540b93
    stale = _stale_references("76fd")
    assert not stale, "stale 76fd references (rewrite to 782f66):\n" + "\n".join(stale)


def test_remint_782f66_append_only_history_not_rewritten():  # roadmap:540b93
    """regression-guard (passes today): RELAY_LOG.md keeps saying 76fd."""
    for name in APPEND_ONLY:
        text = "\n".join(_read(name))
        if not text:
            pytest.skip(f"{name} absent in this checkout")
        assert "76fd" in text, f"{name} was rewritten; append-only files stay untouched"
