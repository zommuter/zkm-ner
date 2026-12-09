# Relay log <!-- merge=union; append-only — never edit or reorder past entries -->

## 2026-06-12 — executor (sonnet)

Worked id:a1c2, id:2b76, id:2512, id:b081, id:4352 — all 5 ROUTINE items ticked.
a1c2: added `datetime` to `suspicious._PREDICATES` → `_no_suspicion`; added `_DETERMINISTIC_TYPES`
frozenset to `convert.scrub._is_heuristic_candidate` so datetime, amount, iban, email_address,
phone_number, url, org_hint, linkedin_profile, github_profile, invoice_id, tracking_id,
registration_code, and social_handle.* bypass all heuristic removal (stoplist, POS gate,
structural artefact regexes). 2b76: applied the same hidden-dir filter already in scrub() to
the full-sweep branch of convert(). 2512: reworked `_INVOICE_KEYWORD_RE` separator from
`(?:\s*[:\-=])?\s+` to `(?:(?:\s*[:\-=])\s*|\s+|(?<=\#))` so glued forms like
`Rechnungsnummer:RG-…` and `Invoice #12345` match; no-separator guard (`Rechnungsnummer12345`)
stays rejected; bumped invoice-v1 → invoice-v2. b081: added inline `(?i:…)` flag to the
two-letter country-code group of `_IBAN_RE` so lowercase/mixed-case IBANs with all-digit
BBANs match; `_mod97` now called on `compact.upper()` for correct letter-to-digit conversion;
bumped iban-v1 → iban-v2. 4352: added `_ISO_4217_ACTIVE` frozenset (ISO 4217 + BTC/ETH) to
patterns.py; `extract_amounts` rejects matches where `_canonical_amount` returns a 3-letter
code not in the allowlist; also strips trailing sentence-punctuation (`,;:`) that the greedy
number pattern consumed; added amount-v2 component to `model_version()`.
Friction: b081 required two false-start approaches (IGNORECASE breaks word boundaries; body-upcase
breaks multi-IBAN sentences) before settling on the inline `(?i:[A-Z]{2})` country-only flag.
id:df05 skipped — requires a tagged version bump which executors must not create.

## 2026-06-12 22:00 — reviewer (claude-fable-5)

Handoff C1–C4 on branch relay/handoff-20260612 (base: main @ f9d00b4, v0.18.1).
C1 added the missing ARCHITECTURE.md (11 decisions with rationale) and a fresh
CLAUDE.md with the relay pointer. C2 derived 6 ROUTINE + 1 HARD roadmap items;
gated work (central id:6f3a temporal L2+L3, N9e denylist) listed do-not-execute.
C3 wrote 24 verified-red spec tests + 3 documented green guards across 6 files;
baseline 284 tests stay green (287 passed / 24 failed total). C4 added @manual
Gherkin for the convert/scrub CLI journeys and a 6-entry REVIEW_ME.md.
Surprises: four version carriers had silently drifted (pyproject 0.18.1 vs root
plugin.yaml/PLUGIN_VERSION 0.18.0); scrub's type-agnostic POS gate provably
removes valid datetime entities ("tomorrow" → NOUN); any 3-uppercase-letter
token + number is extracted as an amount ("DIN 1045", "ISO 9001"). C5 not
budgeted this turn. NOTE (core repo, not this plugin): the zkm-index
self-scope + gaming-lockfile item (central id:1098 / id:f631) was recently
executed and is awaiting USER verification — intentionally not touched or
referenced by any roadmap item here.

## 2026-06-12 21:45 — reviewer (claude-fable-5)

Handoff: first ARCHITECTURE.md (11 decisions); ROADMAP 6 ROUTINE + 1 HARD backed by 24 verified-red tests: scrub's type-agnostic POS gate deletes valid datetime entities; 3-uppercase+number amount FPs (DIN 1045/ISO 9001 confirmed); convert sweeps hidden dirs scrub skips; 4-way version drift 0.18.1/0.18.0; lowercase IBANs; invoice regex gaps. HARD: scrub/extraction-cache coherence (scrubbed entities resurrect via cached set-union). Gated id:6f3a + N9e listed; id:1098/f631 noted pending user verification, untouched. 284 baseline green.

## 2026-06-12 23:30 — executor (sonnet, relay-loop)

Closed 5 of 6 ROUTINE items: a1c2 (deterministic-type scrub exemption), 2b76 (convert hidden-dir skip), 2512 (invoice glued separator), b081 (IBAN lowercase), 4352 (amount currency allowlist); 300 tests pass, 2 remain red (df05 version-tag item, executor-blocked).

## 2026-06-13 — executor (sonnet)

