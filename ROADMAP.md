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

- [ ] [INPUT - meeting] **§Precision doctrine in `docs/ner.md`** -- add the three arms (unverifiable→precision-first / checksum-verifiable→recall+valid:false / closed-set→minimal+evidence-gated); annotate each type-table row with its class; new types declare class on add. (per the 2026-06-13-1413-ner-false-positive-doctrine.md note) blocked on placement decision: `docs/ner.md` lives in core zkm, not this repo -- relocate the file/§ here OR route the edit to core (REVIEW_ME box; retagged off the pool lane by an apex triage, then by relay review 2026-07-02) <!-- id:b99e -->

- [ ] [INPUT - meeting] **zkm-ner currency (4352)** -- freeze allowlist at ISO-4217 ∪ {BTC, ETH} (code half SHIPPED as ROADMAP id:4352); document the census-logged extension bar in `ner.md`. same placement gate as id:b99e -- `ner.md` is a core-zkm file (retagged off the pool lane by an apex triage, then by relay review 2026-07-02) <!-- id:f40c -->

- [ ] [INPUT - meeting] [INBOUND routed:fa25 from zkm-inventory] Amender extracts spurious scope:body entities from markdown TABLE syntax -- pipe-table header/cell tokens (Value/Location/Status) misparsed as org/person; write-back then breaks CLI-level idempotence of downstream converts (surfaced via zkm-inventory drive/device md tables). Fix zkm-ner to not treat md table tokens as mentions (or exclude table cells); alt = amender-exclude inventory md. qualified by relay review 2026-07-12: NOT promoted to ROADMAP -- genuine approach fork (zkm-ner textfilter "class-8" table-cell filter vs zkm-inventory-side amender-exclude, cross-repo) PLUS a precision/recall judgment (which table tokens to drop; header-only is safe, but excluding all cells risks dropping real entities in data tables -- ties into the precision doctrine id:b99e). /meeting candidate; see REVIEW_ME box. <!-- id:a4bd -->

