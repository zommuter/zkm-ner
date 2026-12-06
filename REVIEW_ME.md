# Human review queue <!-- budget: 15 min -->

Judgment calls encoded in red tests — confirm or correct the interpretation.
Max ~10 open boxes; the reviewer prunes resolved ones each review turn.

R1 judgment calls confirmed by user 2026-06-13 (batch triage, commit 6e4706d);
their roadmap items (a1c2, 2b76, 2512, df05) are closed and verified green.

- [ ] **b99e + f40c target core `docs/ner.md`, not a file in this repo.** The
  Option-B migration (zkm meeting 2026-06-30-1004) moved these two doc-doctrine
  items into zkm-ner's TODO because NER doctrine is conceptually zkm-ner's — but
  the file they edit, `docs/ner.md`, lives in the **core zkm repo**, not the
  zkm-ner plugin repo. As written they are NOT one-Sonnet-session zkm-ner
  executor specs (an executor in this worktree cannot edit a sibling repo). They
  are deliberately left in TODO (not promoted to ROADMAP) pending a placement
  decision — **/meeting candidate**: relocate `docs/ner.md` (or its NER-precision
  §) into zkm-ner, OR route these two doc edits to the core zkm ledger. f40c's
  code half (freeze allowlist at ISO-4217 ∪ {BTC,ETH}) already shipped as the
  closed ROADMAP item id:4352 — only the `ner.md` documentation remains.
  (Review 2026-06-30; relay-doctor flagged "ROADMAP drained, 3 unpromoted TODO" —
  4d6f70/6f3a are already in ROADMAP's Gated section, this box covers b99e+f40c.)
  **Update 2026-07-02 (review):** an apex DQ triage (commit e7eb3ce) lane-tagged
  both items `[ROUTINE]` without resolving this placement question — that tag
  would have made unpromoted-scan demand a handoff promoting un-executable
  cross-repo specs into this ROADMAP. Review retagged both to `[HARD — meeting]`
  (verified `docs/ner.md` exists only in core zkm; this repo has no `docs/`).
  The /meeting placement decision above is still the unblock; if it chooses
  "route to core", close both here with a pointer and inbox-route the doc edits.

- [ ] **a4bd (routed:fa25 from zkm-inventory) — md-table entity extraction: /meeting
  candidate, NOT a promotable [ROUTINE].** zkm-inventory's drive/device markdown tables
  make the amender emit spurious `scope:body` org/person entities from pipe-table header
  and data cells (Value/Location/Status), and the write-back then breaks CLI-level
  idempotence of downstream converts. Two genuinely divergent fixes: **(A)** zkm-ner side
  — extend `textfilter.py` with a new "class-8" table-cell filter (natural home: the file
  already has class-1/5/7 pipe/separator/empty-cell filters, so an executor would slot it
  there); **(B)** zkm-inventory side — `amender-exclude` the inventory md so it never runs
  NER over structural tables. (A) also carries a precision/recall sub-judgment: dropping
  *header* tokens is safe, but blanket-excluding *all* table cells would silently drop
  legitimate entities that live inside data tables (a contacts/asset table listing real
  people/orgs) — exactly the class of call the NER **precision doctrine** (id:b99e, still
  meeting-gated on placement) governs. Because (A)-vs-(B) is cross-repo and the "which
  tokens" line is a doctrine call, the reviewer left it in TODO as `[INPUT — meeting]`
  rather than writing a red spec that would prematurely commit to approach (A). Meeting
  should pick A/B and, if A, the drop granularity (header-only vs cell-content heuristic).
  (Qualified — reverse-handoff — by relay review 2026-07-12.)

- [ ] **This repo now has ZERO pool-dispatchable work, and ONE of its four open items is
  cheap for you to discharge today: id:782f66.** Handoff C2 (2026-10-23) settled the last
  three untagged TODO items, so `unpromoted-scan.sh` reports 0 promote / 0 surface and the
  pool will correctly classify zkm-ner idle from here on. The queue is not drained by
  accident -- it is four items, all on owner lanes: id:b99e + id:f40c + id:a4bd need the
  `/meeting` calls the two boxes above describe, and id:6f3a / id:4d6f70 are parked
  `@owner-gated` behind gates that cannot currently fire. **id:782f66 is different and needs
  no meeting**: it is pure hygiene (17 legacy `relay-ckpt-*` tags still sit in
  `refs/tags/`, so `git describe --tags` names a checkpoint instead of a release), the
  fleet migration is already owner-approved (2026-10-01), and the only reason relay cannot
  do it is that every step pushes. The ROADMAP item carries the three commands in order and
  a machine-checkable acceptance. **Judgment to confirm or correct:** I tagged it
  `[INPUT - access]` rather than `[MECHANICAL]`. A mechanical-daemon run could technically
  execute it, but step 3 deletes tags on a PUBLIC remote
  (`github.com/zommuter/zkm-ner`), which is irreversible from the daemon's side and needs
  live push credentials -- so I put it on the human lane. Say so if you would rather it
  were daemon-run, and it can be re-laned with an A2 recipe.
  (Handoff C4, 2026-10-23.)

- [ ] **Every relay integrate for zkm-ner has failed AFTER the merge all day, and that is
  why this repo keeps getting reviewed: `uv.lock` is gitignored here.** The merges land, the
  post-merge steps do not. From `~/.claude/logs/relay-integrate.log`, all three of today's
  integrations -- 15:39 handoff, 16:30 review, 17:15 review, run
  relay-20261023-150149-13504 -- end with the same four lines:
  `integrate.sh HANDBACK[version-bump] code=24`, `Resolved 103 packages`,
  `The following paths are ignored by one of your .gitignore files: uv.lock`,
  `version-bump.sh: bump to v0.19.1 ABORTED; restored pyproject.toml and uv.lock`. So no
  `relay-ckpt-*` ref was minted (`git for-each-ref refs/relay/ckpt/` is EMPTY; the newest
  checkpoint of any kind is still the 2026-07-12 one), `relay.toml`'s
  `last_strong_ckpt` is still `relay-ckpt-20260712-2123`, `CHANGELOG.md` still has only its
  header, and `review-window.sh` keeps resolving the audit window to
  `c503b44..` -- so the pool dispatched `review` on the SAME already-audited window three
  times today and this is the fourth unit on it. Nothing is corrupt and nothing was lost;
  the cost is the loop. **Mechanism**: `version-bump.sh` step 3 stages the lockfile with a
  plain `git add -- uv.lock`, guarded only by the file existing, and an ignored path makes
  `git add` exit non-zero. zkm-ner is the only one of 18 zkm plugins that ignores its
  lockfile -- the line comes from the 2026-05-10 scaffold `e633c72` and has never been
  revisited, so it reads as scaffold residue rather than a decision. **Two remedies, both
  filed, neither taken by this review**: the repo half is ROADMAP id:bc31 `[ROUTINE]` with a
  red spec (`tests/test_lockfile_tracked_bc31.py`) -- track the lockfile like the siblings;
  the fleet half is routed to dotclaude-skills as routed:47b1 -- a repo may legitimately
  ignore a lockfile and the bump should not die on it mid-integrate. **Judgment to confirm
  or correct**: I treated "track `uv.lock`" as conformance (bump-includes-lockfile, 17 of 18
  siblings) rather than as a new policy call, so an executor may just do it; say so if you
  deliberately keep this plugin's lockfile out of git, in which case DELETE
  `tests/test_lockfile_tracked_bc31.py` (it would otherwise stay red forever), close
  id:bc31 as wont-fix, and routed:47b1 becomes the only fix. Note the suite is
  deliberately 2-red until one of those two things happens -- that is the red-spec
  convention this ROADMAP declares, not a regression. (Relay review 2026-10-23.)
  **UPDATE (relay review 2026-10-24): the remedy LANDED and the loop is broken.** An
  executor took the first path in commit `fd3b3e9` -- dropped the `uv.lock` line from
  `.gitignore` and committed the 2166-line lockfile in the SAME commit, which is what the
  acceptance asked for. Verified here, not taken from the commit message:
  `git check-ignore -v -- uv.lock` exits 1, `git ls-files -- uv.lock` prints `uv.lock`, and
  `uv lock --check` in the main checkout resolves 103 packages clean, so the copied lockfile
  is valid and in sync with `pyproject.toml`. The integrate that followed is the first one to
  complete: v0.20.0 is released, `CHANGELOG.md` has its first entry, and checkpoint
  `relay-ckpt-20261024-1527` exists where `git for-each-ref refs/relay/ckpt/` was empty. The
  suite is 323/323 with ZERO skips, so the sentence above about a deliberately 2-red suite is
  now STALE. Your call is still yours, but it is now a REVERT rather than a choice: if you do
  deliberately keep this plugin's lockfile out of git, say so and the `.gitignore` line plus
  `tests/test_lockfile_tracked_bc31.py` come back out. routed:47b1, the fleet-side hardening
  so that no repo can lose an integrate this way again, is untouched and still pending in
  dotclaude-skills.
  <!-- id:458d -->

- [ ] **101 persisting relay-doctor findings present (not re-boxed); revisit when convenient** -- updated 2026-12-06; ids: id:a760, id:0b30, id:d4b2, id:ddb9, id:6f3a, id:2d17, id:4d6f70, id:b99e, id:4352, id:f40c, id:a4bd, id:8206, id:540b93, id:782f66, id:ed5282, id:01427c, id:ec156a, id:aeb97f, id:053871, id:93d453, id:9ff5, id:129a, id:ffdd44, id:ba95, id:4484, id:6e8093, id:cfe7e1, id:1c4d, id:678e, id:eaf1, id:0c5925, id:0a0b, id:f032, id:0d2b26, id:41a8, id:2c88, id:04d6; 53 without an id; see them in full: `~/.claude/skills/relay/scripts/relay-doctor.sh "$(pwd)"` (review.md 4b, owner-ratified 2026-10-08, decision 33) <!-- relay-doctor-persisting -->

- [ ] **All 14 NEW relay-doctor findings this review are one class: the `TODO.md` lines
  the 2026-10-23 handoff lengthened, four of them now far over the 500-char grammar
  budget, and nothing in this repo enforces that budget.** Head length measured today:
  id:782f66 2320, id:4d6f70 1173, id:6f3a 1088, id:b99e 578 (id:f40c is 349, under budget,
  and contributes only the shape-new / title-long pair; id:a4bd at 893 is a PERSISTING
  finding, not new). The handoff appended its park/lane reasoning inline, which is why
  they grew; the reasoning itself is
  mostly correct, but NOT entirely: relay review 2026-10-23 found one clause FALSE (the
  N9e park's "a verifier that never shipped") and corrected it inline -- see REVIEW_ME
  id:0b30. Read the "I verified each claim" assurance in this box as superseded by that. Two reasons this is a box and
  not a fix: (1) the grammar ratchet is INERT here, with no baseline installed
  (dotclaude-skills id:ddb9), so the findings are advisory and nothing regresses today;
  (2) the remedy is the ratified line-shrink format (dotclaude-skills id:0d7c, migration
  id:55f6), which relocates head prose into `docs/ledger-notes/<id>.md`, and onboarding
  another repo to that format is a fleet decision, not something a review child should
  take unilaterally. Measured, so the cost is known:
  `python3 ~/src/dotclaude-skills/tools/ledger-shrink.py --file TODO.md --root . --dry-run`
  reports 5 of 6 item lines over budget and would take `TODO.md` from 7087 to 1983 chars
  with no lane change. **Decision wanted:** onboard zkm-ner to the
  line-shrink format (and install the conformance baseline so the ratchet is live), or
  leave the long lines and accept the standing findings. (Relay review 2026-10-23.)
  **UPDATE (relay review 2026-12-06): the same class is back as 18 of this review's 21 NEW
  relay-doctor findings, and the decision below is still the only thing that would retire
  it.** They are `length-over-budget` / `length-unshrinkable` / `shape-new` /
  `grammar-item-title-long` triples on five `TODO.md` lines: id:4d6f70 and id:782f66 (the
  two re-minted lines -- the token changed, so the finding text changed and the set diff
  reports them as new), the two ticked re-mint items id:ed5282 / id:540b93, the ticked
  id:01427c, and id:aeb97f, which the 2026-12-05 handoff added at 1275 chars. Nothing
  regressed: there is still no conformance baseline installed here, which is why every line
  reads "not baselined" and why the findings stay advisory. The other 3 new findings are the
  two `marker-excluded` lines for the real `@owner-gated` parks (id:4d6f70, id:aeb97f),
  which I checked are genuine gates and not prose naming the marker, plus their summary
  line. 74 findings persist, carried by the mechanical box above.
  <!-- id:0cdc -->

- [ ] **Two calls from the 2026-12-05 handoff, both reversible, neither urgent.** (1) **I
  routed a core-zkm bug instead of greening this repo's suite.** The one non-spec red here,
  `test_convert_body_sha256_stable_after_frontmatter_amendment`, is a genuine core-zkm
  defect: `_rewrite_frontmatter` branches on `post.metadata or not raw_fm.strip()`, so a
  document whose frontmatter is a literal `{}` takes the id:d4b2 not-a-mapping path and the
  whole original text, `---` boundaries included, is spliced back as BODY. The cache key
  then moves and the extractor re-runs, which is exactly the invariant CLAUDE.md documents
  as must-not-happen. I probed all three shapes: non-empty frontmatter and
  no-frontmatter-at-all are correct, only the empty mapping breaks -- so real-world impact
  is probably small, which is why this is a box and not an alarm. Routed to core zkm as
  routed:f3c82c and parked here as id:aeb97f. **The alternative I rejected:** giving
  `conftest.make_md` non-empty metadata would make this repo's suite 323-green in one line
  while the defect keeps shipping. Say so if you would rather have the green suite now and
  the core fix later, and that one-line change is the remedy. (2) **The two token re-mints
  will edit the boxes above.** id:ed5282 / id:540b93 rewrite every reference to the two old
  tokens in `TODO.md`, `ROADMAP.md`, the archives AND `REVIEW_ME.md` to the new tokens
  `4d6f70` / `782f66`, keeping each old one only as `formerly-5a0b` / `formerly-76fd`. So
  four lines of your existing boxes change wording; `RELAY_LOG.md` and `CHANGELOG.md` are
  left untouched on purpose and a guard test asserts they still carry the old tokens. I
  also chose 6-hex replacements, which is this repo's width per
  `meeting/append.sh resolve_id_width` (no `.ledger-id-width` opt-out), not the 4-hex shape
  most of this repo's older ids have. Say so if you want the review-queue prose left alone
  or a 4-hex token instead; both are one-line changes to the ROADMAP acceptance before an
  executor picks it up. (Handoff C4, 2026-12-05.) <!-- id:732084 -->

- [ ] **A load-bearing ledger clause was FALSE: "a verifier that never shipped". The
  verifier shipped on 2026-05-12 and is reachable from the real CLI.** Evidence, all
  re-derived from the code this review, not from a doc: `src/zkm_ner/verifier.py` is a
  complete two-tier LLM verifier landed by `811fa00` (feat N9d-1-6) and `d9ad759`
  (fix N9d-7), both ancestors of HEAD; `scrub()` in `src/zkm_ner/convert.py` takes
  `with_verifier` / `with_verifier_control_pct` and wires them through; core zkm's
  `src/zkm/cli.py:907` declares `--with-verifier` and passes it into the plugin, so this
  is a shipped user-facing path and not a dev harness (review.md 2b.8); `plugin.yaml`
  declares `verifier_model` / `verifier_endpoint` / `verifier_key`; `README.md:74-78`
  documents the flag; `tests/test_verifier.py` is in the 321-green suite. **The repo's own
  `ARCHITECTURE.md` section 7 had it right all along** -- "the verifier shipped as code but
  is not in any default path" -- so this is derived-ledger-vs-code drift, not a code defect.
  **What does NOT change:** the id:4d6f70 park stands. The N9e gate needs >=5
  verifier-override cases and a DORMANT verifier produces none, so the conclusion was right
  for the wrong reason. **Why it is worth your minute:** a dated 2026-05-12 status line said
  the verifier did not ship on the very day two commits shipped it, the error sat
  unchallenged for five months, and handoff C2 (2026-10-23) restated it in the PRESENT tense
  as the justification for parking the item `@owner-gated`. Corrected inline in `TODO.md`
  and `ROADMAP.md` by relay review 2026-10-23, so nothing is pending unless you want to
  confirm the original 2026-05-12 intent was "dormant" rather than something else -- e.g.
  that the Gate C closure deliberately left the code in and unwired. (Relay review
  2026-10-23.) <!-- id:0b30 -->

- [ ] **I REOPENED a closed item, and the reason is a loop you may want closed at the fleet
  level instead: every release bump re-breaks this repo's `plugin.yaml` drift guard.**
  Measured at HEAD, not taken from a commit message: `pyproject.toml` says `0.23.0`, both
  `plugin.yaml` copies say `0.22.0`, and
  `~/src/zkm/plugins/zkm-ner/.venv/bin/python -m pytest tests/test_version_consistency.py -q`
  is 1 passed / 4 failed. Sequence: the executor resynced both copies to the then-current
  `0.22.0` (commit `4400c42`) and reported honestly in `RELAY_LOG.md` that the item's
  done-check ("5 passed") was NOT reached, 2 passed and 3 failed; the integrate that merged
  it then minted **v0.23.0** (commit `11820aa`) in the same run, and `version-bump.sh` edits
  `pyproject.toml` plus the lockfile only. So the drift the item exists to remove was back
  within one commit of its close. **What I did**: reopened ROADMAP id:01427c (moved out of
  `ROADMAP.archive.md`, TODO twin unticked) and gave it the durable half -- a
  `scripts/sync-plugin-version.py` written to the relay `release_hook` contract -- and filed
  the owner-only remainder as id:ec156a `[INPUT - access]`: record the hook in
  `~/.config/relay/relay.toml` and run `uv sync` in the main checkout. **Judgment to confirm
  or correct, three parts.** (1) I reopened rather than filing a fresh item, because the
  acceptance was point-in-time and a second resync would be re-broken by v0.24.0; say so if
  you would rather have the close stand and the sync be new work. (2) I did NOT reopen
  `roadmap:df05` ("single-source the plugin version"), although its two
  `*_matches_package_metadata` assertions are also red and its claim is not literally true:
  the two `plugin.yaml` copies still carry a hand-written literal, which is why the bump can
  desynchronise them at all. I treated id:01427c's acceptance (5) as subsuming it. (3) The
  remaining red of those two is an environment artifact -- `importlib.metadata` reports the
  main checkout's last `uv sync`, 0.20.1 -- so it is in id:ec156a, not in executor scope. A
  smaller note for the record: id:01427c cites no ratified source outside this repo
  (review.md 2d.5); its basis is the handoff's own measurement, which I re-derived, so I let
  that pass rather than box it separately. (Relay review 2026-12-06.)

- [ ] **The loop the box above predicted HAS fired a second time, so this repo now needs one
  of your two actions every release until you pick a fix: either id:ec156a, or the fleet-level
  change.** Measured at HEAD before I touched anything: `pyproject.toml` `0.24.0`, both
  `plugin.yaml` copies `0.23.1`,
  `~/src/zkm/plugins/zkm-ner/.venv/bin/python -m pytest tests/test_version_consistency.py -q`
  2 passed / 4 failed. The executor did its half honestly -- `scripts/sync-plugin-version.py`
  landed, written to the `release_hook` contract, with three new tests, and its `RELAY_LOG.md`
  paragraph says in advance that "the manifests will drift again at the next bump until the
  owner wires `release_hook`". Then the same run's integrate minted **v0.24.0** (commit
  fc3d0e2) and did exactly that. **What I did, and the one judgment I want corrected or
  confirmed**: I ran the item's own script (copies now `0.24.0`, both
  `*_matches_pyproject_file` tests green, full suite 334 passed / 3 failed) and I **let the
  close STAND** rather than reopening id:01427c a third time, because the executor-doable
  scope is complete and verified and a reopen would re-dispatch a point-in-time resync that
  the next bump re-breaks -- a dispatch loop, not work. Say so if you would rather see it
  reopened and held open until id:ec156a lands. **Three ways to stop this, cheapest first.**
  (1) **id:ec156a as written**: record `release_hook = "scripts/sync-plugin-version.py"` in
  `[repos.zkm-ner]` and `uv sync` the main checkout. Two commands, takes the repo from 3 reds
  to 1, and it is already specified with a machine-checkable acceptance. (2) **Fleet level**:
  `version-bump.sh` could look for a conventional in-repo sync script instead of requiring
  every repo to be registered in `relay.toml` by hand -- a dotclaude-skills item, not a
  zkm-ner one, and worth considering only if other plugin repos carry the same
  manifest-copy shape. (3) **Design change in this repo**: drop the `version:` field from
  both `plugin.yaml` copies and have zkm's plugin discovery read the package metadata, which
  deletes the drift surface rather than policing it. That one is a core-zkm contract
  question, so it is a `/meeting` candidate and I did NOT mint an item for it.
  (Relay review 2026-12-06 08:43.)