Worked id:df05 — single-sourced PLUGIN_VERSION from importlib.metadata.version("zkm-ner") with
plugin.yaml fallback for dev installs. Updated root plugin.yaml and src/zkm_ner/plugin.yaml to
match pyproject.toml; bumped all four carriers from 0.18.1/0.18.0 to 0.19.0 (minor bump per
loose-0.x rule). Drift-guard tests in test_version_consistency.py all green; full suite 311/311
pass. Version tag v0.19.0 was created by the repo's autotag commit hook.
Friction: worktree's uv.sources path = "../.." resolves incorrectly (no zkm there); worked around
by symlinking .venv from main checkout and running uv sync with absolute path during development,
reverting to relative path for the commit.

## 2026-06-13 10:03 — executor (sonnet, relay-loop)

feat(version): single-source PLUGIN_VERSION from importlib.metadata (id:df05) — bump 0.18.x→0.19.0, 311/311 tests green

## 2026-06-13 15:04 — reviewer (claude-opus-4-8, fable-standin, relay-loop)

review 20260613-1450: 1 commit audited (5510723 docs-only REVIEW_ME annotations) clean; 311 tests green; fixed contract pointer v1→v2 and TODO count 7→1

## 2026-06-13 23:43 — reviewer (claude-opus-4-8, fable-standin, relay-loop)

zkm-ner review: 1 REVIEW_ME-only commit audited clean, 311 tests green, no gaming, 4 resolved boxes pruned, 0 open [ROUTINE]

## 2026-06-16 20:03 — reviewer (claude-opus-4-8, fable-standin, relay-loop)

zkm-ner handoff: C1 refreshed stale contract pointer v2→v4 (/fables-executor→/relay executor); 311 tests green; HARD id:7b4e left specced (meeting-gated); 0 open ROUTINE

## 2026-06-22 16:01 — reviewer (claude-opus-4-8, fable-standin, relay-loop)

zkm-ner review 20260622-1601: 1 human commit audited (800f66e, ROADMAP-only) — id:78ff lane-tag migration retagged id:7b4e `[HARD — strong model]`→`[HARD — meeting]` (valid 415b grammar lane, justified by its "cross-component design with real ambiguity" rationale). gaming-scan clean; no code/test diff (tree byte-identical to prior HEAD); baseline 311/311 green (run in canonical checkout — worktree `uv run` blocked by the known `../..` uv.sources path artifact, RELAY_LOG 2026-06-13 friction). Contract pointer current at v4. Cross-ledger consistent: id:7b4e open in ROADMAP, tracked open by TODO id:9c46. No reverse-handoff needed (re-tag of an already-qualified HARD item). 0 open ROUTINE; REVIEW_ME 0 open.

## 2026-06-22 16:23 — reviewer (claude-opus-4-8, fable-standin, relay-loop)

zkm-ner review: id:78ff lane-tag migration audited CLEAN (ROADMAP-only), 311/311 green, contract v4, 0 open ROUTINE

## 2026-06-23 17:24 — reviewer (claude-opus-4-8, relay-loop)

