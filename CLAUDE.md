# zkm-ner — NER amender plugin for zkm

Extracts entity mentions (persons, orgs, locations, contact details, value types)
from knowledge-store markdown bodies and merges them into `entities:` frontmatter
via `zkm.amendments`. **Amender pattern**: `convert()` always returns `[]` and
never writes a document body.

See `ARCHITECTURE.md` for design decisions with rationale and rejected alternatives.
See `ROADMAP.md` for the executor-facing task queue. `TODO.md` in THIS repo is the
plugin's own work ledger (per-plugin topology Option B, decided 2026-06-30 --
`~/src/zkm/docs/meeting-notes/2026-06-30-1004-per-plugin-todo-topology-revisited.md`);
it is NOT a stub. Only cross-cutting work (the γ schema, NER-doctrine review boxes
spanning zkm-social + zkm-ner) stays in the central `~/src/zkm/TODO.md`.

## Commands

```bash
uv sync --extra dev          # env; installs spaCy de/en small models as pinned wheels
uv run pytest                # full suite — hermetic: no network, no live LLM, tmp stores
uv run pytest -k <expr>      # one test / one roadmap item's done-check
uv run ruff check <files>    # lint (line-length 100, py311); keep files YOU touch clean
```

This repo must live at `plugins/zkm-ner/` inside a zkm core checkout — the
editable dep is `zkm = { path = "../..", editable = true }` in `[tool.uv.sources]`.
A standalone clone will not `uv sync`.

**In a relay worktree `uv sync` CANNOT work** (measured 2026-12-05): a worktree
lives at `~/.cache/relay/worktrees/zkm-ner/<branch>/`, so `../..` is the worktree
pool directory and not a zkm checkout, and the spaCy model wheels need network.
Run a worktree's tests with the main checkout's interpreter instead:
`~/src/zkm/plugins/zkm-ner/.venv/bin/python -m pytest <paths>` from the worktree
root (`tests/conftest.py` prepends the worktree root to `sys.path`, so worktree
sources and worktree data files are what get read). Note the one thing this does
NOT refresh: `importlib.metadata.version("zkm-ner")` comes from the main
checkout's editable install, so a test that compares a file against *package
metadata* is reading the main checkout's last `uv sync`, not this worktree's
`pyproject.toml`.

## Layout

```
convert.py              # filesystem-discovery shim: re-exports zkm_ner.convert.{convert,scrub}
plugin.yaml             # filesystem-discovery manifest (root copy)
src/zkm_ner/
├── convert.py          # convert() amender entry + scrub() retroactive cleanup
├── extract.py          # pipeline orchestrator: patterns → NER → POS gate → post-filters
├── patterns.py         # deterministic regex overlay (email, phone, URL, IBAN, amount, …)
├── spacy_backend.py    # de/en small models, langdetect routing, datetime spans
├── gliner_backend.py   # opt-in GLiNER backend (extra: zkm-ner[gliner])
├── textfilter.py       # pre-strip + post-extraction FP filters (stoplists, artefact regexes)
├── suspicious.py       # per-type "suspicious" predicates (verifier dispatch + pilot tooling)
├── verifier.py         # two-tier LLM verifier (dormant — N9d closed via Gate C)
├── datetime_canon.py   # dateparser wrapper → ISO 8601, doc-date anchored
├── version.py          # model_version() — extraction-cache key component
├── _types.py           # Entity dataclass (γ typed slots)
├── plugin.yaml         # wheel-packaged manifest copy
└── gazetteers/orgs.yaml
scripts/                # pilot / migration tooling (not part of the wheel contract)
tests/                  # pytest; conftest provides make_store / make_md helpers
```

## Gotchas (hard-won; do not rediscover)

- **Two `plugin.yaml` copies** (repo root for filesystem discovery, `src/zkm_ner/`
  for the wheel) must stay in sync with `pyproject.toml` `version`. They have
  drifted before. `PLUGIN_VERSION` in `src/zkm_ner/convert.py` is NO LONGER a
  hand-maintained constant (id:df05, closed): it reads
  `importlib.metadata.version("zkm-ner")` and falls back to the packaged
  `plugin.yaml`, so a bump touches pyproject + both yaml copies only.