- [ ] [INPUT - access] [INBOUND routed:eeb3 from dotclaude-skills 2026-10-01] Retire the 17 legacy relay checkpoint TAGS from `refs/tags/` into `refs/relay/ckpt/` (dotclaude-skills id:8206; owner-approved fleet migration 2026-10-01) so `git describe --tags` reports a release and not a checkpoint. **Why the access lane and not the pool lane:** every remaining step PUSHES, and a relay child never pushes. **Acceptance**: `git for-each-ref 'refs/tags/relay-ckpt-*' 'refs/tags/fable-ckpt-*'` is empty locally, and `git ls-remote --tags github | grep -c ckpt` is 0. **Owner run, in order**: (1) `~/.claude/skills/relay/scripts/ckpt-migrate.sh ~/src/zkm/plugins/zkm-ner` -- dry run, expect 0 conflicts, exit 3 means conflicts so STOP and hand back; (2) the same command with `--apply --remote origin` (origin is fievel, private); (3) `git push github --delete $(git for-each-ref --format='%(refname:short)' 'refs/tags/relay-ckpt-*' 'refs/tags/fable-ckpt-*')`, after checking every name matches `^(relay|fable)-ckpt-[0-9]{8}-[0-9]{4}(-[0-9]+)?$`; github is https://github.com/zommuter/zkm-ner.git, the obviously-public case the inbound item pre-approves for deletion. Hygiene only -- relay readers handle both namespaces, so nothing is incorrect until it is done. Re-minted 2026-12-05 by id:540b93 (formerly-76fd). <!-- id:782f66 -->
- [x] [ROUTINE] **Resync both `plugin.yaml` copies with `pyproject.toml`, and make the drift guard metadata-independent** <!-- id:01427c -->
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
  **REOPENED by relay review 2026-12-06 -- the done-check is RED at HEAD and the acceptance was point-in-time.** Executor commit 4400c42 did acceptance (1) honestly for the tree it saw (both copies set to `0.22.0`) and its RELAY_LOG paragraph records that the done-check's "5 passed" was NOT reached (2 passed, 3 failed). The integrate that closed it then minted **v0.23.0** (commit 11820aa), and nothing updates the two `plugin.yaml` copies at bump time: `version-bump.sh` edits `pyproject.toml` plus the lockfile only, and `[repos.zkm-ner]` in `~/.config/relay/relay.toml` declares no `release_hook`. Measured here at HEAD: `pyproject.toml` 0.23.0, both `plugin.yaml` copies 0.22.0, `tests/test_version_consistency.py` 1 passed / 4 failed. A second point-in-time resync would be re-broken by v0.24.0, so the item now carries the durable half.
  **Acceptance (5)**: a new `scripts/sync-plugin-version.py` rewrites both `plugin.yaml` copies from `pyproject.toml` `[project] version`, is idempotent, exits 0, and prints every repo-relative path it CHANGED, one per line and nothing else (the relay `release_hook` contract in `relay/references/conventions.md`: a changed path the hook does not print is a loud refusal at integrate). It accepts the hook's two arguments `<new-version> <level>` for signature compatibility but reads the version from `pyproject.toml`, which version-bump has already written by then, and it never edits `pyproject.toml` itself.
  **Acceptance (6)**: a new test asserts the script repairs a drifted copy and is a no-op on an already-synced tree; after running it the two `tomllib` assertions of (2) are GREEN.
  **OUT of scope, and not a reason to hold this item open**: the two `*_matches_package_metadata` assertions (roadmap:df05). They read `importlib.metadata.version("zkm-ner")`, which reports the MAIN checkout's last `uv sync` (0.20.1 today) and cannot be refreshed from a worktree, see CLAUDE.md. That half plus the `release_hook` wiring is owner work, tracked as id:ec156a.
  **Done-check (supersedes the one above)**: `~/src/zkm/plugins/zkm-ner/.venv/bin/python -m pytest tests/test_version_consistency.py tests/test_sync_plugin_version.py -q` with both `*_matches_pyproject_file` tests and every new test GREEN (the two `*_matches_package_metadata` tests may stay red for the metadata reason above), and `python3 scripts/sync-plugin-version.py 0.0.0 patch` run twice prints paths the first time and nothing the second.
  **VERIFIED GREEN by relay review 2026-12-06 08:43, and the close STANDS -- read the residual-drift note below before reopening it a third time.** Every clause re-derived here, not taken from a commit message. (2): `tests/test_version_consistency.py` was NOT touched in the window (`git diff --stat d89781b..HEAD -- tests/` is the new file alone), and `_pyproject_version()` uses `tomllib` only -- no `importlib.metadata` in the two `*_matches_pyproject_file` assertions. (3): executor commit cad2aef does not touch `pyproject.toml`. (4): `src/zkm_ner/version.py` is absent from the whole window diff, so `model_version()` and the extraction-cache key are untouched. (5)+(6): `scripts/sync-plugin-version.py` matches the `release_hook` contract exactly and is not a superset of it (two args accepted and ignored, version read from `pyproject.toml`, only the two yaml copies written, changed repo-relative paths printed one per line, `pyproject.toml` never edited; the one addition is a `ZKM_NER_ROOT` root override that acceptance 6's hermetic test requires). Run twice by the reviewer on the real tree: first run printed `plugin.yaml` and `src/zkm_ner/plugin.yaml`, second printed nothing, both exit 0. Suite at this commit: `tests/test_version_consistency.py tests/test_sync_plugin_version.py -q` is **6 passed / 2 failed**, the two failures being the out-of-scope `*_matches_package_metadata` pair; full suite 334 passed / 3 failed. `ruff check --line-length 100 --target-version py311` clean on both new files.
  **RESIDUAL DRIFT, and why this is NOT executor work (relay review 2026-12-06 08:43).** Acceptance (1) was RED again when this review opened: the integrate that closed the item minted **v0.24.0** (commit fc3d0e2) while both `plugin.yaml` copies stayed at `0.23.1`, exactly the re-break the reopen note predicted, because `[repos.zkm-ner]` in `~/.config/relay/relay.toml` still declares no `release_hook` (checked at review time). This review repaired it by running the item's OWN landed script, so the copies now read `0.24.0`. The repair is point-in-time BY CONSTRUCTION and the next bump re-breaks it; no change inside this repo can prevent that, because `version-bump.sh` runs after the suite and the only hook that could re-sync lives in fleet config. The item is therefore closed on its executor-doable scope and the durability is id:ec156a's acceptance (`5 passed / 0 failed` in the MAIN checkout). A reviewer finding those two `*_matches_pyproject_file` tests red should re-run the script, not reopen this item, until id:ec156a lands. See the REVIEW_ME box of this review for the fleet-level alternative the owner may prefer.

- [ ] [INPUT - access] **Wire the plugin-version sync into the release bump, and refresh the main checkout's editable install** <!-- id:ec156a -->
  Two owner-only actions behind the remaining `tests/test_version_consistency.py` reds; neither is reachable from a relay worktree. **Why the access lane and not the pool lane:** (1) writes `~/.config/relay/relay.toml`, which is fleet config outside this repo, and (2) needs `uv sync` in the MAIN checkout, which a worktree cannot do (`../..` is the worktree pool directory, and the spaCy model wheels need network; see CLAUDE.md).
  **Owner run, in order**: (1) once id:01427c has landed `scripts/sync-plugin-version.py`, `~/.claude/skills/relay/scripts/relay-state-write.sh toml-set zkm-ner release_hook 'scripts/sync-plugin-version.py'` so every future `version-bump.sh` run re-syncs both `plugin.yaml` copies in the SAME commit as the bump; (2) `cd ~/src/zkm/plugins/zkm-ner && uv sync` so `importlib.metadata.version("zkm-ner")` stops reporting 0.20.1.
  **Acceptance**: `grep -A14 '^.repos.zkm-ner.' ~/.config/relay/relay.toml` shows the `release_hook` line, and `~/src/zkm/plugins/zkm-ner/.venv/bin/python -m pytest tests/test_version_consistency.py -q` is 5 passed / 0 failed in the MAIN checkout.
  **Why it matters, measured 2026-12-06**: `version-bump.sh` edits `pyproject.toml` plus the lockfile only, so the v0.23.0 bump re-broke the drift guard that id:01427c had just closed. Without step (1) the next bump does it again.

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

## Executable queue state (relay review 2026-12-06 08:43)

**ZERO open `[ROUTINE]` items, zero `[HARD]`, zero `[MECHANICAL]`: nothing in this repo is
pool-dispatchable.** id:01427c, the one item the previous review left open, is VERIFIED
GREEN and closed on its executable scope (see its VERIFIED and RESIDUAL DRIFT notes). The
two inbound token re-mints (id:ed5282, id:540b93) stay archived and verified green:
`tests/test_ledger_id_remint.py` is 9/9, neither executor touched a test file, both old
tokens survive in the item ledgers only as `formerly-5a0b` / `formerly-76fd`, and
`RELAY_LOG.md` still carries them untouched as the ratified rules require.

Everything that remains is owner-lane: five items (id:b99e, id:f40c, id:a4bd on the
meeting lane; id:782f66 and id:ec156a on the access lane), plus id:6f3a, id:4d6f70 and
id:aeb97f parked `@owner-gated` on the TODO side. id:ec156a is the one that unblocks a
measurable suite improvement here: it takes the repo from 3 reds to 1 and makes
id:01427c's acceptance (1) survive a release bump instead of being re-repaired every
review.

**Measured suite state at HEAD, 2026-12-06 08:43** (`~/src/zkm/plugins/zkm-ner/.venv/bin/python
-m pytest -q` from the worktree root): **3 failed, 334 passed** -- down from 5 failed
because this review re-ran `scripts/sync-plugin-version.py` after the v0.24.0 bump. Two of
the three are `tests/test_version_consistency.py`. The two `*_matches_pyproject_file`
assertions now PASS (0.24.0 everywhere). The two `*_matches_package_metadata`
assertions are red only because the MAIN checkout's editable install still reports 0.20.1:
that is the `importlib.metadata` blind spot `roadmap:df05` was closed on, it is cured by
`uv sync` in the main checkout (part of id:ec156a) and NOT by any change here, so an
executor must not chase it. The third,
`tests/test_convert.py::test_convert_body_sha256_stable_after_frontmatter_amendment`, is
the core-zkm empty-mapping defect parked as id:aeb97f and routed as routed:f3c82c -- leave
it alone; closing an item here does not require it to go green.

The BDD tier stays human-only: `features/zkm-ner-cli.feature` declares `@manual` scenarios
and this repo pins no BDD runner, so they are a checklist for the owner, never a green
claim. SKIPPED-TIER: bdd -- no runner pinned in this repo.

`uv sync` cannot work in a relay worktree (CLAUDE.md names the interpreter to use
instead); an executor that tries `uv run pytest` here must not read the failure as a red
spec.

### Previous state (relay handoff 2026-12-05), kept for provenance

The handoff promoted three `[ROUTINE]` items with handoff-authored RED specs and predicted
"12 failed, 322 passed", eleven of the twelve being those specs. All three were worked by
executor units the same evening; this review confirms two of them and reopens the third.