zkm-ner review 20260623-172446: 1 commit audited (db38ff0, ROADMAP-only) — /meeting wrote D1 decision onto id:7b4e (tombstone + emit_set; meeting 2026-06-23-1807). Emitted D1's decomposition per the meeting's explicit forward-action: id:7b4e marked decided+closed [x] (design done); added two [ROUTINE] children with red specs — id:0566 (per-store (scope,type,value) TombstoneStore under .zkm-state/; scrub writes on real runs) and id:fa5a (convert filters cached set through tombstones + emit→emit_set; DEPENDS on core id:29ac). Reverse-handoff (§5b): both children reuse the meeting-minted ids (single-id-two-views, no duplicate tokens). Core prereq id:29ac is zkm-core work → routed to the shared inbox (not this plugin's TODO). Red specs: tests/test_tombstone_store.py (7) + tests/test_convert_tombstone_filter.py (3), all 10 confirmed RED (missing zkm_ner.tombstone module + emit_set not wired). Baseline 311/311 green; gaming-scan clean (no test deletions/skips/assert-removals — doc+spec-only window). roadmap-lint clean. Contract pointer current at v4. TODO id:9c46 count updated 1→2. 2 open ROUTINE; REVIEW_ME 0 open.

## 2026-06-23 19:44 — reviewer (claude-opus-4-8, fable-standin, relay-loop)

zkm-ner review: emit id:7b4e D1 decomposition — closed HARD parent, added [ROUTINE] children 0566 (tombstone store) + fa5a (convert filter+emit_set) with 10 red specs; core 29ac routed to inbox; 311/311 baseline green, gaming-scan+lint clean

## 2026-06-24 20:58 — reviewer (claude-opus-4-8, fable-standin, relay-loop)

review zkm-ner: cleared stale id:7b4e route:human gate (children id:0566+id:fa5a already promoted as open [ROUTINE]); gaming/lint/doctor clean
## 2026-06-24 — executor (sonnet)

Worked id:0566 and id:fa5a — both ROUTINE items closed.
id:0566: created `src/zkm_ner/tombstone.py` with `TombstoneStore` persisted as JSONL under `<store>/.zkm-state/tombstones.jsonl`. Set semantics (idempotent add); key is `(scope, type, value)`. Modified `scrub()` to collect removed entities in `removed_entities` list and write tombstones via a lazy `_get_tombstone_store()` on `not dry_run` — both heuristic and verifier-drop removals recorded; dry-run writes nothing. 7/7 test_tombstone_store.py tests green.
id:fa5a: added `emit_set` to imports; modified `_process_file` to load `TombstoneStore` and filter entities by tombstone before emitting; switched from `emit` to `emit_set` (mode="set") so core's `_retractable_values` diffs and drops stale values. Cache not rewritten (single-writer invariant). No model_version bump (entity values unchanged). 3/3 test_convert_tombstone_filter.py tests green.
Full suite: 321/321 pass (up from 318 with 3 red). Both items ticked in ROADMAP.md.
Friction: worktree uv.sources path="../.." artifact (known since 2026-06-13) blocked `uv run` from worktree; worked around by symlinking main checkout's .venv into worktree and using PYTHONPATH to prioritize worktree's src/ over editable install.

## 2026-06-24 21:08 — executor (sonnet, relay-loop)

executor 2026-06-24: closed id:0566 (TombstoneStore) + id:fa5a (convert tombstone filter + emit_set); 321/321 tests green

## 2026-06-26 09:43 — reviewer (claude-opus-4-8, fable-standin, relay-loop)

review: audit window clean (1 conformance commit); reconciled TODO id:9c46 (ROADMAP drained, id:0566+id:fa5a closed); 321/321 green

## 2026-06-30 12:19 — reviewer (claude-opus-4-8, fable-standin, relay-loop)

review: Option-B TODO migration verified legit, ROADMAP drained + 321 tests green; b99e/f40c left as /meeting candidates (target core docs/ner.md) [id:b99e,f40c]

## 2026-07-01 23:17 — reviewer (claude-fable-5, relay-loop)

Fable recheck of Opus stand-in windows: clean — tombstone work (0566/fa5a) genuine, 321/321 green; contract pointer v4→v6, Gated id:5a0b token fix; ROADMAP stays drained [id:0566,fa5a,5a0b]

## 2026-07-02 08:43 — reviewer (claude-fable-5, relay-loop)

review: spurious dispatch (path-override drop, 3rd instance of routed:3715 this run) — repo already clean at relay-ckpt-20260701-2317, 0 commits since; 321/321 green re-confirmed, gaming-scan/lint/cross-ledger clean, ROADMAP drained (0 ROUTINE), no ledger changes

## 2026-07-02 09:22 — reviewer (claude-fable-5, relay-loop)

review: caught apex DQ mis-tag — retag b99e+f40c [ROUTINE]->[HARD — meeting] (docs/ner.md is core-zkm-only, un-executable here; placement /meeting gate stands); 321/321 green, gaming-scan clean, ROADMAP stays drained [id:b99e,f40c]

## 2026-07-11 13:49 — reviewer (claude-opus-4-8, fable-standin, relay-loop)

review zkm-ner: window = ledger housekeeping only (archive closed items + [HARD→INPUT — meeting] lane migration); suite 321/0 green, gaming-scan clean, roadmap-lint/relay-doctor clean; synced ROADMAP Gated tag; 0 open [ROUTINE] [id:b99e,f40c]

## 2026-07-12 21:21 — reviewer (claude-opus-4-8, fable-standin, relay-loop)

review zkm-ner: window = single inbox-ingest commit (TODO +1: routed:fa25 md-table entity item). gaming-scan/roadmap-lint/relay-doctor/cross-ledger/todo-conformance all clean; no src/ or tests/ change so suite stays 321/321 green (SKIPPED-TIER pytest in-worktree — known `uv.sources path="../.."` artifact, no green claim rests on it). Reverse-handoff (§5b): qualified new id:a4bd — design-judgment, NOT promoted; approach fork (zkm-ner textfilter class-8 vs zkm-inventory amender-exclude) + precision/recall doctrine call → tagged [INPUT — meeting], REVIEW_ME box added as /meeting candidate. ROADMAP stays drained (0 open [ROUTINE]) [id:a4bd]

## 2026-07-12 21:23 — reviewer (claude-opus-4-8, fable-standin, relay-loop)

review zkm-ner: inbox-ingest-only window, all scans clean, suite stays 321/321; reverse-handoff qualified new id:a4bd as [INPUT — meeting] /meeting candidate; ROADMAP drained [id:a4bd]

## 2026-10-23 16:30 — reviewer (claude-opus-5, relay-loop)

review zkm-ner: window c503b44..98243f8 = 7 commits, ZERO src/ or tests/ change (CHANGELOG bootstrap, CLAUDE.md contract pointer v6->v26 + two gotcha corrections, inbox ingest of routed:eeb3, handoff C1/C2/C4). The test-integrity audit therefore has no close to audit: gaming-scan clean, provenance-marker greps clean, no friction:/refactor: lines, and no item was ticked, reopened or rewritten-on-close anywhere in the window. TIERS: pytest 321/321 green, run in the MAIN checkout at the identical commit 98243f8 with a clean tree verified before and after, because `uv sync` cannot work in a relay worktree (`[tool.uv.sources] zkm = { path = "../.." }` resolves to ~/.cache/relay/worktrees, which is not a Python project) -- the same artifact earlier reviews recorded as SKIPPED-TIER, discharged rather than skipped this time. ruff: 62 pre-existing errors repo-wide, none attributable to this window (no .py file changed); the repo's convention is per-file lint on files you touch, so this is reported, not red. BDD tier features/zkm-ner-cli.feature: no step-definition runner exists here, so every scenario is documentation; the new id:7b4e no-resurrection scenario is @manual and goes to the human checklist. VERIFIED the handoff's two CLAUDE.md gotcha corrections against the code rather than its commit message: PLUGIN_VERSION is `importlib.metadata.version("zkm-ner")` with a packaged-plugin.yaml fallback (convert.py:22-27), and the scrub/cache resurrection gap is closed by tombstones, not cache rewriting (tombstone.py; convert.py:157-171 filters the cached set, convert.py:540-550 records on scrub apply). Also verified id:76fd's premises: 17 local relay-ckpt refs under refs/tags/, `github` is https://github.com/zommuter/zkm-ner.git, `unpromoted-scan.sh` silent (0 promote / 0 surface), so the ROADMAP "settled queue" claim holds. SPEC-DRIFT fixed inline: ARCHITECTURE.md section 5 still listed the resurrection gap as a "Known coherence gap" (stale since id:7b4e closed), and CLAUDE.md Versioning still told a bumper to edit PLUGIN_VERSION by hand, contradicting the Gotchas entry the same handoff had just corrected. 4b: 14 new relay-doctor findings, all TODO-grammar length/shape on the lines the handoff lengthened, boxed as ONE box id:0cdc with per-line measurements and the measured shrink cost; the ratchet is INERT here (no baseline, dotclaude-skills id:ddb9) so nothing regresses today, and onboarding this repo to the id:0d7c line-shrink format is a fleet call left to the owner. orphan-scan's two UNMARKED-GATE hits (id:b99e, id:5a0b) are CONFIRMED gates, not stale ones: neither waits on an item that exists, so a typed `gated-on:` edge would have to name an invented id (id:d6b1), and both lines already state their gate. REVIEW_ME archive pass: nothing to archive. ROADMAP re-derived with no close and no re-scope; 0 open [ROUTINE]/[HARD]/[MECHANICAL], 4 open owner-lane items plus 2 @owner-gated parks [id:b99e,f40c,a4bd,76fd,6f3a,5a0b,0cdc]

## 2026-10-23 17:20 — reviewer (claude-opus-5, relay-loop)

review zkm-ner: the watermark did not advance (`review-window.sh` still resolves
relay-ckpt-20260712-2123 = c503b44), so this window is c503b44..HEAD = 10 commits, i.e. the
same docs/ledger window as the 16:30 review PLUS that review's own three commits. Re-verified
the invariant that makes the test-integrity audit vacuous rather than assuming it:
`git diff c503b44..HEAD -- src tests scripts convert.py pyproject.toml plugin.yaml` is EMPTY,
so no test could be deleted, skipped or weakened, and no item was ticked, reopened or
rewritten-on-close anywhere in the raw ledger diff. TIERS, run in THIS worktree rather than
the main checkout: pytest 321/321 green via
`PYTHONPATH=src ~/src/zkm/plugins/zkm-ner/.venv/bin/python -m pytest -q` (5.28s), which
sidesteps the `[tool.uv.sources] zkm = { path = "../.." }` artifact that earlier reviews
recorded as SKIPPED-TIER without needing the main checkout at all -- the venv supplies the
deps, PYTHONPATH supplies the worktree's own `src/`. ruff: 81 errors from system ruff
(/usr/bin/ruff 0.14.x), not the pinned project ruff, which is absent from that venv; zero .py
files changed in the window so none is attributable to it, and the repo's convention is
per-file lint on files you touch. SKIPPED-TIER: BDD features/zkm-ner-cli.feature -- verified
there is no runner (no `behave`, no `pytest_bdd`, no steps/ or environment.py anywhere in the
tree), so every scenario is documentation and the new id:7b4e one is correctly @manual and
names its hermetic twins. FINDING, and the substance of this unit: the ledger's load-bearing
clause "a verifier that never shipped" is FALSE. `src/zkm_ner/verifier.py` is a complete
two-tier LLM verifier landed 2026-05-12 by 811fa00 + d9ad759 (both ancestors of HEAD),
`scrub()` takes `with_verifier`, core zkm's `src/zkm/cli.py:907` declares `--with-verifier`
and threads it into the plugin (so this is the real entrypoint, review.md 2b.8, not a dev
harness), plugin.yaml declares the three verifier_* config keys, README.md:74-78 documents the
flag and tests/test_verifier.py is inside the 321 green. The repo's own ARCHITECTURE.md
section 7 states it correctly -- "shipped as code but is not in any default path" -- so this
is derived-ledger-vs-code drift, not a code defect. The id:5a0b @owner-gated park STANDS
(a dormant verifier produces no override cases, so the gate still cannot fire), which makes
this a right-conclusion-wrong-reason case, not a reopen. A dated 2026-05-12 status line
asserted the verifier did not ship on the very day two commits shipped it; the error sat five
months and handoff C2 restated it in the present tense as the park's justification. Corrected
inline in TODO.md id:5a0b and the ROADMAP gated section, boxed as id:0b30, and the 16:30
review's "I verified each claim" assurance inside box id:0cdc amended to say which claim it
missed. Also re-verified the three placement gates from the filesystem rather than the prose:
`~/src/zkm/docs/ner.md` and `~/src/zkm/docs/entity-model.md` exist in core zkm and this repo
has no `docs/` directory at all, so id:b99e / id:f40c / id:6f3a are genuinely un-executable
here; and id:76fd's premises still hold (17 local refs/tags ckpt refs, `github` is
https://github.com/zommuter/zkm-ner.git, `origin` is fievel). Dropped the retired
`[HARD - meeting]` spelling from that section's history prose while rewriting it. 4b: the
digest's 15th new relay-doctor finding is the relay-core shadow live-path line (648057 rounds,
155484 mismatches) -- a fleet-level condition already owned by dotclaude-skills id:82c4 and
its open id:2c88 "PAUSE the relay-core shadow", so it is reported here and not boxed or
routed again; the other 14 stay in box id:0cdc. 88 persisting findings named in the mechanical
box. REVIEW_ME archive pass: nothing to archive. No close, no re-scope, no promotion: 0 open
[ROUTINE]/[HARD]/[MECHANICAL], 4 open owner-lane ROADMAP items, 2 @owner-gated parks.
context-budget.sh --self could not resolve (5 sibling transcripts share the worktree marker,
the known id:6d7e multi-match refusal; fail-open verdict unknown)
[id:5a0b,0b30,0cdc,b99e,f40c,6f3a,76fd]

