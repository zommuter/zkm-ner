# Roadmap <!-- fables-turn roadmap v1 -->

Executor-facing task spec. Each item is sized for ONE Sonnet session. Items are
the single source of truth — TODO.md carries only a summary line. Executors tick
checkboxes; only the reviewer adds, removes, or re-scopes items.

All red tests live in `tests/` and are mapped with `# roadmap:XXXX` comments.
Run any item's done-check from the repo root after `uv sync --extra dev`.
Remember the cache-key rule: a fix that changes extraction output must bump the
matching component of `model_version()` in `src/zkm_ner/version.py` (and the
test pinning that string) in the same commit.

## Items

- [ ] [INPUT — meeting] **§Precision doctrine in `docs/ner.md`** — add the three arms (unverifiable→precision-first / checksum-verifiable→recall+valid:false / closed-set→minimal+evidence-gated); annotate each type-table row with its class; new types declare class on add. (per the 2026-06-13-1413-ner-false-positive-doctrine.md note) 🚧 blocked on placement decision: `docs/ner.md` lives in core zkm, not this repo — relocate the file/§ here OR route the edit to core (REVIEW_ME box; retagged off the pool lane by an apex triage, then by relay review 2026-07-02) <!-- id:b99e -->

- [ ] [INPUT — meeting] **zkm-ner currency (4352)** — freeze allowlist at ISO-4217 ∪ {BTC, ETH} (code half SHIPPED as ROADMAP id:4352); document the census-logged extension bar in `ner.md`. 🚧 same placement gate as id:b99e — `ner.md` is a core-zkm file (retagged off the pool lane by an apex triage, then by relay review 2026-07-02) <!-- id:f40c -->

- [ ] [INPUT — meeting] [INBOUND routed:fa25 from zkm-inventory] Amender extracts spurious scope:body entities from markdown TABLE syntax — pipe-table header/cell tokens (Value/Location/Status) misparsed as org/person; write-back then breaks CLI-level idempotence of downstream converts (surfaced via zkm-inventory drive/device md tables). Fix zkm-ner to not treat md table tokens as mentions (or exclude table cells); alt = amender-exclude inventory md. 🚧 qualified by relay review 2026-07-12: NOT promoted to ROADMAP — genuine approach fork (zkm-ner textfilter "class-8" table-cell filter vs zkm-inventory-side amender-exclude, cross-repo) PLUS a precision/recall judgment (which table tokens to drop; header-only is safe, but excluding all cells risks dropping real entities in data tables — ties into the precision doctrine id:b99e). /meeting candidate; see REVIEW_ME box. <!-- id:a4bd -->

- [ ] [INPUT - access] [INBOUND routed:eeb3 from dotclaude-skills 2026-10-01] Retire the 17 legacy relay checkpoint TAGS from `refs/tags/` into `refs/relay/ckpt/` (dotclaude-skills id:8206; owner-approved fleet migration 2026-10-01) so `git describe --tags` reports a release and not a checkpoint. **Why the access lane and not the pool lane:** every remaining step PUSHES, and a relay child never pushes. **Acceptance**: `git for-each-ref 'refs/tags/relay-ckpt-*' 'refs/tags/fable-ckpt-*'` is empty locally, and `git ls-remote --tags github | grep -c ckpt` is 0. **Owner run, in order**: (1) `~/.claude/skills/relay/scripts/ckpt-migrate.sh ~/src/zkm/plugins/zkm-ner` -- dry run, expect 0 conflicts, exit 3 means conflicts so STOP and hand back; (2) the same command with `--apply --remote origin` (origin is fievel, private); (3) `git push github --delete $(git for-each-ref --format='%(refname:short)' 'refs/tags/relay-ckpt-*' 'refs/tags/fable-ckpt-*')`, after checking every name matches `^(relay|fable)-ckpt-[0-9]{8}-[0-9]{4}(-[0-9]+)?$`; github is https://github.com/zommuter/zkm-ner.git, the obviously-public case the inbound item pre-approves for deletion. Hygiene only -- relay readers handle both namespaces, so nothing is incorrect until it is done. <!-- id:76fd -->

