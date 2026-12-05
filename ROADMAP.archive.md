# ROADMAP archive
- [x] Exempt deterministic entity types from scrub/suspicious name-shape heuristics [ROUTINE] <!-- id:a1c2 -->
  - **Acceptance**: `scrub()` applies its heuristic removal chain (stoplists,
    structural/section-link regexes, isolated-POS gate) only to NER-derived
    types (`person`, `org`, `loc`, `misc`) and unknown types; deterministic
    types (`datetime`, `amount`, `iban`, `email_address`, `phone_number`,
    `url`, `org_hint`, `linkedin_profile`, `github_profile`, `invoice_id`,
    `tracking_id`, `registration_code`, `social_handle.*`) are never removed by
    those heuristics. `is_suspicious("datetime", …)` returns `None` (new
    dispatch entry — canonicalisation already validated the span). Existing
    scrub behaviour for NER types is unchanged (current test_scrub.py stays green).
  - **Tests**: `tests/test_scrub_type_awareness.py` — `test_scrub_keeps_datetime_relative_value`,
    `test_scrub_keeps_german_datetime_value`, `test_scrub_keeps_pattern_type_with_stoplist_value`,
    `test_scrub_still_drops_ner_person_stoplist_value`,
    `test_suspicious_datetime_numeric_not_suspicious`,
    `test_suspicious_datetime_time_not_suspicious` (currently RED)
  - **Done-check**: `uv run pytest tests/test_scrub_type_awareness.py tests/test_scrub.py tests/test_suspicious.py`
  - **Context**: `src/zkm_ner/convert.py::scrub` (`_is_heuristic_candidate`),
    `src/zkm_ner/suspicious.py` (`_PREDICATES`). See ARCHITECTURE.md §6–7.
    Scrub-only change — no extraction-output change, no `model_version` bump.
- [x] Validate amount currency codes against a known-currency allowlist [ROUTINE] <!-- id:4352 -->
  - **Acceptance**: `extract_amounts` no longer emits `amount` entities for
    3-uppercase-letter tokens that are not currencies (`DIN 1045`, `ISO 9001`,
    `MEZ 14` produce no amount); all ISO 4217 active codes plus `BTC`/`ETH`
    still extract in both prefix and suffix position; symbol forms (`€`, `SFr.`,
    `CHF`) unaffected. Bump a new `amount-v2` (replacing `amount`'s share of the
    extractor key — add `amount-v2` alongside the existing components) in
    `model_version()`.
  - **Tests**: `tests/test_amount_currency_allowlist.py` — `test_din_standard_not_amount`,
    `test_iso_standard_not_amount`, `test_timezone_abbrev_not_amount`,
    `test_real_codes_still_extracted_prefix`, `test_real_codes_still_extracted_suffix`,
    `test_crypto_tickers_allowed`, `test_model_version_bumped_for_amount_allowlist` (currently RED)
  - **Done-check**: `uv run pytest tests/test_amount_currency_allowlist.py tests/test_extract_amounts.py`
  - **Context**: `src/zkm_ner/patterns.py::extract_amounts` (filter after
    `_canonical_amount`, which does NOT validate codes — `zkm.canonical` is core
    and read-only from here, so the allowlist lives in this plugin).
    `src/zkm_ner/version.py`. ARCHITECTURE.md §2, §5.