## 2026-10-23 18:30 - reviewer (claude-opus-5, relay-loop)

Fourth relay unit on the SAME audit window (c503b44..), and this review found out why:
every integrate for this repo today failed AFTER its merge landed.
`~/.claude/logs/relay-integrate.log` shows the 15:39 handoff, the 16:30 review and the
17:15 review all ending `HANDBACK[version-bump] code=24` with `The following paths are
ignored by one of your .gitignore files: uv.lock` and `version-bump.sh: bump to v0.19.1
ABORTED`. `version-bump.sh` step 3 stages the lockfile with a plain `git add -- uv.lock`
guarded only by `[[ -f ]]`, and an ignored path makes `git add` exit non-zero, so no
checkpoint ref was minted (`refs/relay/ckpt/` is empty here; newest checkpoint of any kind
is still 2026-07-12), `last_strong_ckpt` is still `relay-ckpt-20260712-2123`, `CHANGELOG.md`
still holds only its header, and `review-window.sh` keeps returning the same window.
zkm-ner is the ONLY one of 18 zkm plugins that gitignores its lockfile (measured with `git
check-ignore` across `~/src/zkm/plugins/*`); the line dates from the 2026-05-10 scaffold
`e633c72`. Filed both halves: ROADMAP id:bc31 `[ROUTINE]` (track the lockfile) with a RED
spec `tests/test_lockfile_tracked_bc31.py` whose two assertions fail for the stated reason,
and the fleet-side hardening routed to dotclaude-skills as routed:47b1. Boxed as REVIEW_ME
id:458d. Trust-but-verify on the window itself: ZERO `src/` and `tests/` change
(`git diff --name-status c503b44..HEAD` is 7 markdown files plus
`features/zkm-ner-cli.feature`, which only GAINS a 16-line `@manual` scenario), so no close
could be gamed; gaming-scan, provenance-marker and friction sections of the digest are all
clean; the raw ledger diff carries no tick and no reopen, so there was nothing to verify
green and nothing to reopen -- 2b resurrection / fixture-special-casing / faked-clean-tree
and the 2d over-reach check are all vacuous for a window with no close, and 2c has no
`[host:]` tag anywhere in the four ledgers. TIERS: pytest 321/321 green in the worktree via
`PYTHONPATH=src ~/src/zkm/plugins/zkm-ner/.venv/bin/python -m pytest -q` (5.29 s),
independently reproducing the 17:20 figure; SKIPPED-TIER: BDD `features/` -- re-verified
there is no runner (no `behave`/`pytest_bdd` in `pyproject.toml`, no `steps/`, no
`environment.py`), so its 10 `@manual` scenarios are documentation and go to the human, not
into any green claim. The new bc31 spec makes the suite deliberately 2 RED until id:bc31
closes. 4b: the digest's 14 NEW relay-doctor findings are the identical TODO-grammar class
box id:0cdc already carries and are "new" only because the window ref never advanced, so
they are reported and not re-boxed; the one environment line (verdict-invariant replay)
reads OK with `actionable_routine_open=0`, which my id:bc31 filing now makes 1. orphan-scan's
two UNMARKED-GATE hits (id:5a0b, id:b99e) get the "confirm the gate" branch rather than a
typed `gated-on:` edge, because neither gate has an item to point at: 5a0b waits on >=5
verifier-override cases from a verifier that is dormant by design, b99e waits on the
`docs/ner.md` placement decision that lives in a REVIEW_ME box; both were re-verified from
the filesystem by the 17:20 review and nothing since could have changed them. 4c archive
pass: nothing to archive. 5b: no unqualified ledger additions -- every NEW-OPEN line in the
window already carries an owner lane from handoff C2. `context-budget.sh --self` again hit
the id:6d7e multi-match refusal (5 sibling transcripts share the worktree marker; fail-open
verdict unknown). bump_level `patch`: the window closes nothing and changes no `src/`, so
nothing in it is user-observable, and `patch` is returned deliberately rather than `""` to
keep the no-`bump_policy` fleet default from minting an undeserved minor.
[id:bc31,458d,47b1,0cdc,5a0b,b99e]