- [x] [ROUTINE] **Re-mint this repo's colliding token `5a0b` to `4d6f70`** <!-- id:ed5282 -->
  (inbound routed:fa95; ratified dotclaude-skills rules 71a0f4 D27-D29). dotclaude-skills keeps
  `5a0b` for a distinct open `[ROUTINE]` item plus `docs/ledger-notes/5a0b.md`; zkm-ner's
  `5a0b` (the N9e closed-loop denylist entry) renames. The replacement token `4d6f70` was
  minted by `meeting/append.sh new-ids` on 2026-12-05 at this repo's width (6 hex: no
  `.ledger-id-width` opt-out) and checked unused in zkm-ner and dotclaude-skills -- do NOT
  mint another.
  **This is a LEDGER edit only. The renamed item stays `@owner-gated` and is NOT
  executed; do not strip the marker and do not touch `src/`.**
  **Acceptance** (every clause has a falsifiable check in
  `tests/test_ledger_id_remint.py`, authored RED by this handoff):
  (1) `TODO.md` carries the N9e item with `<!-- id:4d6f70 -->` and still leads with
  `@owner-gated`;
  (2) that item's text carries the provenance string `formerly-5a0b`;
  (3) the identifier forms `id:5a0b` and `<!-- id:5a0b -->` occur NOWHERE in the five
  item-ledger files `TODO.md`, `TODO.archive.md`, `ROADMAP.md`, `ROADMAP.archive.md`,
  `REVIEW_ME.md` -- every cross-reference in them (ROADMAP's Gated section, the REVIEW_ME
  boxes) is rewritten to `id:4d6f70`, and the old token may survive ONLY as
  `formerly-5a0b` / `formerly 5a0b`;
  (4) `RELAY_LOG.md`, `CHANGELOG.md`, archived commit messages and git history are NOT
  rewritten (append-only by the same ratified rules) -- the scan in clause 3 excludes them
  by that rule, not by convenience.
  Scope note (id:856b): clause 3's exemption is keyed to the lines of the ID BLOCK owning
  `<!-- id:ed5282 -->` and `<!-- id:540b93 -->`, not to a file path, so it keeps holding
  after `archive-closed.sh` moves this item into `TODO.archive.md`.
  **Done-check** (from the worktree root; `uv sync` cannot work in a worktree, see
  CLAUDE.md): `~/src/zkm/plugins/zkm-ner/.venv/bin/python -m pytest
  tests/test_ledger_id_remint.py -q -k remint_4d6f70` -- 4 passed. In the main checkout
  `uv run pytest tests/test_ledger_id_remint.py -q` is the equivalent.
  Measured RED by this handoff before promotion.

- [ ] [ROUTINE] **Re-mint this repo's colliding token `76fd` to `782f66`** <!-- id:540b93 -->
  (inbound routed:cbc3; same ratified rules). dotclaude-skills keeps `76fd` for a distinct CLOSED
  item in its `TODO.archive.md` / `ROADMAP.archive.md`; the rule awards the token
  regardless of closure. zkm-ner's `76fd` (the legacy-checkpoint-tag migration) renames.
  `782f66` was minted and collision-checked exactly as `4d6f70` above -- do NOT mint
  another.
  **LEDGER edit only: the renamed item stays `[INPUT - access]`. Do NOT run
  `ckpt-migrate.sh`, do NOT delete any tag, do NOT push -- the work that item describes is
  the owner's and is untouched by this one.**
  **Acceptance** (checks in `tests/test_ledger_id_remint.py`):
  (1) `TODO.md` carries the tag-migration item with `<!-- id:782f66 -->` and still leads
  with `[INPUT - access]`;
  (2) `ROADMAP.md` carries its twin with `<!-- id:782f66 -->`, lane unchanged (the
  single-id-two-views pair stays consistent, so `orphan-scan.sh --cross-ledger` keeps
  matching);
  (3) both carry the provenance string `formerly-76fd`;
  (4) the identifier forms `id:76fd` and `<!-- id:76fd -->` occur NOWHERE in the same five
  item-ledger files, with the same `formerly-` allowance and the same append-only
  exclusion as id:ed5282 clause 4.
  **Done-check**: `~/src/zkm/plugins/zkm-ner/.venv/bin/python -m pytest
  tests/test_ledger_id_remint.py -q -k remint_782f66` -- 5 passed. Measured RED by this
  handoff before promotion.