- [x] Skip hidden directories in convert's full-store sweep [ROUTINE] <!-- id:2b76 -->
  - **Acceptance**: `convert(store, cfg)` with `created=None` ignores `.md`
    files under any dot-prefixed directory (e.g. `.zkm-state/`, `.git/`),
    using the same path predicate as `scrub()`. An explicit `created=[…]` list
    is honoured verbatim (caller's responsibility — no filtering).
  - **Tests**: `tests/test_convert_hidden_dirs.py` —
    `test_full_sweep_skips_dot_directories`,
    `test_full_sweep_still_processes_visible_files`,
    `test_created_list_not_filtered` (currently RED)
  - **Done-check**: `uv run pytest tests/test_convert_hidden_dirs.py tests/test_convert.py`
  - **Context**: `src/zkm_ner/convert.py::convert` (`md_files = …rglob…`) vs the
    dot-dir filter in `scrub()`. No extraction-output change for visible files
    → no `model_version` bump.
- [x] Single-source the plugin version (pyproject ↔ plugin.yaml ×2 ↔ PLUGIN_VERSION) [ROUTINE] <!-- id:df05 -->
  - **Acceptance**: `zkm_ner.convert.PLUGIN_VERSION` is derived at import via
    `importlib.metadata.version("zkm-ner")` (fallback: parse the packaged
    `src/zkm_ner/plugin.yaml` when metadata is unavailable); both `plugin.yaml`
    copies carry the pyproject version; a drift-guard test keeps them locked
    for future bumps. Per the polyrepo loose-0.x rule this fix is a version
    bump itself (minor) — tag `vX.Y.Z` in the same commit as the pyproject bump.
  - **Tests**: `tests/test_version_consistency.py` —
    `test_plugin_version_matches_package_metadata`,
    `test_root_plugin_yaml_matches_package_metadata`,
    `test_packaged_plugin_yaml_matches_package_metadata` (currently RED:
    pyproject=0.18.1, root plugin.yaml=0.18.0, PLUGIN_VERSION="0.18.0")
  - **Done-check**: `uv run pytest tests/test_version_consistency.py && uv run pytest`
  - **Context**: `pyproject.toml`, `plugin.yaml`, `src/zkm_ner/plugin.yaml`,
    `src/zkm_ner/convert.py`. ARCHITECTURE.md §11. After editing deps/version,
    re-run `uv sync` so the editable install's metadata refreshes before testing.
- [x] Accept lowercase/mixed-case IBANs in the IBAN extractor [ROUTINE] <!-- id:b081 -->
  - **Acceptance**: `extract_ibans` matches IBANs written in lower or mixed
    case (`de89 3704 0044 0532 0130 00`); `value` keeps the raw casing,
    `canonical` is uppercase compact, mod-97 checksum is computed on the
    uppercased compact form so `valid` is correct; uppercase behaviour and the
    no-match guards (adjacent alnum, length bounds) are unchanged. Bump
    `iban-v1` → `iban-v2` in `model_version()`.
  - **Tests**: `tests/test_iban_case.py` — `test_lowercase_iban_extracted`,
    `test_lowercase_iban_checksum_valid`, `test_mixed_case_iban_canonical_uppercase`,
    `test_model_version_bumped_for_iban_case` (currently RED)
  - **Done-check**: `uv run pytest tests/test_iban_case.py tests/test_extract_ibans.py`
  - **Context**: `src/zkm_ner/patterns.py` (`_IBAN_RE`, `_mod97`,
    `extract_ibans`), `src/zkm_ner/version.py`. `zkm.canonical.iban` already
    uppercases. ARCHITECTURE.md §2, §5.
- [x] Match invoice IDs glued to the keyword separator [ROUTINE] <!-- id:2512 -->
  - **Acceptance**: `extract_invoice_ids` matches when the separator carries no
    trailing space (`Rechnungsnummer:12345`, `Invoice #12345`) in addition to
    the current spaced forms; a keyword with NO separator at all
    (`Rechnungsnummer12345`) still does not match. Bump `invoice-v1` →
    `invoice-v2` in `model_version()`.
  - **Tests**: `tests/test_invoice_separator.py` —
    `test_invoice_hash_glued`, `test_rechnungsnummer_colon_glued`,
    `test_no_separator_still_rejected`, `test_model_version_bumped_for_invoice_separator`
    (currently RED)
  - **Done-check**: `uv run pytest tests/test_invoice_separator.py tests/test_patterns.py`
  - **Context**: `src/zkm_ner/patterns.py::_INVOICE_KEYWORD_RE` — the
    `(?:\s*[:\-=])?\s+` tail requires whitespace; rework to require at least one
    separator char (whitespace OR punctuation), not necessarily trailing space.
- [x] Keep scrub and the extraction cache coherent [HARD — meeting] — DECIDED 2026-06-23 (zkm/docs/meeting-notes/2026-06-23-1807-zkm-amendments-removal-coherence.md, D1): tombstone + emit_set. Design closed; decomposed into the [ROUTINE] children below (id:0566 + id:fa5a here; id:29ac is core zkm, routed to the shared inbox). — gate cleared 2026-06-24 (relay review): the 3 decomposed child seams ARE promoted — id:0566 + id:fa5a are open [ROUTINE] items in this ROADMAP with red specs (tests/test_tombstone_store.py, tests/test_convert_tombstone_filter.py confirmed RED), id:29ac routed to the core zkm inbox. The id:3801 dirty-guard residue re-applied a stale gate whose unblock condition was already satisfied. <!-- id:7b4e -->
  - **Decision (D1)**: cache stays **immutable / single-writer** (scrub must NOT
    rewrite cache entries — breaks idempotence-by-construction, data-loss risk).
    Instead `scrub(dry_run=False)` writes a per-store tombstone keyed
    `(scope, type, value)` per removed entity; `convert` filters the cached set
    through the tombstones and asserts the filtered set via core `emit_set`
    (mode="set"), whose `_retractable_values` clears the resurrected values from
    frontmatter. Absorbs both heuristic AND human FP removals. Rejected:
    scrub-rewrites-cache (b), port-upstream-into-pipeline (can't absorb human FP;
    verifier-cost blowup), hybrid (two coherence paths). No tombstone-GC until
    list growth is observed (observe-first).
- [x] Per-store tombstone store: `scrub(dry_run=False)` records a `(scope,type,value)` tombstone per removed entity [ROUTINE] <!-- id:0566 -->
  - **Acceptance**: a new `src/zkm_ner/tombstone.py` exposes a `TombstoneStore`
    persisted under `<store>/.zkm-state/` (per-store, single-writer), keyed on
    the `(scope, type, value)` triple; `add()` is idempotent (set semantics),
    `is_tombstoned(scope, type, value)` and `all()` read it back across fresh
    instances. `scrub(dry_run=False)` writes one tombstone per removed entity
    (heuristic removals now; verifier-drop removals too); a `dry_run=True` scrub
    writes NONE. Scope is taken from the removed entity (`body` default,
    `signature`/`salutation` preserved). Scrub-only / state-file change — no
    extraction-output change → **no `model_version` bump**. Does NOT touch
    convert's emit path (that is id:fa5a).
  - **Tests**: `tests/test_tombstone_store.py` — `test_tombstone_store_roundtrip`,
    `test_tombstone_key_is_scope_type_value_specific`, `test_tombstone_add_is_idempotent`,
    `test_tombstone_lives_under_zkm_state`, `test_scrub_writes_tombstone_per_removed_entity`,
    `test_scrub_dry_run_writes_no_tombstone`, `test_scrub_tombstone_records_entity_scope`
    (currently RED — no tombstone module yet).
  - **Done-check**: `uv run pytest tests/test_tombstone_store.py tests/test_scrub.py`
  - **Context**: `src/zkm_ner/convert.py::scrub` (the `cleaned`/`removed` loop and
    the `if not dry_run:` write block ~L503). State-dir convention mirrors
    `zkm.extraction_cache` (`<store>/.zkm-state/<thing>/`). ARCHITECTURE.md §5/§6.
    Independent of id:fa5a (can land first); id:fa5a consumes this store.
- [x] convert: filter the cached entity set through tombstones, switch `emit`→`emit_set` [ROUTINE] <!-- id:fa5a -->
  - **DEPENDS ON id:29ac** (core: add `"entities"` to `zkm.amendments._SET_FIELDS`)
    AND id:0566 (the tombstone store). Until 29ac lands, `emit_set` on entities is a
    no-op for retraction — the resurrection-prevention test cannot pass. Do NOT close
    this item until 29ac is merged in core and `uv sync` picks it up.
  - **Acceptance**: `convert._process_file` reads the cached entity set, drops any
    entity whose `(scope, type, value)` is tombstoned (id:0566), and asserts the
    filtered set via `emit_set` (mode="set") instead of legacy `emit`. The cache
    is NOT rewritten (single-writer invariant). After `scrub(dry_run=False)` removes
    an entity, a subsequent full-sweep `convert(created=None)` on the unchanged store
    (cache hit) does NOT resurrect it through union-merge. Switching emit→emit_set is
    a behaviour/semantics change to the amendment record (mode) but not to extraction
    OUTPUT values → confirm whether `model_version` needs a bump (the entity values are
    unchanged; the cache key is unchanged — **no bump expected**, but state it explicitly
    in the commit).
  - **Tests**: `tests/test_convert_tombstone_filter.py` — `test_convert_uses_emit_set_for_entities`,
    `test_convert_filters_tombstoned_entity_from_emitted_set`,
    `test_scrub_then_full_sweep_does_not_resurrect` (currently RED).
  - **Done-check**: `uv run pytest tests/test_convert_tombstone_filter.py tests/test_convert.py`
  - **Context**: `src/zkm_ner/convert.py` (`emit` import L17 → add `emit_set`; the
    `emit(...fields={"entities": entities}...)` call in `_process_file`). Core
    `zkm.amendments.emit_set` is shipped; `_SET_FIELDS` gains `entities` via id:29ac.
    ARCHITECTURE.md §5/§6.

- [x] [ROUTINE] **Track `uv.lock` instead of gitignoring it -- every relay integrate for this repo currently hands back AFTER the merge.** Red spec: `tests/test_lockfile_tracked_bc31.py` (2 failing assertions). <!-- id:bc31 -->
  - **Why**: `relay/scripts/version-bump.sh` stages the lockfile with a plain `git add -- uv.lock`; on an ignored path that exits non-zero, so the bump aborts and `integrate.sh` hands back `version-bump` (code 24) once the `--no-ff` merge has already landed. Consequence measured 2026-10-23 in `~/.claude/logs/relay-integrate.log`: the 15:39 handoff, 16:30 review and 17:15 review integrations ALL ended `HANDBACK[version-bump] code=24 ... The following paths are ignored by one of your .gitignore files: uv.lock`, so no checkpoint was minted, `last_strong_ckpt` stayed at `relay-ckpt-20260712-2123`, no CHANGELOG entry was written, and the pool re-dispatched `review` on the same audited window three times. zkm-ner is the ONLY one of 18 zkm plugins that ignores its lockfile (measured with `git check-ignore`); the line dates from the 2026-05-10 scaffold commit `e633c72` and has never been revisited.
  - **Acceptance**: `uv.lock` is absent from `.gitignore` and present in the index; the generated lockfile is committed in the same commit as the `.gitignore` edit.
  - **Done-check**: `PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_lockfile_tracked_bc31.py` passes (2 tests), and the full suite stays green.
  - **Context**: `.gitignore` line 4, `uv.lock` (run `uv lock` to generate; ~380 kB), `tests/test_lockfile_tracked_bc31.py`. The paired fleet-side hardening (version-bump.sh should skip or force-add an ignored lockfile rather than dying mid-integrate) is routed to dotclaude-skills as routed:47b1 and is NOT part of this item.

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

- [x] [ROUTINE] **Re-mint this repo's colliding token `76fd` to `782f66`** <!-- id:540b93 -->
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