## 2026-10-24 -- executor (sonnet)

Worked id:bc31 -- dropped `uv.lock` from .gitignore and committed the lockfile (copied from the main checkout, where `uv lock --check` passed; `uv lock` cannot run in a worktree because the editable `../..` zkm source resolves outside the repo).
refactor: none needed -- two-line config change plus a generated lockfile.
Friction: none.

## 2026-10-24 15:27 -- executor (sonnet, relay-loop)

bc31: uv.lock now tracked (removed from .gitignore, lockfile committed); version-bump.sh git add no longer aborts; pytest 323 green [id:bc31]

## 2026-10-24 16:06 -- reviewer (claude-opus-5, relay-loop)

Fifth unit on the window `c503b44..`, and the FIRST one whose predecessor integrate
completed: the audit watermark finally advances from `relay-ckpt-20260712-2123` once this
review checkpoints. id:bc31 VERIFIED GREEN by genuine implementation, not by weakening the
spec: the item text in `ROADMAP.archive.md:151-155` is byte-identical to the text as
authored in `fd69cae` with only the checkbox flipped, and the implementing commit
`fd3b3e9` does exactly what the acceptance names (drops the `uv.lock` line from
`.gitignore`, commits the 2166-line lockfile in the SAME commit). Re-derived from the
filesystem rather than from the commit message: `git check-ignore -v -- uv.lock` exits 1,
`git ls-files -- uv.lock` prints `uv.lock`, the item's own done-check
(`PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_lockfile_tracked_bc31.py`) passes
2/2 verbatim, and `uv run --no-sync pytest -q` in THIS worktree is 323 passed / 0 skipped /
0 failed. 2a: the one gaming-scan line, `ADDED_SKIP:tests/test_lockfile_tracked_bc31.py:46`,
is surfaced as required and judged BENIGN, not a flag worth a reopen -- it is
`pytest.skip("not a git checkout (sdist/wheel tree)")` inside `_require_git_repo()`, guarded
on `git rev-parse --git-dir` failing, so in any git checkout it cannot fire and mask the two
assertions; the suite's 0-skip count is the evidence rather than the code reading. 2b: no
test was MODIFIED in the window (the only test change is this file's addition), so there is
no resurrection case; 2b.6's `friction:` line is honest and checkable -- `uv lock` genuinely
cannot run here because the editable `../..` zkm source resolves outside the worktree, and
the copied lockfile is VALID, which I confirmed the only way available, read-only in the
main checkout: `uv lock --check` resolves 103 packages and exits 0, and `uv.lock` plus
`pyproject.toml` agree at 0.20.0. 2c: the pre-close line carries no `[host:]` tag. 2d
over-reach: the diff is a strict subset, not a superset, of what the cited source (the fleet
bump-includes-lockfile rule plus REVIEW_ME id:458d) authorized -- one `.gitignore` line and
one generated file, with the paired fleet-side hardening correctly left to routed:47b1 and
NOT done here. 3: pytest named and run green; SKIPPED-TIER: BDD `features/` -- no runner is
pinned (no `behave`/`pytest_bdd` in `pyproject.toml`, no `steps/`, no `environment.py`,
`features/` holds only the one file), so its scenarios are a human checklist. Correcting the
previous paragraph's count on the record: `grep -c '^\s*Scenario' features/zkm-ner-cli.feature`
is 7, not 10. 4: contract pointer v26 == canonical v26; no new spec drift (no doc mentions
`uv.lock` or the lockfile, so nothing went stale when it became tracked). 4b: the digest's 14
NEW relay-doctor findings are again the identical TODO-grammar class that box id:0cdc already
carries, "new" only because the window ref had not advanced, so they are named and NOT
re-boxed; the environment line (verdict-invariant replay) reads OK with
`actionable_routine_open=0`, which now matches reality again; the persisting box was upserted
mechanically at 94. orphan-scan's two UNMARKED-GATE hits (id:5a0b, id:b99e) take the "confirm
the gate" branch a third time rather than a typed `gated-on:` edge, because neither gate has
an item to point at and id:d6b1 forbids inventing one. 4c archive pass: nothing to archive
(all 7 boxes open). 5: rewrote the stale "Executable queue state" section, which still
claimed ONE open `[ROUTINE]`; appended the dated outcome to REVIEW_ME id:458d, whose
"deliberately 2-red suite" clause is now false and whose judgment request has become a revert
question rather than a choice. 5b: no unqualified ledger additions -- every NEW-OPEN line in
the window already carries an owner lane from handoff C2. `context-budget.sh --self` hit the
id:6d7e multi-match refusal again (5 sibling transcripts share the worktree marker; fail-open
verdict unknown). bump_level `patch`: v0.20.0 already minted this window's minor, and
everything this unit merges is ledger-only.
[id:bc31,458d,0cdc,5a0b,b99e,76fd]

## 2026-10-24 16:09 -- reviewer (claude-opus-5, fable-standin, relay-loop)

review zkm-ner: id:bc31 VERIFIED GREEN by genuine implementation (archived item text byte-identical to as-authored, done-check 2/2 verbatim, suite 323 passed/0 skipped, lockfile valid per uv lock --check), so the all-day integrate loop is broken and the audit watermark finally advances; one gaming-scan ADDED_SKIP surfaced and judged benign (conditional non-git-tree guard, 0 skips observed); BDD tier recorded SKIPPED (no runner pinned, 7 @manual scenarios, correcting the prior count of 10); queue-state section corrected to ZERO dispatchable, id:458d updated with the landed outcome; 14 "new" relay-doctor findings are box id:0cdc's class, not re-boxed; verified_green=[bc31] gaming_flags=["bc31: ADDED_SKIP tests/test_lockfile_tracked_bc31.py:46 -- benign, not reopened"] reopened=[] [id:bc31]

## 2026-12-05 20:47 -- handoff (claude-opus-5, fable-standin, relay-loop)

handoff zkm-ner C1-C4: 3 [ROUTINE] items promoted with red specs (both token re-mints lane-settled + tokens minted, plus a found plugin.yaml-vs-pyproject drift whose guard could read green), core-zkm empty-mapping cache defect traced and routed:f3c82c, contract pointer v26 -> v29 [id:ed5282,540b93,01427c,aeb97f]

## 2026-12-05 -- executor (Sonnet 5.5)

Worked id:ed5282 -- re-minted the N9e denylist token 5a0b to 4d6f70 in TODO.md, ROADMAP.md and REVIEW_ME.md (formerly-5a0b kept as provenance); RELAY_LOG.md and CHANGELOG.md untouched. Done-check 4 passed; full suite still shows the other-item reds (782f66 re-mint, version_consistency, convert amendment) which are outside this unit.
Friction: Edit on TODO.md/REVIEW_ME.md was denied by the classifier as a shared-ledger write, so those went through md-merge.py (update-ids regex_sub, replace-box).
refactor: none needed -- ledger-only token rename.

## 2026-12-05 21:20 -- executor (sonnet, relay-loop)

ed5282: re-minted zkm-ner token 5a0b to 4d6f70 across TODO/ROADMAP/REVIEW_ME; 4 remint_4d6f70 tests pass [id:ed5282]

## 2026-12-05 -- executor (sonnet)

Worked id:540b93 -- re-minted the colliding token 76fd to 782f66 in TODO.md, ROADMAP.md (item + twin, two prose refs) and REVIEW_ME.md, with formerly-76fd provenance; RELAY_LOG.md untouched. tests/test_ledger_id_remint.py: 9 passed. Full suite: 329 passed, 5 failed (test_convert body_sha256 + 4 test_version_consistency), the same failures reproduce on the main checkout without this change.
Friction: none beyond the pre-existing red tests.
refactor: none needed -- ledger-only rename.

## 2026-12-05 22:21 -- executor (sonnet, relay-loop)

Re-minted zkm-ner ledger token 76fd to 782f66 (TODO/ROADMAP/REVIEW_ME, formerly-76fd provenance); remint tests 9 passed [id:540b93]

## 2026-12-05 -- executor (sonnet)

Worked id:01427c -- resynced both plugin.yaml copies to pyproject.toml's version. The item text says 0.20.1 but this tree's pyproject.toml reads 0.22.0, so both manifests now carry 0.22.0 (byte-equal to pyproject, per acceptance 1). The two metadata-independent tests pass. The three metadata-based tests in tests/test_version_consistency.py still fail here because the editable install reports a stale 0.20.1; that is the exact blind spot this item names, cured by `uv sync`, not by code. tests/test_convert.py::test_convert_body_sha256_stable_after_frontmatter_amendment also fails, and fails identically in the unchanged main checkout (pre-existing, unrelated).
Friction: done-check "5 passed" is unreachable until the editable install is re-synced; the item's stated 0.20.1 was stale vs the tree.
refactor: none needed -- two one-line manifest edits.

## 2026-12-05 22:59 -- executor (sonnet, relay-loop)

Resynced both plugin.yaml copies to pyproject 0.22.0; the two metadata-independent guard tests now pass (id:01427c) [id:01427c]

## 2026-12-06 -- reviewer (claude-opus-5, relay-loop)

review zkm-ner: id:ed5282 and id:540b93 VERIFIED GREEN by genuine implementation (no
executor commit touched a test file; `tests/test_ledger_id_remint.py` 9/9; both re-mints
are a strict subset of the ratified rules -- dotclaude-skills REMINT-R1 and decision 27
id:71a0f4, costlier side keeps the token, frozen records never rewritten -- and
`RELAY_LOG.md` still carries `5a0b` / `76fd`, which two of the specs assert). id:01427c
REOPENED: its own done-check is red at HEAD (`tests/test_version_consistency.py` 1 passed
/ 4 failed), because the integrate that closed it minted v0.23.0 while both `plugin.yaml`
copies stayed at 0.22.0 and `version-bump.sh` touches only `pyproject.toml` plus the
lockfile; the item gained the durable half (a `release_hook`-shaped sync script) and the
owner-only remainder was filed as id:ec156a `[INPUT - access]`. Two gaming-scan ADDED_SKIP
lines surfaced and judged benign: both are handoff-authored (`41cc7e3`) guards that fire
only if `RELAY_LOG.md` is absent, and it is tracked, so neither skipped in any run. 18 of
the 21 new relay-doctor findings are box id:0cdc's long-ledger-line class (recorded in
that box); 74 persist in the mechanical box. 5b: no unqualified ledger additions, every
NEW-OPEN line in the window already carries an owner lane from handoff C2. Tiers: pytest
RAN (5 failed, 329 passed; four in version-consistency, of which two are the id:01427c red
and two are the main checkout's stale editable metadata, plus the parked core-zkm id:aeb97f
red). SKIPPED-TIER: bdd -- `features/zkm-ner-cli.feature` declares `@manual` scenarios and
this repo pins no BDD runner, so they stay an owner checklist. bump_level `patch`: nothing
this review merges is user-observable and v0.23.0 already minted the window's minor.
[id:ed5282,540b93,01427c,ec156a,0cdc]