- [ ] [ROUTINE] **Resync both `plugin.yaml` copies with `pyproject.toml`, and make the drift guard metadata-independent** <!-- id:01427c -->
  Measured 2026-12-05: `pyproject.toml` says
  `0.20.1`, both `plugin.yaml` copies say `0.19.0`. The existing guard
  `tests/test_version_consistency.py` compares each manifest against
  `importlib.metadata.version("zkm-ner")`, which in an editable install reports whatever
  the last `uv sync` wrote -- so the guard can read GREEN while the shipped manifests are
  stale (exactly the "green while the real goal is wrong" shape). It happens to be RED
  today only because the main checkout was synced after the v0.20.1 bump.
  **Acceptance**:
  (1) repo-root `plugin.yaml` and `src/zkm_ner/plugin.yaml` both carry the version string
  in `pyproject.toml` `[project] version`, byte-equal to it;
  (2) `tests/test_version_consistency.py` additionally asserts each copy against the
  version parsed DIRECTLY from `pyproject.toml` with `tomllib` -- no
  `importlib.metadata` in those two assertions (they are authored RED by this handoff;
  keep them, do not weaken them);
  (3) `pyproject.toml`'s version is NOT changed by this item -- the manifests lag, the
  package version is canonical, so this is not a release and needs no tag;
  (4) `src/zkm_ner/version.py` `model_version()` is NOT touched: nothing here changes
  extraction output, so the cache key must stay put.
  **Done-check**: `~/src/zkm/plugins/zkm-ner/.venv/bin/python -m pytest
  tests/test_version_consistency.py -q` -- 5 passed, 0 failed (today: 2 failed, 3 passed
  after this handoff's two added assertions).

## Gated — do NOT execute (listed for visibility only)

- **Empty-mapping frontmatter breaks the extraction cache** (TODO id:aeb97f) --
  PARKED `@owner-gated` on the TODO line by handoff C2 2026-12-05. This is the suite's
  one red that is NOT a spec: `tests/test_convert.py::
  test_convert_body_sha256_stable_after_frontmatter_amendment` fails because core zkm's
  `_rewrite_frontmatter` duplicates the frontmatter block when the existing block is a
  literal `{}`, so the old block lands in the BODY and the cache key moves. Routed to
  core zkm as routed:f3c82c with the repro and a suggested predicate fix (test whether the
  PARSED frontmatter is a mapping, not whether `post.metadata` is truthy). Do NOT "fix" it
  here by giving `conftest.make_md` non-empty metadata: that greens the test while the
  defect ships. Un-park once routed:f3c82c lands.

- **Temporal NER L2+L3 design note** (TODO id:6f3a) — PARKED `@owner-gated` on the
  TODO line by handoff C2 2026-10-23 (id:a760). Two independent blocks: the gate is
  empirical (L1 must ship AND its open-set noise level must be measured), and the
  deliverable is a design note in core zkm's `docs/entity-model.md`, which a zkm-ner
  worktree cannot edit. Un-park by deleting the marker once L1 noise is measured.
  Both blocks re-verified by relay review 2026-10-23: `~/src/zkm/docs/entity-model.md`
  exists in core zkm and this repo has no `docs/` directory at all.
- **N9e closed-loop learned denylist** (TODO id:4d6f70, formerly-5a0b) — PARKED `@owner-gated` on the
  TODO line by handoff C2 2026-10-23 (id:a760). The park STANDS but its stated reason was
  WRONG and is corrected by relay review 2026-10-23 (REVIEW_ME id:0b30): the gate cannot
  fire because the verifier is DORMANT, not because it never shipped. `verifier.py` landed
  2026-05-12 (811fa00, d9ad759), core zkm's `cli.py` exposes `--with-verifier`, and
  `tests/test_verifier.py` is green; what holds is ARCHITECTURE.md section 7 -- the
  verifier is in no DEFAULT path, so no verifier-override cases accrue. Archival
  reference, not backlog; reviving it needs a design meeting (allow+deny precedence
  unresolved), not an executor.
- **§Precision doctrine + currency extension bar in `ner.md`** (TODO id:b99e +
  id:f40c, `[INPUT — meeting]`) — gated on a placement decision: the target file
  `docs/ner.md` lives in **core zkm**, not this repo, so a zkm-ner executor
  cannot edit it (relay invariant: no cross-repo edits). See the REVIEW_ME box.
  Re-verified by relay review 2026-10-23: `~/src/zkm/docs/ner.md` exists, this repo has
  no `docs/` directory. An apex DQ triage tagged them `[ROUTINE]` 2026-07-02; review
  retagged them off the pool lane onto the meeting lane the same day (the triage tag was
  a mis-tag -- un-executable here as written).

## Executable queue state (relay handoff 2026-12-05)

THREE open `[ROUTINE]` items, zero `[HARD]`, zero `[MECHANICAL]`: id:ed5282 and
id:540b93 (the two inbound token re-mints, both ledger-only) and id:01427c (the
`plugin.yaml` version drift this handoff found). All three have a handoff-authored
RED spec measured red before promotion -- `tests/test_ledger_id_remint.py` (9 tests)
and the two `tomllib` assertions added to `tests/test_version_consistency.py`. The
six owner-lane items below are unchanged and still waiting on the owner.

The `uv sync`-in-a-worktree impossibility is now documented in CLAUDE.md with the
interpreter to use instead; an executor that tries `uv run pytest` in a worktree will
fail on the editable `zkm` dep and should NOT read that as a red spec.

**Expected suite state after this handoff: 12 failed, 322 passed** (measured
2026-12-05 with the main checkout's interpreter). Eleven of the twelve are this
handoff's RED specs for id:ed5282 / id:540b93 / id:01427c. The twelfth,
`tests/test_convert.py::test_convert_body_sha256_stable_after_frontmatter_amendment`,
is NOT this handoff's and NOT the executor's: it is the core-zkm defect parked as
id:aeb97f and routed as routed:f3c82c. An executor must leave it alone; closing an item
here does not require it to go green.

### Previous state (relay review 2026-10-24, 16:06), kept for provenance

ZERO open `[ROUTINE]`, `[HARD]` and `[MECHANICAL]` items. id:bc31, the one
`[ROUTINE]` item the 2026-10-23 review filed, is CLOSED and archived: `.gitignore`
no longer ignores `uv.lock`, the lockfile is tracked, its done-check
(`tests/test_lockfile_tracked_bc31.py`, 2 tests) passes, and the full pytest suite is
323/323 with zero skips. The relay loop it was filed against is demonstrably broken:
v0.20.0 released, first `CHANGELOG.md` entry written, and checkpoint
`relay-ckpt-20261024-1527` minted where `refs/relay/ckpt/` had been empty since
2026-07-12.

The four remaining open items all carry an owner lane -- three meeting-lane
(id:b99e, id:f40c, id:a4bd) and one access-lane (id:76fd) -- and two more are parked
`@owner-gated` on the TODO side (id:6f3a, id:4d6f70), so `unpromoted-scan.sh` reports 0
promote and 0 surface and the pool correctly classifies this repo idle. There is
nothing for an executor to pick up until an owner lane is discharged; id:76fd is the
cheapest one (pure tag hygiene, fleet migration already owner-approved, blocked only
because every step pushes). The BDD tier stays human-only: `features/zkm-ner-cli.feature`
declares 7 `@manual` scenarios and this repo pins no BDD runner, so they are a checklist,
never a green claim.