- **`model_version()` is a cache key.** Any change that alters extraction output
  distribution (new filter, regex fix, stoplist entry) MUST bump the matching
  `…-vN` component in `src/zkm_ner/version.py`, or stale cached results survive.
  Tests pin the current string (e.g. `textfilter-v8`) — update them in the same commit.
- **Extraction-cache key hashes `body + "\x00" + signature_block + "\x00" +
  salutation_block`** — frontmatter-only amendments (tags, etc.) must NOT bust
  the cache; adding/changing a signature or salutation block must.
- **Set-union amendment merge cannot remove entities.** `zkm scrub ner` is the
  only removal path. The old resurrection gap (a later full-sweep convert
  re-emitting scrub-removed entities from the cache) is CLOSED, by TOMBSTONES and
  NOT by cache rewriting: the cache stays immutable / single-writer by decision
  (id:7b4e D1, `~/src/zkm/docs/meeting-notes/2026-06-23-1807-zkm-amendments-removal-coherence.md`).
  `scrub(dry_run=False)` records a `(scope, type, value)` tombstone under
  `<store>/.zkm-state/` (`src/zkm_ner/tombstone.py`) and `convert` filters the
  cached set through it. Never "fix" a resurrection by making scrub write the
  cache -- that is the rejected alternative.
- **Root-shim import in tests**: `tests/conftest.py` prepends the repo root to
  `sys.path`; older tests do `from convert import convert` (the shim), newer ones
  import `zkm_ner.*`. Both resolve to the same module objects only for
  `zkm_ner.*`; patch targets are `zkm_ner.extract.extract` and
  `zkm_ner.version.model_version` regardless.
- **Tests are hermetic**: tmp git stores via `conftest.make_store`, no network,
  no `~/knowledge`, verifier tests mock `httpx.post`. spaCy model loads are real
  (wheel-pinned) — keep new tests fast by reusing module-level model caches.
- **Heavy imports are deferred** inside functions (`spacy`, `httpx`, `frontmatter`,
  `dateparser`) — keep it that way; plugin import must stay cheap for `zkm --help`.
- **Locale**: corpora are DE/EN, store context is de_CH (CHF amounts, `20.-`
  notation, day-first dates). Phone default region is CH.

## Settled decisions — do NOT re-open

- Amenders run **default-on** after every producer convert; `--no-amenders` opts out.
- `entity.value` strings are **mentions, never UIDs** — no auto-merge, no `same_as:`.
- `user_names` config was **dropped in v0.15.0** (dedup-cardinality reframe).
- spaCy small models stay the default backend; GLiNER is opt-in only
  (384-token truncation makes it wrong for mixed-length mail corpora).

## Versioning

Follows the zkm polyrepo rule: every `pyproject.toml` version change is tagged
`vX.Y.Z` in the same commit (loose-0.x: patch = bugfix only, minor = anything else).
Bump `plugin.yaml` (both copies) together with pyproject -- do NOT hand-edit them,
run `python3 scripts/sync-plugin-version.py` (id:01427c): it rewrites both copies
from `pyproject.toml` `[project] version`, is idempotent, and prints the paths it
changed. It is written to the relay `release_hook` contract, but that hook is not
yet wired in `~/.config/relay/relay.toml` (owner item id:ec156a), so a relay
release bump still leaves the two copies one version behind until someone runs the
script. `PLUGIN_VERSION` needs no edit: since id:df05 it derives from package
metadata with the packaged `plugin.yaml` as fallback (see the Gotchas entry).

## Relay contract <!-- relay-executor contract v29 -->

This repo is managed by a reviewer/executor relay. Read
`~/.claude/skills/relay/references/executor-contract.md` (in the dotclaude-skills
checkout: `relay/references/executor-contract.md`) before working on any item, then follow
its rules exactly. Do not invoke the relay skill: it injects the orchestrator, not the contract.