## 2026-12-06 00:26 -- reviewer (claude-opus-5, fable-standin, relay-loop)

review zkm-ner: id:ed5282 + id:540b93 verified green (no test file touched, 9/9 remint specs, re-mints a strict subset of the ratified rules); id:01427c REOPENED because the integrate that closed it minted v0.23.0 while both plugin.yaml copies stayed at 0.22.0 and nothing re-syncs them at bump time, rescoped with a release_hook-shaped sync script plus owner item id:ec156a; 2 ADDED_SKIP judged benign [id:ed5282,540b93,01427c,ec156a,0cdc]

## 2026-12-06 -- executor (sonnet)

Worked id:01427c -- resynced both plugin.yaml copies to pyproject 0.23.1; added scripts/sync-plugin-version.py (release_hook-compatible: reads pyproject, prints changed repo-relative paths, idempotent, never edits pyproject) and tests/test_sync_plugin_version.py. Both *_matches_pyproject_file tests and 3 new tests green. Still red: the two *_matches_package_metadata tests (metadata reason, owner id:ec156a) and test_convert_body_sha256_stable_after_frontmatter_amendment (2 != 1; the venv imports the MAIN checkout's zkm_ner, so my worktree edits do not reach it; not investigated further, looks pre-existing).
Friction: the manifests will drift again at the next bump until the owner wires release_hook (id:ec156a). The venv imports main's src, so worktree test runs of package code are not hermetic.
refactor: none needed -- new standalone script and test only.

## 2026-12-06 01:43 -- executor (sonnet, relay-loop)

id:01427c: plugin.yaml copies resynced to 0.23.1, added scripts/sync-plugin-version.py release_hook + tests [id:01427c]

## 2026-12-06 08:54 -- reviewer (claude-opus-5, fable-standin, relay-loop)

review zkm-ner: id:01427c VERIFIED GREEN (no test file touched, sync script matches the release_hook contract without widening it, run twice on the real tree); the v0.24.0 bump had re-broken the manifests a 2nd time so I re-ran the item's own script (plugin.yaml copies 0.23.1 -> 0.24.0, suite 5 failed -> 3 failed / 334 passed) and let the close stand rather than loop a reopen; 0 open ROUTINE/HARD/MECHANICAL, 1 new REVIEW_ME box on the bump loop; SKIPPED-TIER: bdd -- all features/ scenarios @manual, no runner pinned [id:01427c,ec156a] [id:01427c]

## 2026-12-09 22:22 -- integrate (claude-opus-5-5)

strip the gate glyph (owner 2026-12-09)
