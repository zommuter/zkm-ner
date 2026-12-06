# Changelog

<!-- DERIVED at relay integrate from existing relay state (report.summary + worked ids) by
     relay/scripts/changelog-append.sh (id:b8fa). Newest release first; never hand-edit or
     reorder past buckets. RELEASE-bucketed by version (## vX.Y.Z — DATE): the reviewer's bump
     at integrate (id:e647) supplies the version. Started from now; history is NOT backfilled
     (per-close tags are unrecoverable). Design: dotclaude-skills
     docs/meeting-notes/2026-07-17-1541-semver-trigger-and-fleet-changelog.md (D2/D4). -->

## v0.24.1 -- 2026-12-06

- review zkm-ner: id:01427c VERIFIED GREEN (no test file touched, sync script matches the release_hook contract without widening it, run twice on the real tree); the v0.24.0 bump had re-broken the manifests a 2nd time so I re-ran the item's own script (plugin.yaml copies 0.23.1 -> 0.24.0, suite 5 failed -> 3 failed / 334 passed) and let the close stand rather than loop a reopen; 0 open ROUTINE/HARD/MECHANICAL, 1 new REVIEW_ME box on the bump loop; SKIPPED-TIER: bdd -- all features/ scenarios @manual, no runner pinned [id:01427c,ec156a] (id:01427c)

## v0.24.0 -- 2026-12-06

- id:01427c: plugin.yaml copies resynced to 0.23.1, added scripts/sync-plugin-version.py release_hook + tests (id:01427c)

## v0.23.1 -- 2026-12-06

- review zkm-ner: id:ed5282 + id:540b93 verified green (no test file touched, 9/9 remint specs, re-mints a strict subset of the ratified rules); id:01427c REOPENED because the integrate that closed it minted v0.23.0 while both plugin.yaml copies stayed at 0.22.0 and nothing re-syncs them at bump time, rescoped with a release_hook-shaped sync script plus owner item id:ec156a; 2 ADDED_SKIP judged benign (id:ed5282,540b93,01427c,ec156a,0cdc)

## v0.23.0 -- 2026-12-05

- Resynced both plugin.yaml copies to pyproject 0.22.0; the two metadata-independent guard tests now pass (id:01427c) (id:01427c)

## v0.22.0 -- 2026-12-05

- Re-minted zkm-ner ledger token 76fd to 782f66 (TODO/ROADMAP/REVIEW_ME, formerly-76fd provenance); remint tests 9 passed (id:540b93)

## v0.21.0 -- 2026-12-05

- ed5282: re-minted zkm-ner token 5a0b to 4d6f70 across TODO/ROADMAP/REVIEW_ME; 4 remint_4d6f70 tests pass (id:ed5282)

## v0.20.2 -- 2026-12-05

- handoff zkm-ner C1-C4: 3 [ROUTINE] items promoted with red specs (both token re-mints lane-settled + tokens minted, plus a found plugin.yaml-vs-pyproject drift whose guard could read green), core-zkm empty-mapping cache defect traced and routed:f3c82c, contract pointer v26 -> v29 (id:ed5282,540b93,01427c,aeb97f)

## v0.20.1 -- 2026-10-24

- review zkm-ner: id:bc31 VERIFIED GREEN by genuine implementation (archived item text byte-identical to as-authored, done-check 2/2 verbatim, suite 323 passed/0 skipped, lockfile valid per uv lock --check), so the all-day integrate loop is broken and the audit watermark finally advances; one gaming-scan ADDED_SKIP surfaced and judged benign (conditional non-git-tree guard, 0 skips observed); BDD tier recorded SKIPPED (no runner pinned, 7 @manual scenarios, correcting the prior count of 10); queue-state section corrected to ZERO dispatchable, id:458d updated with the landed outcome; 14 "new" relay-doctor findings are box id:0cdc's class, not re-boxed; verified_green=[bc31] gaming_flags=["bc31: ADDED_SKIP tests/test_lockfile_tracked_bc31.py:46 -- benign, not reopened"] reopened=[] (id:bc31)

## v0.20.0 -- 2026-10-24

- bc31: uv.lock now tracked (removed from .gitignore, lockfile committed); version-bump.sh git add no longer aborts; pytest 323 green (id:bc31)
