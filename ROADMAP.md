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

- [ ] [ROUTINE] **Track `uv.lock` instead of gitignoring it -- every relay integrate for this repo currently hands back AFTER the merge.** Red spec: `tests/test_lockfile_tracked_bc31.py` (2 failing assertions). <!-- id:bc31 -->
  - **Why**: `relay/scripts/version-bump.sh` stages the lockfile with a plain `git add -- uv.lock`; on an ignored path that exits non-zero, so the bump aborts and `integrate.sh` hands back `version-bump` (code 24) once the `--no-ff` merge has already landed. Consequence measured 2026-10-23 in `~/.claude/logs/relay-integrate.log`: the 15:39 handoff, 16:30 review and 17:15 review integrations ALL ended `HANDBACK[version-bump] code=24 ... The following paths are ignored by one of your .gitignore files: uv.lock`, so no checkpoint was minted, `last_strong_ckpt` stayed at `relay-ckpt-20260712-2123`, no CHANGELOG entry was written, and the pool re-dispatched `review` on the same audited window three times. zkm-ner is the ONLY one of 18 zkm plugins that ignores its lockfile (measured with `git check-ignore`); the line dates from the 2026-05-10 scaffold commit `e633c72` and has never been revisited.
  - **Acceptance**: `uv.lock` is absent from `.gitignore` and present in the index; the generated lockfile is committed in the same commit as the `.gitignore` edit.
  - **Done-check**: `PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_lockfile_tracked_bc31.py` passes (2 tests), and the full suite stays green.
  - **Context**: `.gitignore` line 4, `uv.lock` (run `uv lock` to generate; ~380 kB), `tests/test_lockfile_tracked_bc31.py`. The paired fleet-side hardening (version-bump.sh should skip or force-add an ignored lockfile rather than dying mid-integrate) is routed to dotclaude-skills as routed:47b1 and is NOT part of this item.

## Gated — do NOT execute (listed for visibility only)

- **Temporal NER L2+L3 design note** (TODO id:6f3a) — PARKED `@owner-gated` on the
  TODO line by handoff C2 2026-10-23 (id:a760). Two independent blocks: the gate is
  empirical (L1 must ship AND its open-set noise level must be measured), and the
  deliverable is a design note in core zkm's `docs/entity-model.md`, which a zkm-ner
  worktree cannot edit. Un-park by deleting the marker once L1 noise is measured.
  Both blocks re-verified by relay review 2026-10-23: `~/src/zkm/docs/entity-model.md`
  exists in core zkm and this repo has no `docs/` directory at all.
- **N9e closed-loop learned denylist** (TODO id:5a0b) — PARKED `@owner-gated` on the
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

## Executable queue state (relay review 2026-10-23, 18:30)

ONE open `[ROUTINE]` item: id:bc31, filed by this review because the relay's own
integrate step has been failing on this repo all day (see the item). No `[HARD]`
and no `[MECHANICAL]` items.

Everything below this line described the queue as handoff C2 left it at 15:39 and
is still true of the FOUR owner-lane items; only the "ZERO `[ROUTINE]`" count is
superseded by id:bc31.

Every other open item carries an owner lane (`[INPUT - access]` for
id:76fd, `[INPUT — meeting]` for id:b99e / id:f40c / id:a4bd) or is parked
`@owner-gated` (id:6f3a, id:5a0b), so `unpromoted-scan.sh` reports 0 promote and
0 surface. Apart from id:bc31 there is nothing for the pool to pick up until an owner
lane is discharged, which
is why C3 authored no RED spec this round (there is no `[ROUTINE]` item to spec) and
C4 is skipped (no user-facing surface beyond the `zkm convert ner` CLI, whose
journeys the pytest suite already covers end to end).
