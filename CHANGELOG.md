# Changelog

All notable changes to **rag-params-finder** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

**For contributors**: Update this file **during development**, not at release time. Add entries under `## [Unreleased]` as you work. When creating a release, `./scripts/release/release.sh` will prompt you to move items to the new version section.

---

## [Unreleased]

### Added

- **Slice 68 — Redis per-run capacity guard** — Redis estimates include a provisional per-key overhead calibrated from the observed Pell sweep, and the adapter checks actual chunk count and current free `maxmemory` immediately before storage. The estimate is explicitly workload-specific; `maxmemory=0` retains the existing unlimited-memory behavior. See [Redis setup](docs/user-guide/redis-setup.md) and [ADR-007](docs/adr/ADR-007-redis.md).
- **Slice 69 — TuringDB + Modal feasibility plan** — adds a discovery spec for current architecture, raw-data processing, RAGAS candidate generation, manual golden-set review, metrics/heatmap needs, and a small TuringDB/Modal feasibility gate before implementation.
- **Slice 70 — `--supabase-local` alias** — accepts this flag as an alias for `--postgres-local`; it starts the existing local pgvector/Postgres stack and retains the `postgres-local` runtime identity. It does not launch a local Supabase stack. MongoDB-only storage-limit configuration no longer blocks startup when MongoDB is not the active vector store; MongoDB validation remains active when it is.

- **Slice 67G — tips on every dashboard number, Glossary, Explorer planned total** — completes Slice 67 "Correct and Explainable Dashboard Numbers".
  - `GlossaryButton` mounted on every screen via `AppPageChrome`; 10 fixed terms (Run, Planned runs, Configuration, Trial, Query result, Golden query/record, Similarity score, Lone run = 100, Observed vs planned, Est.) live in pure `glossary.ts`.
  - Detail screen: `detailExplain.ts` (10 pure explain functions) on every stat card; `StatTile` renders one `InfoTip`; `estimateLabels.ts` expanded with scope-annotated estimates.
  - Explorer: `explorerPlan.ts` maps `sweep_plan` → planned-total + formula; `ExplorePanels` header prints `(N of M planned runs have results)`; `FormulaLine` replaces the `observedTotal` prop; Explorer and Detail totals verified by a 5-fixture agreement test.
  - List screen: `explainLabels.ts` — experiment count, pagination, Bayesian trials, delete-when-running tips.
  - Compare screen: wires `duplicates_collapsed` + `rankScope="group"` to the leaderboard.
  - Walkthru: `scoreLabels.ts` expanded; `CrossStoreLeaderboard` and `ImprovementPanel` carry score, rank, overlap and baseline tips.
  - Determinism guard (`deterministicNumbers.guard.test.ts`) extended to cover all new pure modules and screens.
  - "combination" vocabulary retired in favour of "configuration" throughout.
- **Slice 67F — compare reports collapsed duplicates** — `GET /api/v1/compare` now returns `duplicates_collapsed`, the number of earlier runs of the same config on the same store that were dropped in favour of the latest, so the dashboard can explain why a count is smaller than the raw count. Computed by a pure function; no UI change yet.
- **Slice 67D (first bundle) — dashboard numbers that add up** — the Detail screen, list and Compare/stats panels now agree and say how a number was reached.
  - Bayesian experiments use one denominator everywhere on the Detail screen (Total tile, progress ring, subtitle, totals line, planned trials, overview sentence); the totals line reads `Total 20 = 13 attempted + 4 discarded + 3 not started`.
  - The list screen no longer subtracts the Bayesian "not started" count twice; the progress ring and ETA count failed and interrupted runs as finished.
  - Compare shows "Only run in this group" instead of a misleading 100.0 (also under a store filter), states that the score is the best single chunk, and the stats panels mark estimates ("est.") with their formula and scope.
  - The determinism guard now covers the progress, count and label helpers.
  (**IMPLEMENTED** on branch `slice/67d-explainable-cards`; tips on every card, the glossary and the Explorer planned total are still to come.)
- **Slice 67E (frontend) — Query Results breakdown on the dashboard** — the stored footprint of an experiment now reads `162 runs × 40 golden queries = 6,480 results`, and the Query Results tile of the vector-database panel carries the same line behind its info button.
  - A golden record is one record of the golden dataset. When the stored total is not exactly runs × golden queries the line reads `6,463 results (observed) · 162 runs × 40 golden queries`, never a false "="; a golden count inferred from stored results is marked "(inferred)"; runs below the golden count are noted ("so far" while the experiment is still running).
  - Hidden when the golden facts are absent (old payloads, Redis and Elasticsearch group totals, an unknown value); the tile keeps its plain total, now formatted with the same fixed `en-US` formatter as the hint.
  - New pure `resultsBreakdown.ts` and `storageUsage.ts`; `pluralize` now handles "golden query" -> "golden queries"; a Python contract test ties the TypeScript field names to the backend payload; the determinism guard covers the new modules and `VectorDbStatsPanel`.
  (**IMPLEMENTED** on branch `slice/67e-results-breakdown-frontend`.)
- **Slice 67E (backend) — Query Results breakdown facts** — the db-stats endpoints now report, per experiment, how many runs wrote results, the golden-dataset record count, and how many runs fell short of it (`result_runs`, `golden_queries`, `golden_queries_source`, `partial_runs`), plus group totals (`total_result_runs`, `golden_queries_min`, `golden_queries_max`).
  - The golden count is the number of records in the golden dataset, saved on the experiment when the first run loads it; older experiments are inferred from stored results.
  - Redis and Elasticsearch group totals report nothing new; a failing optional query reports unknown, never zero.
  (**IMPLEMENTED** on branch `slice/67e-results-breakdown-backend`; the dashboard tile that shows the breakdown is the frontend half.)
- **Slice 67B — one backend source for sweep counts** — `GET /experiments/{id}` now carries `sweep_plan` (dimension counts, full grid count, Bayesian search space, planned runs, warnings), computed on read from the stored config so old experiments need no backfill.
  - New pure `sweep_plan()` beside `expand_sweep` in `server/models/config.py`; `full_grid_count` equals `len(expand_sweep(config))` without building the grid.
  - A failure while computing the plan never fails the read; it is logged once per experiment.
  - `grid_equivalent_count` keeps its meaning (the Bayesian sampler's control variable).
  (**IMPLEMENTED** on branch `slice/67b-sweep-plan`; the dashboard does not use it yet, that is 67D.)
- **Slice 67C — reusable info tip for explaining numbers** — new dependency-free `InfoTip` (a native button with `aria-describedby`, tap, Escape and outside-press to close, 44 px target, kept inside the viewport) and an `explain` prop on `StatTile`, `StatCard` and `CollapsibleCard`.
  - `StatTile` hints that were always-visible text are now behind the info button (tap to reveal).
  - Nothing renders `explain` yet; the screens adopt it in 67D.
  (**IMPLEMENTED** on branch `slice/67c-infotip`; checked in a real browser at 390 px and 1280 px including a keyboard-only pass.)
- **Slice 67A — dashboard sweep header shows the full formula** — the Detail "Sweep Dimensions" header now reads `1 model × 5 chunking methods × 3 sizes × 2 overlaps × 1 padding × 4 retrievers = 120 configurations`, matching the Total tile. It used to say "N combinations", leave out the retrievers and print 0 for empty paddings.
  - New pure `frontend/src/utils/sweepFormula.ts` and shared `FormulaLine`, also used by the Explorer's Cartesian line (an observed count that differs from the product is labelled `(observed)`).
  - Bayesian experiments carry a fixed note that only chunk size × overlap vary and the grid is not run in full.
  - Static guard `deterministicNumbers.guard.test.ts`: the formula modules read no clock, randomness or network, and the two screens do not multiply counts in JSX.
  (**IMPLEMENTED** on branch `slice/67a-explainable-headline`; verified in a real browser at 1280 px and 390 px on a real 1×5×3×2×1×4 sweep.)
- **Slice 65 — one run-state DB (65-0, 65A, 65B, 65D on branch; cutover, 66 and 65C pending)** — the run state stays in the Docker named volume (DECISIONS #301):
  - `scripts/migrate/merge_run_state_dbs.py` merges the host DB into one file (dry-run by default, refuses without a verified backup manifest, idempotent, never deletes a source).
  - The default `data/run_state.db` path is anchored to the repo root and pinned in compose; opt-in `RUN_STATE_DB_MUST_EXIST=1` stops the server creating a second DB.
  - `/healthz` → `stores.run_state.diagnostics` shows the DB path, journal mode, `quick_check` and counts; shutdown checkpoints the WAL (`stop_grace_period: 30s`).
  - Static test `tests/scripts/test_run_state_single_source.py` fails if a second run-state volume or path appears.
  (**IMPLEMENTED** on branch; the live merge has not been run, so not yet verified end to end.)

- **Slice 56 — meetup demo kit (parts A, C1, B, C3, C2; on branch, not PASSED)** — offline demo for the Redis London meetup built from bundled data:
  - Demo-data exporter `scripts/walkthru/export_walkthru_results.py` reads run state read-only, ranks the union once with `analyze_results`, and writes one deterministic JSON with a manifest of its inputs. Same-config runs on different datasets stay apart (dataset is part of the identity handed to `analyze_results`). The bundled `docs/about/walkthru-results.json` is a provisional export of 6 smoke-experiment runs; the Pell sweep is not in it.
  - In-app About box (`Dialog` primitive, in-repo Markdown renderer, `CollapsibleCard` `open` override). `docs/about` is mirrored into `frontend/src/walkthru/about` by a `prebuild` script.
  - Run replay (`RunReplay`, pure `replayAdapter`) steps through the fixed pipeline stages with the recorded totals only.
  - Cross-store leaderboard (`CrossStoreLeaderboard`, `leaderboard.ts`) orders by the exporter `rank`, labels timings "indicative", and shows a fallback note when few configs overlap.
  - Guided Walkthru (`frontend/src/walkthru/`, step files in `docs/about/walkthru/`) tours the leaderboard choice, the replay, what the best settings changed and the best-settings card from the bundled data. Manual Next is the default and Autoplay is off; Space, arrows and Esc work, and Esc restores the screen and panels. The improvement panel shows the query average next to the top score and says when they disagree. The tour pattern is ported from [japanese-work-life-balancer](https://github.com/neomatrix369/japanese-work-life-balancer) with the owner's permission (idea credited to Risako); its voice and theme code is not included.
  - Bundled data `docs/about/walkthru-results.json` is a real export of the Redis Pell sweep's 98 finished runs plus the same configs on other stores (400 runs, 98 cross-store groups). The exporter now accepts `partial` experiments (listed in the manifest), takes `--data-path-contains`, records file names instead of local paths, and writes compact JSON to stay under the repo's 1200 KB large-file hook.
  (**IMPLEMENTED** on branch; each part got an independent code review; browser smoke and gate evidence pending.)

- **Slice 54 — embedding cache backend port + Redis adapter** — `CacheBackend` Protocol extracted from `EmbeddingCache`; `get_cache_backend()` factory dispatches to SQLite (default) or Redis via `EMBEDDING_CACHE_BACKEND`. Redis adapter stores float32 BLOBs with a configurable TTL (`EMBEDDING_CACHE_REDIS_TTL_S`, default 7 days) so cache keys are evictable under `volatile-lru` when one Redis instance serves both vectors and cache (DECISIONS #273 option a). Server lifespan probes the cache backend on boot and exits non-zero on unreachable Redis. Existing callers use the compat alias `get_embedding_cache()` unchanged. Tests parametrised over `{sqlite, redis}`; 100% line+branch on both cache modules; settings `ensure_cache_backend_ready()` validation (**IMPLEMENTED**; unit tests **VERIFIED**; live Redis integration skipped without `REDIS_URL`).

- **Slice 51 — local Elasticsearch operability** — `./start-services.sh --elasticsearch-local` starts Elasticsearch 9.5.0 (security off, basic licence, 1 GB heap, loopback) with MongoDB run state unless `STORAGE_BACKEND=postgres`. Catalog, CLI index list, and empty-state hints read one registry. `/healthz` adds `container` and `image` on `*-local` probes (**IMPLEMENTED**; live 9.5.0 cluster, the 120-run dense top-3, the 15-stage transcript, the live teardown, and the nightly matrix **VERIFIED**; `gate_status` **PASSED** on mergeable PR #205; merge stays manual). Store runtime and the vector-database panel now live once on the experiments list; see Changed.

- **Slice 50 — Elasticsearch adapter core** — vector-only `ElasticsearchVectorStore` on one `rpf-chunks` index (explicit unquantized HNSW, `embedding_384` / `embedding_1024`), dense kNN + BM25 + shared client-side RRF. Optional extra `[elasticsearch]` (`elasticsearch>=9,<10`); `ELASTICSEARCH_API_KEY` and `ELASTICSEARCH_INDEX_PREFIX`. Docker, CI, and the setup guide stay in Slice 51 (**IMPLEMENTED**; unit tests **VERIFIED**; live cluster optional).

- **Slice 22 — SIE Scooter** — SIE reranker `bge-reranker` via `SIEClient.score()`; `POST /api/v1/sweep` persists Tier-1 history through the active `StorageBackend` (`experiment_type=tier1_sweep`); `GET /api/v1/best-config?task=` returns the highest-scoring persisted config or **404**; SPLADE sparse-only Tier-1 path reuses existing `splade-v3` / `vector_index_30522` foundation. See [sie-setup.md](docs/user-guide/sie-setup.md) (**IMPLEMENTED**; unit tests **VERIFIED**; live SIE smoke optional).

### Security

- **Dependency CVEs (2026-09-24)** — lockfile-only upgrades: `anyio` 4.13.0 → 4.14.2 (CVE-2026-63374 TLS host-name spoofing, CVE-2026-64847 process-pool hang) and `restrictedpython` 8.3 → 8.5 via `aim` (CVE-2026-76825 sandbox escape). No waivers added (**IMPLEMENTED**; local `pip-audit` **VERIFIED** exit 0; 470 unit tests pass).
- **Nightly #71 SCA (2026-09-10)** — `nltk` ≥3.10.3, `pypdf` ≥6.16.1 (→6.18.0), `pip` ≥26.2; waive deferred transformers `CVE-2026-9856` / `PYSEC-2026-3929` and nltk `CVE-2026-81726` scanner false-positive on fix version 3.10.3 across `.trivyignore` / `.meterian` / `pip-audit.sh` (**IMPLEMENTED**; local `pip-audit` **VERIFIED** exit 0). Targets Nightly Dependency audit + Trivy container scan (+ Meterian parity).

- **PR #174 frontend audit** — `fast-uri` override `>=3.1.5` still allowed vulnerable 3.1.5 (HIGH GHSA-5jgf-p345-68v8 et al.); pin `3.1.7`. Also pin `qs` 6.16.0 and `postcss-selector-parser` 6.1.4 (**IMPLEMENTED**). Vitest 4.1.11 deferred — npm arborist `edgesOut` crash on this lockfile.

- **pypdf 6.14.2 → 6.15.0** — fixes CVE-2026-71852 and CVE-2026-71870 found by `pip-audit` pre-push gate (**IMPLEMENTED**; `uv add "pypdf>=6.15.0"`).

- **Dependency bumps (Nightly CI fix)** — `aiohttp` 3.14.1 → 3.14.3 (CVE-2026-69244 HIGH + CVE-2026-59881/CVE-2026-69243 MEDIUM; out-of-bounds heap read + WebSocket request smuggling); `cryptography` 49.0.0 → 50.0.0 (CVE-2026-69247 HIGH). `frontend/package.json` override: `brace-expansion` 5.0.8 → 5.0.9 (GHSA-rgw5-rvv9-x895 HIGH; previous pin was still in the vulnerable 4.0.0–5.0.8 range); `qs` override pinned at 6.15.3 (GHSA-q8mj-m7cp-5q26 MODERATE). Resolves all three Nightly failures: Meterian SCA, Trivy container scan, and frontend dependency audit (**IMPLEMENTED**).

### Fixed

- **CI/nightly `xenon`/`radon` crash (`No module named 'six.moves'`)** — the unlocked CI install (`pip install .[dev]`) backtracked `aim → boto3 → bcdoc` to `six==1.7.3`, whose import hook is broken on Python 3.12. Added a `six>=1.16` floor to the `dev` extra (reproduced and verified in a clean venv: `six 1.17.0`, `xenon` exit 0). This also unblocks the nightly Python-tests and complexity-report jobs.
- **Nightly dependency audit / OSV** — upgraded `langgraph`, `mako`, `nltk`, `urllib3` (2.8.0) in `uv.lock`; bumped frontend `fast-uri`/`qs` overrides; `osv-scanner.toml` now mirrors the existing `pip-audit.sh` waivers for `sentence-transformers` (CVE-2026-68770) and `transformers` (CVE-2026-80047), and waives dev-only `minimatch` (GHSA-g3hv-75wg-m249; fix is an unsupported 11.x major). `osv-scanner` and `pip-audit.sh` both exit 0.

- **Docker dep-stage ENOSPC on torch** — `elasticsearch-deps` and `redis-deps` now chain FROM `core-deps` instead of `base-builder`. torch (~500 MB, aarch64) is extracted exactly once into `core-deps`' read-only layer; the ES and Redis overlay writable layers hold only their small incremental packages, eliminating the ENOSPC failure on constrained build hosts.
- **Docker build disk exhaustion** — `apt-get install` removed entirely from `base-builder`; all dependencies use pre-built wheels so no C compiler is needed. `curl` also removed from `runtime-base` (HEALTHCHECK uses Python stdlib `urllib.request`). Eliminates the full 73 MB apt download that exceeded the overlay filesystem free-space limit on constrained build hosts.

- **CI `ruff format --check` failed on Markdown code blocks** — CI installs `.[dev]` without the lockfile, so it picked up ruff 0.16.8 (formats Python in `.md`) while `uv.lock` had 0.15.12 and pre-commit v0.11.4. Aligned all three on 0.16.8 (`pyproject` now `ruff>=0.16.8,<0.17` so CI cannot drift a minor ahead), reformatted the one affected snippet in `BRIEF-doubleword-embedder.md`, and renamed the pre-commit hook to `ruff-check` (**IMPLEMENTED**; `ruff format --check` 274 files, `ruff check` clean).

- **`scripts/lib/storage_mode.sh` aborts on macOS Bash 3.2 under `set -u`** — bare-start mode resolution (no `--<db>-<location>` flag) expanded an empty `selected` array, which `/bin/bash` 3.2 treats as unbound; 3 `test_storage_mode_resolve.py` tests failed locally on macOS while CI (Bash 5) passed. Now uses the portable `${arr[@]+"${arr[@]}"}` guard; a static regression test checks every `scripts/lib/*.sh` so CI catches reintroduction (**IMPLEMENTED**; **VERIFIED** 28/28 under Bash 3.2.57 and 5.3.3, full unit tier 470 passed). `start-services.sh` itself was unaffected (no `set -u`).

- **Vitest screen-suite flakes under coverage** — raise `testTimeout`/`hookTimeout` to 20s; restore real timers in `frontend/src/test/setup.ts` after every test; tolerate list-poll races on post-delete `getExperiments` call counts (DECISIONS #185) (**IMPLEMENTED**; full `npm run test:ci` **VERIFIED** 264/264).

- **`embed_documents_voyage` empty-input crash** — `IndexError` on `all_embeddings[0]` when all batches returned empty; now guards with `dim = len(all_embeddings[0]) if all_embeddings else 0` (**IMPLEMENTED**; 1 regression test **VERIFIED**).

- **tier1_sweep records excluded from `GET /experiments`** — internal sweep-history bookkeeping documents (`experiment_type=tier1_sweep`) were leaking into the standard experiments list, causing CLI display to show empty sweep fields (`models`/`chunking_methods`/`chunk_sizes`/`overlaps` absent from the Tier-1 format) and frontend `SweepSummary` type mismatch. Filter added in `list_all_experiment_docs()` — the single API call-site — so `_matching_sweep_history()` still reaches all records for `GET /api/v1/best-config` (**IMPLEMENTED**; 3 unit tests **VERIFIED**).

### Changed

- **Slice 56 files and folders renamed from "demo" to "walkthru"** (exporter `scripts/walkthru/export_walkthru_results.py`, data `docs/about/walkthru-results.json`, frontend `components/walkthru/` and `src/walkthru/`); behaviour and audience-facing wording unchanged (DECISIONS #298).
- **`BestParamsCard`** gained optional `heading` and `scoreLabel` props so the demo can say "similarity score" and scope "best" to a store; defaults are unchanged (Slice 56 part B).
- **Atlas Local health** — the local container hostname is the replica set name for the life of the data volume (`MONGODB_LOCAL_HOSTNAME`, default `mongodb-local`). The healthcheck waits for a writable primary. A volume initialized under another hostname is recovered by recreating the container with that name, not by resetting the volume (**IMPLEMENTED**).
- **Dashboard storage cards** — Store runtime (`GET /healthz`) and the vector-database panel (`GET /experiments/vector-db-stats`: host, indexes, totals, quota) appear once under Operational storage context on the experiments list. Experiment detail shows a stored footprint for that sweep only (`GET /experiments/{id}/db-stats`: chunks, models, chunking, per-run counts). Expanded list rows no longer repeat the vector-database card (**IMPLEMENTED**; observed on the Vite dashboard against the live API).
- **`VectorStore` port + registry seam (Slice 49A)** — chunk write/delete/stats/search/index-planning/health split out of `StorageBackend` into a new `VectorStore` Protocol, resolved by a provider→adapter registry (`server/db/ports/registry.py`) behind `get_vector_store()`; `get_retriever_backend()` now delegates to it (same name/signature). 49A locked `VECTOR_STORE_BACKEND` equal to `STORAGE_BACKEND`; 49B replaced that lock with pairing rule (ii) (next bullet). Single-store Mongo/Postgres behaviour stayed byte-identical (**IMPLEMENTED**; characterization tests + AST store-string guard **VERIFIED**).
- **Split-store data-path rewire (Slice 49B)** — the 10 chunk call sites (orchestrator write, search, delete, stats, cascade deletes, index bootstrap, boot readiness, `/healthz`, preflight) now route through `get_vector_store()` instead of `StorageBackend`; `insert_chunks` / `delete_chunks_for_experiment` removed from the `StorageBackend` Protocol (kept on the concrete Mongo/Postgres classes for composite delegation), with an AST-guard rule rejecting any chunk call through `get_storage_backend()`. The 49A equality lock is replaced by **pairing rule (ii)**: a store that can host run state must equal `STORAGE_BACKEND`; a vector-only store (Elasticsearch, Redis, or the test-only `memory` provider) may pair with either run-state store. Delete now orders vector-store-first then run-state (idempotent, retryable on partial failure). `/healthz` gains two-store visibility (`vector_store_backend`, `run_state_mode`, `stores: {vector, run_state}`) while every pre-49B key/value stays byte-identical. `preflight_stores()` in `search_index_guard.py` fails closed — a registered vector store with no index plan raises HTTP 422 rather than silently skipping. Configuration/boot: a missing or placeholder URI for either store aborts server startup; an unreachable-but-configured store is reported by `/healthz` 503 and submit-time preflight 422 only. In-memory `VectorStore` test double + known-answer fixture prove the split-store path end-to-end ahead of the Elasticsearch adapter (Slice 50) (**IMPLEMENTED**; single-store Mongo/Postgres characterization records unchanged).
- **Project-hygiene uplift (2026-09-24)** — Semgrep SAST and OSV-Scanner SCA now run in `nightly.yml` with the same rule packs and waivers as `security-scan.sh` (new `osv-scanner.toml` mirrors `pip-audit.sh`; local Semgrep no longer uses `--config=auto`); `vulture` dead-code gate (`[tool.vulture]`) in pre-commit, `ci.yml` and `quality-gates.sh`; frontend cognitive complexity (`eslint-plugin-sonarjs`, ≤15) added to the complexity report (reporting, 5 functions over); nightly knip + jscpd frontend trend (report only, duplication baseline 6.2%). Fixed GitHub Actions shell-injection pattern in the `ci.yml` gitleaks steps (event values via `env`). Dockerfiles still run as root — documented `nosemgrep` waivers pending an owner decision (**IMPLEMENTED**; Semgrep full repo 0 findings, vulture 0, 472 unit tests).
- **CI cadence split (quine-factory pattern)** — PR/push `ci.yml` is ultra-minimal (unit lint/test/audit/secrets only; **no** daily schedule). Heavy jobs move to separate workflows: `nightly.yml` daily 02:00 (coverage, complexity, live Postgres/Mongo integration, Docker build, full secrets); `supply-chain.yml` Mon 03:00 (SBOM, licenses, Meterian, container-scan, Chalk); `mutation.yml` 1st+15th (mutmut + Stryker); `code-review-graph.yml` nightly schedule only (off PR path). Supersedes monolithic three-cron `nightly.yml` (**IMPLEMENTED**; schedule **VERIFIED** pending next cron/`workflow_dispatch`).

- **Backend coverage raised 59.1% → 70.1%** — 121 new unit tests (ATDD format) cover CLI HTTP client, CLI commands, Voyage embedder, rate limiter, Atlas storage quota, and MongoDB index creation/listing; test suite grows 347 → **468** tests; per-metric floors updated to 72/59/72 (stmts/br/lines); `--cov-fail-under` raised 59 → 70; gap analysis at `docs/plan/gate-evidence/test-gap-analysis-2026-08-07.md` (**VERIFIED** locally).

- **Doc technology badges** — Meterian live security/stability/licensing badges on README + development guide (+ stability on release-process); security toolchain strip (Trivy, gitleaks, TruffleHog, pip-audit, bandit, CycloneDX, Chalk, Dependabot, mutmut, Stryker, Semgrep, OSV) on development.md; stack parity badges (Voyage, sentence-transformers, Docker, Node 22, Postgres/Supabase, Typer/Rich, Aim, Optuna, Stella/SPLADE/HF) across user/contributor guides, QUICKSTART, and docs index (**IMPLEMENTED**).

- **Release via branch + PR** — `./scripts/release/release.sh` creates `release/vX.Y.Z`, commits the bump there, and opens a PR to `main` (never pushes the bump directly). Tag + GitHub release after merge. Aligns with GitHub ruleset **Require a pull request before merging** on `main` (**IMPLEMENTED**; **VERIFIED** via Active Protect-main-branch ruleset).

## [0.12.0] - 2026-07-28

### Added

- **Module theme map** (Slice 44 Should §3) — Behavior | Feature | Function taxonomy for five flat hotspots ([module-theme-map.md](docs/contributor-guide/module-theme-map.md)); Slice 45 landed all five hotspot moves (**IMPLEMENTED**; gate evidence [slice-45.json](docs/plan/gate-evidence/slice-45.json)).
- **Frontend coverage gate** (Slice 44 Must Phase A+B) — `quality-gates.sh` / `pre-push-gates.sh` run `npm run test:coverage`; CI frontend runs `test:ci`; Vitest v8 thresholds with `all: true` (product floor **95/90/95/95** — DECISIONS #142) (**VERIFIED**).
- **Slice 38 COMPLETE — Cutover + ADR-004** — Dual-backend Postgres/pgvector (Supabase) + Mongo accepted ([ADR-004](docs/adr/ADR-004-postgresql-pgvector-vector-store.md); [ADR-003](docs/adr/ADR-003-mongodb-atlas-vector-store.md) superseded). Local comparison VERIFIED ([slice-38-quality-comparison.md](docs/plan/gate-evidence/slice-38-quality-comparison.md): 120-run twins; QUERYING latency ≤2× PASS; rank overlap informational under #129). **No default flip** (#130 Won't) — code default stays `mongodb`; engines independently selectable. Gate evidence: [slice-38.json](docs/plan/gate-evidence/slice-38.json).
- **Local/cloud parity + low-friction switching** (Slice 37) — four-flag `./start-services.sh --{mongodb|postgres}-{local|cloud}` (legacy `--local`/`--postgres`/`-l`/`-p` flag aliases **removed** — they now fail as generic unknown options; env `RAG_LOCAL_ATLAS`/`RAG_LOCAL_POSTGRES` still map with a notice); pre-commit/CI shellcheck now covers root `start-services.sh` as well as `scripts/**/*.sh`; bare start respects `.env` `STORAGE_BACKEND`; compose profiles `mongodb-local`/`postgres-local` (aliases `local-atlas`/`local-postgres`); `database_provider: supabase` → `postgres` + warning; `vector_db_id` = `storage_mode:<host>`; `POST /experiments` rejects config↔server engine mismatch with HTTP 422 **before** index/SIE preflight and persists `storage_mode`; postgres lifecycle `start|stop|reset|status`; optional `SUPABASE_URI` alias for `DATABASE_URL` (canonical `DATABASE_URL` wins when both set); Path B Session-mode / pause runbook verified against live hosted Supabase (`storage_mode=postgres-cloud`). See [postgres-setup.md](docs/user-guide/postgres-setup.md), [configuration.md → Engine × Location](docs/user-guide/configuration.md#-environment-variables-env), [troubleshooting → Config engine mismatch](docs/user-guide/troubleshooting.md#-config-engine-mismatch-database_provider--storage_backend)
- **Postgres index preflight + four-value `storage_mode`** (Slice 36) — experiment submit on `STORAGE_BACKEND=postgres` now verifies the `vector` extension and the `chunks_embedding_384_hnsw` / `chunks_embedding_1024_hnsw` / `chunks_text_search_gin` indexes by catalog introspection and returns **HTTP 422** naming what is missing (no Atlas Admin API calls, no quota/reconcile step); `rag-params-finder indexes list` prints PRESENT/MISSING on Postgres while `indexes reset` stays Atlas-only; `/healthz`, `/health`, and db-stats report `storage_mode` ∈ `mongodb-local` \| `mongodb-cloud` \| `postgres-local` \| `postgres-cloud` — the mode string no longer says `supabase` or `local-postgres`. See [troubleshooting.md → Postgres index preflight failed](docs/user-guide/troubleshooting.md#-postgres-index-preflight-failed)
- **StorageBackend contract suite** — shared live fixtures (`tests/helpers/storage_live.py`, parametrized `storage`) and `tests/contract/test_storage_backend_contract.py` exercise CRUD/cascade/db-stats against Mongo and Postgres; CI `mongo-integration` job (Atlas Local) plus postgres job coverage; sparse/hybrid failure-path tests keep `retriever_postgres` ≥95% branch coverage
- **Postgres sparse + hybrid retrieval** (Slice 35) — `retriever_postgres` tsvector BM25-style sparse and RRF hybrid; backend-aware dashboard copy via `storageLabels.ts`; see [postgres-setup.md](docs/user-guide/postgres-setup.md)
- **Postgres dense retrieval** (Slice 34) — `server/core/retriever_postgres.py` pgvector HNSW dense search with mandatory `embedding_model` filter, Atlas-scale scores (`1 - cosine_distance / 2`), and `hnsw.iterative_scan = strict_order` on every pooled connection; Atlas search-index preflight short-circuits for non-MongoDB backends; `/healthz` reports active `storage_backend` (`mongodb` \| `postgres`); live pgvector tests
- **Postgres/pgvector storage backend** (Slice 33) — `STORAGE_BACKEND=postgres` + `DATABASE_URL`; schema bootstrap (`server/db/postgres/schema.sql`); CRUD/cascade via `PostgresStorageBackend`; `./start-services.sh --postgres` local profile (host port **5433**); `configs/supabase/example-local.yaml`; see [postgres-setup.md](docs/user-guide/postgres-setup.md)
- **Docker build optimisation** (Slice 42) — multi-stage `server.Dockerfile` (`deps` + runtime stages) so compiler toolchain is absent from the runtime image; `--mount=type=cache` on `uv sync` and `npm ci` so dependency layers survive source-only rebuilds; `nginx:alpine` runtime stage for the frontend (62 MB vs 286 MB; no `node_modules` in production); `docker/frontend.nginx.conf` SPA fallback (`try_files $uri /index.html`); path-scoped `docker-build` CI job (`docker/**`, `server/**`, `cli/**`, `frontend/**`, `pyproject.toml`, `uv.lock`) with `continue-on-error: true` on first landing.
- **Bayesian sweep strategy** (Slice 41A) — `execution.search_strategy: bayesian` activates Optuna TPE to tune `chunk_size` and `overlap` automatically; CLI prints a Trial History table with per-trial chunk/overlap/state/score; `bayesian_summary.trial_log` returned by the experiments API; `configs/mongodb/example-local-bayesian.yaml` and `configs/mongodb/example-unified-retrievers-bayesian.yaml` provided as activation examples.
- **Frontend lifecycle component verification** — 7 Vitest + React Testing Library scenarios cover all six experiment lifecycle narratives and their state-specific actions; the tier runs in frontend verification and CI
- **Padding sweep dimension** (PR #48, closes #45) — `paddings` in `ChunkParams`; post-chunk merge-forward via `_apply_padding` in `chunk_text`
- **Slice 21 — SIE Skateboard** — SIE (Superlinked Inference Engine) as a third embedding provider; `embedder_factory.py` single dispatch point for voyage/local/sie; `sie_embedder.py` (BGE-M3, Stella-v5, SPLADE-v3 via remote gateway `SIE_ENDPOINT` + `SIE_API_KEY` or optional self-hosted Docker on `:8720`); `sie_guard.py` preflight before SIE sweeps; `aim_logger.py` Aim experiment run logging (no-op on failure); `POST /api/v1/sweep` Tier 1 ranked sweep endpoint (caller supplies `corpus` list; falls back to topic string); `GET /health` extended with `sie`, `version` fields; `configs/mongodb/example-sie.yaml`; 58 tests
- **Slice 25 — Atlas Local dev mode** — `./start-services.sh --local` / `RAG_LOCAL_ATLAS=1`; `mongodb-atlas-local` Docker container; search indexes auto-provisioned on server boot for local URI (no Atlas UI manual step)
- **Documentation navigation** — root [QUICKSTART.md](QUICKSTART.md), [docs/README.md](docs/README.md) persona index; slice tracker at [docs/plan/slices/PROGRESS.md](docs/plan/slices/PROGRESS.md)
- **Slice 14 Docker Compose** — `./start-services.sh`, `stop-services.sh`, `setup.sh`; `docker-compose.yml` + `docker-compose.dev.yml`; server/frontend Dockerfiles; `/healthz` MongoDB ping; `scripts/health-check.sh`
- **Contributor docs:** Optional `code-review-graph` MCP guidance in [Development Guide](docs/contributor-guide/development.md) and README Contributing section (not required for end users)
- **Agent docs:** Graph-first exploration workflow in [AGENTS.md](AGENTS.md) and [CLAUDE.md](CLAUDE.md)
- **Slice 20 toolchain hardening** — unified `./scripts/ci/quality-gates.sh` mirroring CI; `check_integrity.py`, `pip-audit.sh`
- **CI:** scoped 80% coverage gate, ESLint, bandit SAST, pip-audit, gitleaks secrets scan job
- **Repo lint:** shellcheck (`scripts/*.sh`), actionlint (GitHub Actions), markdownlint (`.markdownlint.json`) in pre-commit, `scripts/repo-lint.sh`, and CI `repo-lint` job
- **Pre-push hook:** fast gates on every `git push` (`scripts/pre-push-gates.sh` → `quality-gates.sh --quick`: pytest, frontend verify, gitleaks; via `install-git-hooks.sh`)
- **Repo hygiene:** `.gitleaks.toml`, `.nvmrc`, `.editorconfig`, `.gitattributes`, Dependabot
- **Frontend:** ESLint + `eslint-plugin-security` wired in CI and pre-commit

### Security

- **Meterian SCA exclusions** — root [`.meterian`](.meterian) waives CVEs / langsmith GHSA with no viable congruent lock fix (aim 4.x yanked; langchainjs false positive; transformers blocked on ST&lt;4; langsmith≥0.8.18 blocked on sie-sdk websockets&lt;15). Same policy as [`.trivyignore`](.trivyignore) / `scripts/pip-audit.sh`; deferred unblocks in [`docs/plan/TRAIL.md`](docs/plan/TRAIL.md) (**IMPLEMENTED**; **VERIFIED** pending next Meterian nightly).

### Changed

- **Slice specs → numbered theme folders** (Slice 40 Should, #162) — `docs/plan/slices/0N-<theme>/SLICE-*.md` by delivery-wave order (`01-core-pipeline` … `07-quality-craft`); [`PROGRESS.md`](docs/plan/slices/PROGRESS.md) stays flat status SSOT; theme index at [`docs/plan/slices/README.md`](docs/plan/slices/README.md). Gate evidence remains flat under `docs/plan/gate-evidence/`.
- **Nightly Stryker budget restored** (Slice 44 Residual §4 / DECISIONS #163) — `frontend/stryker.config.js` mutates only `utils` / `services` / `hooks` (~9 files / ~868 mutants); `ignoreStatic` + exclude `StringLiteral`; `concurrency: 4`; `progress` reporter; `@stryker-mutator/{core,vitest-runner}` pinned **9.6.1**; Nightly job `timeout-minutes: 90` + `upload-artifact@v5`. Nightly finish artifact **VERIFIED** pending run URL.
- **Slice 45 Could leftovers** — FE Scenario/Slice narrative docstrings on shared primitive suites; `scripts/ci/check_coverage_threshold_drift.py` locks Vitest thresholds to `[tool.rag_params_finder.coverage_thresholds]` (incl. `functions=95`); BE GWT-on-touch markers + Slice tags on moved/split suites (DECISIONS #161).
- **Docs sync (Slice 45)** — theme map + architecture/development/CLAUDE/AGENTS/docs index reflect IMPLEMENTED hotspots 1–5; flat `scripts/*` shims deprecate toward `scripts/{ci,docker,release,security}/`.
- **Slice 45 (scripts theme folders)** — moved ops scripts into `scripts/ci/`, `scripts/docker/`, `scripts/release/`, `scripts/security/` (DECISIONS #159); `lib/` unchanged.
- **Slice 45 (phase 1 skateboard)** — moved preflight/health modules into `server/core/guards/` (`search_index_plan`, `search_index_guard`, `sie_guard`, `config_backend_guard`, `health_check`). Coverage/gate `--cov` paths updated to `server.core.guards.*`.
- **Slice 45 (pipeline package)** — moved `orchestrator`, `executors`, `experiment_control`, `startup_reconciliation` into `server/core/pipeline/`; production imports use canonical paths; shim aliases keep `patch("server.core.orchestrator.*")` working.
- **Slice 45 (orchestrator SLAP)** — extracted `server/core/pipeline/search.py` (retriever search helpers) and `signatures.py` (resume/skip param signatures); phase/status + Bayesian bodies stay in `orchestrator.py` so mega-suite `patch("server.core.orchestrator.get_storage_backend")` keeps working.
- **Slice 45 (embedding + retrieval packages)** — moved embedders/`rate_limiter` into `server/core/embedding/` and Mongo/Postgres retrievers into `server/core/retrieval/`; `sys.modules` shims keep `patch("server.core.sie_embedder.*")` / `retriever_mongo.*` working.
- **Slice 45 (rerank package)** — moved `reranker` + `local_reranker` into `server/core/rerank/`; shim aliases keep old import/patch paths working.
- **Slice 45 (db theme packages)** — moved ports/factory into `server/db/ports/`, Mongo adapters into `server/db/mongo/`, Postgres adapters + `schema.sql` into `server/db/postgres/`; shim aliases at old `server.db.*` paths.
- **Slice 45 (fat-surface slim)** — extracted Bayesian/stale-status helpers to `server/api/experiments_lifecycle.py` (`experiments.py` 553→388) and CLI watch/summary presentation to `cli/display.py` (`cli/main.py` 519→246).
- **Slice 45 (FE shared test helpers)** — `frontend/src/test/helpers/{experiments,vectorDbStats,explore,experimentDetail}.ts`; screen + stats suites compose builders (DECISIONS #158).
- **Slice 45 (FE components folder split)** — moved screens/chrome/experiment/stats (+ co-located tests); `App.tsx` imports and Vitest mocks updated (DECISIONS #157).
- **Slice 45 (FE screen SLAP)** — extracted `hooks/useExperimentDetail`, `components/experimentDetail/*`, `experimentList/labels`, `explore/ExplorePanels` (+ duration helpers on `experimentDetailProgress`); screen line counts Detail 1615→986, Experiments 764→670, Explorer 1131→426 (DECISIONS #156).
- **Slice 45 (FE shared primitives)** — extracted `components/chrome/Pagination`, `components/stats/StatTile`+`StatRow`, `utils/feedEntries.appendFeedEntry`, `utils/completionReason.completionReasonLabel`; screens/stats panels compose them (DECISIONS #155).
- **Slice 45 (tests mirror + mega-suite split)** — flat `tests/test_*.py` mirrored under `tests/server/{core,db,api,models}/`, `tests/cli/`, `tests/scripts/`; `test_slice16_parallel_sweep.py` (~2296) split into focused `tests/server/core/pipeline/` modules + `tests/helpers/pipeline_sweep.py`.
- **Nightly Meterian OSS path** — `nightly.yml` Meterian job uses `oss: true` (no `METERIAN_API_TOKEN`), pins scanners to Python + Node (`cli_args`), and archives `meterian-<run>` artifacts (HTML, JUnit, SARIF, CycloneDX + CSV SBOM) for comparison with Anchore (**IMPLEMENTED**; not yet observed on a green nightly run).
- **Shared coverage floors 95/90/95/95** (DECISIONS #142) — FE Vitest **95/90/95/95**; BE **95/90/n/a/95** via `fail_under=95` + `scripts/ci/check_backend_coverage_floors.py` (stmts/br/lines from coverage JSON; functions n/a on coverage.py). Gap tests raised TOTAL ≈97.7%.
- **Fair coverage metric floors** (DECISIONS #141) — FE **95/90/95/95**; BE interim policy 92/85 with `fail_under=90` — **superseded for BE by #142**.
- **Uniform coverage floor ≥90%** (DECISIONS #140) — backend unit scoped gate `--cov-fail-under` / `fail_under` **80→90**; FE briefly aligned to flat 90 before #141. Postgres `retriever_postgres` CI module gate stays **≥95%**.
- **Frontend coverage mop-up** (Slice 44 Phase B follow-on) — expanded GWT coverage for `ExperimentsScreen`, `ExperimentDetailScreen`, `ExperimentControlButtons`, and `devLog`; suite **252** tests / **20** files; measured ≈98.21% / 92.89% / 99.7% / 99.61% (**VERIFIED**).
- **Permanent `mongodb` code default** (DECISIONS #130 Won't) — dual-backend remains operator-select (`STORAGE_BACKEND=postgres` / `--postgres-*`); there is no planned flip of the documented/code default. Operator and agent docs, `.env.example`, and `docker-compose.yml` comments aligned.
- **Local DB ops parity** — shared `wait_for_postgres_local_healthy` + `postgres reset` hints; `scripts/health-check.sh` probes the active `/healthz` backend **and** any present Atlas Local / pgvector containers; operator docs (QUICKSTART Path D, postgres-setup native-dev, troubleshooting, local-environment, architecture) aligned with Mongo lifecycle UX.
- **`STORAGE_BACKEND=mongodb` canonical token** — default and health/docs/CI use `mongodb` (matches YAML `database_provider: mongodb`); legacy `STORAGE_BACKEND=mongo` still accepted and normalized. Operator guides (postgres-setup, configuration, troubleshooting, CLI health examples) updated.
- **Postgres/Supabase operator docs parity** — `postgres-setup.md` mirrors Mongo/SIE scaffolding (env tables, Path B, diagnostics); Supabase clarified as hosted Postgres under `STORAGE_BACKEND=postgres` + canonical `DATABASE_URL` (optional `SUPABASE_URI` alias added in Slice 37); empty-state dashboard offers both `configs/mongodb/` and `configs/supabase/` examples.
- **CLI `indexes` on Postgres** — `indexes list|reset` exits not-applicable when `STORAGE_BACKEND` is not mongodb (no Atlas/`MONGODB_URI` surprise).
- **Unit vs live test split** — `quality-gates.sh` / CI backend / `pre-push-gates.sh` exclude live Mongo/Postgres suites (`tests/contract/`, `tests/server/db/test_postgres_*.py`, `-m "not integration"`); live coverage stays in `postgres-integration` and `mongo-integration` jobs. Session-scoped Postgres pool + schema advisory lock avoid DDL deadlocks when live suites do run interleaved.
- **MongoDB/Postgres boundary hygiene** — rename agnostic `mongo_*` API helpers to port verbs; `retriever.py` → `retriever_mongo.py`; MongoDB-only docstring markers; settings `ensure_storage_ready()`; ops/UI copy no longer assumes Atlas on `--postgres`
- **Example configs split by backend** — YAML examples live under `configs/mongodb/` and `configs/supabase/` with mirrored stems (`example-local.yaml`, `example-voyage.yaml`, `example-sie.yaml`, parallel/bayesian/unified variants). Shared queries remain at `configs/questions.example.json`. Supabase configs use `database_provider: supabase`; dense, sparse, and hybrid retrieval are available on both backends (Slice 35).
- **Slice 39 — Demo-ready dashboard polish** — result-led experiment cards, lifecycle-first detail hierarchy, shared responsive visual tokens, visible focus treatment, WCAG AA contrast, and reduced-motion support; API calls, controls, routing, and polling contracts remain unchanged
- **Slice 24 — Port standardisation** — dashboard dev server `:5374` (was Vite default `:5173`); SIE gateway `:8720` (was `:8080`); backend `:8001` unchanged
- **MongoDB backend unification (Slice 25B)** — `./start-services.sh --local` and `mongodb start|stop|reset|status` replace `scripts/local-atlas.sh`; `cloud-setup.md` merged into [`docs/user-guide/mongodb-setup.md`](docs/user-guide/mongodb-setup.md); local Atlas overlay in `docker-compose.yml` via `RAG_SERVER_MONGODB_URI` env override
- **Pre-push hook** (2026-05-28): replaced `pre-commit run --all-files` on push with `quality-gates.sh --quick` so push runs pytest and frontend verify, not only lint hooks
- Upgraded urllib3, starlette, idna, langchain-core via uv dependency overrides
- Pre-commit: gitleaks config, frontend lint hook, bandit hook (`uv run bandit … -ll`, aligned with CI)

### Deprecated

- **`server.core.{search_index_plan,search_index_guard,sie_guard,config_backend_guard,health_check}`** — shim re-exports remain for one release; prefer `server.core.guards.<module>`. Removal trigger: next minor after this notice (DECISIONS #146/#147).
- **`server.core.{orchestrator,executors,experiment_control,startup_reconciliation}`** — shim module aliases remain for one release; prefer `server.core.pipeline.<module>` (DECISIONS #148).
- **`server.core.{embedder,local_embedder,sie_embedder,embedder_factory,rate_limiter}`** — shim aliases; prefer `server.core.embedding.<module>` (DECISIONS #150).
- **`server.core.{retriever_mongo,retriever_postgres}`** — shim aliases; prefer `server.core.retrieval.<module>` (DECISIONS #150).
- **`server.core.{reranker,local_reranker}`** — shim aliases; prefer `server.core.rerank.<module>` (DECISIONS #151).
- **`server.db.{storage,retriever_backend,store_factory,stats_common,atlas,mongodb_uri,mongo_store,mongo_stats,indexes,postgres_*}`** — shim aliases; prefer `server.db.{ports,mongo,postgres}.*` (DECISIONS #152). Former flat `server.db.postgres` is the **package** (pool helpers re-exported on `__init__`); there is no `server/db/postgres.py` shim.
- **Flat `scripts/*.sh` / `scripts/check_*.py` / `scripts/bump_version.py`** — thin shims remain for one minor; prefer `scripts/{ci,docker,release,security}/<name>` (DECISIONS #159). Removal trigger: next minor after this notice (same window as server shims).

### Fixed

- **Slice theme-folder link depth** — relative links from `docs/plan/slices/0N-<theme>/` and flat `PROGRESS.md` to guides, ADRs, PRD/TRAIL, gate-evidence, `PROGRESS`, and `server/db/postgres/schema.sql`; stale flat paths in `.env.example` and DECISIONS #133; living `schema.sql` hrefs under user/contributor guides.
- **Unit tier without a database URI** — experiment detail no longer resolves a storage backend when run rows are already present, and Mongo `store_factory` tests supply a URI, so the unit suite passes with `MONGODB_URI` unset (CI) as well as with a populated `.env` (local)
- **Bayesian PARTIAL+failures `UnboundLocalError`** — `_finalise_bayesian_experiment` had no `completion_reason` assignment when `final_status` was `PARTIAL` with `failed_count > 0`; added `else: completion_reason = "partial_completion"` branch, preventing an `UnboundLocalError` crash on experiments where some trials failed but not all. Uncovered by acceptance test AT-08 in this slice.
- **Dependency audit determinism** — audit the project `.venv`, upgrade Pillow to `>=12.3.0`, and document narrow ML advisory exceptions where patched releases require an incompatible major upgrade or lack a declared-platform wheel
- **Semantic chunker overlap** (PR #47, closes #44) — `overlap` honored with sentence-granular trailing-sentence carry; fixes duplicate sweep runs when varying overlap
- **Semantic chunker review follow-up** (PR #61) — config warning when `overlap >= chunk_size`; mocked dispatch-chain regression tests; `_overlap_sentences` append+reverse perf fix
- **Padding config warnings** (PR #60) — `UserWarning` when `paddings` exceed `chunk_size`
- **`start-services.sh`** — pass `--profile local-atlas` before `docker compose up` (was incorrectly appended to `up` args, causing `unknown flag: --profile`)
- **Local Atlas MongoDB connection** — `mongo_client_kwargs()` applies TLS only for cloud `*.mongodb.net` URIs; fixes SSL handshake failures against `mongodb-local`
- CI: read Node version from repo-root `.nvmrc` (`setup-node` resolves paths from checkout root, not `frontend/` working directory)
- CI: `astral-sh/setup-uv` v4 → v7 (Dependabot)
- CLI: `httpx.Client(timeout=…)` default timeout on constructor (SAST/runtime parity)

---

## [0.11.0] - 2026-05-23

### Added

- **Weighted averaging metric** (`query_avg_score`) for query-level fairness — prevents queries with many results from dominating average scores
- **Tiebreaker explanation UI** when multiple configs achieve same max score — shows why one config was ranked #1
- **Configurable tiebreaker** via `TIEBREAKER_METRIC` env var (default: `query_avg`, legacy: `chunk_avg`)
- Detailed results tab with **chunk size/overlap badges** — map individual results back to hyperparameter configs
- **Query text display** in detailed results — see which query each result answered
- **Sweep dimensions collapsible panel** with Cartesian product calculation (e.g., "1 model × 5 methods × 3 sizes × 2 overlaps = 30 configs")

### Changed

- Backend sorting now uses **4-level tiebreaker** (max_score DESC, query_avg_score DESC, chunk_size ASC, overlap ASC)
- Config ranking uses **weighted query_avg_score** by default instead of unweighted chunk average
- Hyperparameters and Detailed Results tabs now have **clear explanatory headers**

### Fixed

- Confusing UI when multiple configs achieved same max score with no explanation why one was "best"
- Detailed Results tab didn't show chunk size/overlap → couldn't map results back to configs
- Missing query text in Detailed Results → couldn't tell which query each result answered

---

## [0.10.0] - 2026-05-23

### Added

- **Unified retriever configuration format** (`retrievers` list) — cleaner sweep expansion
- **Auto-migration** from old `retrieval.methods` format to new `retrievers` format
- Support for **multiple rerankers** in sweep (each as separate dimension, not chained)

### Changed

- Each entry in `retrievers` list is **one sweep dimension** (one retriever per run, not a pipeline)
- Dense/sparse/hybrid + rerankers now treated uniformly in sweep expansion
- Maintained **backward-compatible DB fields** (`retrieval_method`, `retrieval_provider`, `retrieval_model`)

---

## [0.9.1] - 2026-05-23

### Added

- **Option A scoped logging** across server, CLI, and dashboard (`[rag-params-finder] [Scope] ...` format)
- **Elapsed + ETA display** on experiment progress card (linear projection from completed runs)
- **Timezone-aware UTC timestamps** (PyMongo `tz_aware=True`) — fixes browser elapsed/duration misparse
- **`started_at` timestamp** set on first run (excludes queue time from duration and ETA)
- **Atlas cluster tier specs** in vector DB stats (tier, provider, region via `resolve_tier_specs()`)

### Changed

- Duration stat shows "—" while running or paused (was incorrectly calculated during execution)
- Single control button location in header (removed duplicate pause/resume/cancel from banners)

---

## [0.9.0] - 2026-05-23

### Added

- **Search index preflight validation** before sweep starts — HTTP 422 on submit if indexes insufficient
- **`search_index_plan`** module — derives required indexes from config and assesses M0 quota capacity
- **`search_index_guard`** module — cluster snapshot + `ensure_indexes` retry with mismatch detection
- **`indexes list` CLI command** — shows known vs unknown indexes cluster-wide
- **`indexes reset` CLI command** — drop unknown indexes or rebuild chunks indexes (`--all` flag)
- **M0 3-index cluster quota guard** — prevents sweeps from exceeding free-tier limits
- **17 pytest scenarios** for search index planning, capacity assessment, and preflight guards

### Changed

- Experiments fail fast **before embedding** if required indexes are missing (saves API calls and time)

---

## [0.8.1] - 2026-05-20

### Added

- **39 pytest regression tests** total
- Embedder dispatch tests (local vs Voyage routing)
- Retriever index selection tests (`get_index_name` by dimension)
- Model registry validation tests (provider/model cross-checks)
- Database stats aggregation tests (cluster grouping, experiment footprint)
- Kimchi adapter tests (CAST payload format, runtime dimensions)

---

## [0.8.0] - 2026-05-13 to 2026-05-20

### Added

- **Kimchi embedding provider** (CAST OpenAI-compatible embeddings via `/v1/embeddings`)
- **Runtime dimension detection** for Kimchi models (no hardcoded dimensions)
- **Kimchi model registry entries** with `contextualized` flag for routing
- **4-model Kimchi example config** demonstrating provider-agnostic sweep

---

## [0.7.1] - 2026-05-19

### Added

- **Dedicated thread pools** (`SWEEP_EXECUTOR`, `HEAVY_READ_EXECUTOR`) to prevent API blocking during sweeps
- **Decoupled dashboard poll intervals**: list 2s, vector DB stats 60s, Search Explorer 15s (constants in `frontend/src/constants.ts`)
- **Batched db-stats aggregations** to reduce MongoDB query load
- **PollingIndicator anti-jitter** (`showDelayMs=600`, `minVisibleMs=1000`) — sync badge no longer flickers on fast polls

### Changed

- Experiment list loads within **seconds** during active sweeps (was blocked by db-stats aggregations)
- Vector DB stats may lag but **do not block** the list API

---

## [0.7.0] - 2026-05-19

### Added

- **Vector DB stats dashboard** with cluster-grouped storage metrics (chunks count, storage MB, cluster quota)
- **Atlas storage quota via Admin API** (`resolve_tier_specs()` + optional `MONGODB_STORAGE_LIMIT_MB` override)
- **Experiment pause/resume control** (`_SweepControl` threading events, cooperative sweep halt)
- **Boot reconciliation for orphaned runs** — marks stale `running` experiments as `partial` or `complete` on server restart
- **Voyage model catalog expansion** — 12 models total (voyage-4 series, domain models, voyage-3 legacy)
- **voyage-context-3 contextualized embedding API** — 32K token window with automatic segment splitting
- **Collapsible UI panels** with `localStorage` persistence (vector DB stats, experiment rows)

### Changed

- `resume_sweep()` skips **already-completed param signatures** (resumes from next incomplete combination)
- Experiment status `paused` is **non-terminal** (dashboard polls continue until resumed or cancelled)

---

## [0.6.0] - 2026-05-19

### Added

- **Experiment deletion with confirmation** (CLI + dashboard)
- **CLI `delete` command** with `--force` flag to skip interactive prompt
- **Dashboard ConfirmDeleteModal** with experiment details and deletion warning
- **Cascade cleanup** across all collections (experiments, run_status, chunks, results)
- **Deletion statistics display** (documents deleted per collection)

### Changed

- **Running experiments cannot be deleted** — API returns 400 error (must cancel first)
- Delete button **disabled for running experiments** with tooltip explanation

---

## [0.5.0] - 2026-05-17

### Added

- **LoadingFeedbackPanel** with **byte-level progress tracking** via ReadableStream
- **Pagination** to experiments list (10 items/page)
- **Pagination** to runs table (10 runs/page)
- **Pagination** to configs table (5/page)
- **PollingIndicator** for background syncs (subtle "Syncing..." badge)
- **DashboardShell** + **AppPageChrome** unified layout (shared header/nav/title/back-button across screens)
- **ExperimentProgressCard** reusable component (circular progress with default/compact variants)
- **Activity feed** in LoadingFeedbackPanel (fetch milestones: start → headers → chunks → complete)

### Changed

- Full progress panel for **initial loads**; subtle polling badge for **background refreshes**
- Polling indicator only shows **after first load completes** (`initialLoadDone` flag per screen)

---

## [0.4.1] - 2026-05-05

### Added

- **Architecture Decision Records** (ADRs) in `docs/adr/` (two-process architecture, dual providers, MongoDB Atlas choice)
- **Slice specifications** in `docs/plan/slices/` (detailed acceptance criteria, verification steps)
- **Pre-commit hooks** (ruff, mypy) via `.pre-commit-config.yaml`
- **Comprehensive badges** across README and docs (build status, coverage, license, Python/Node versions)
- **Quality gates baseline documentation** (lint, type check, test counts, bundle size)

---

## [0.4.0] - 2026-05-17

### Added

- **Fixed chunker** (character-window slicing with configurable overlap)
- **Token chunker** (LangChain `TokenTextSplitter` with cl100k_base encoding)
- **Sentence chunker** (NLTK `sent_tokenize` with character-budget grouping)
- **Semantic chunker** (sentence-transformers cosine similarity grouping; chunk_size as hard cap, overlap ignored)
- **Sparse retrieval** (Atlas BM25 via `$search`)
- **Hybrid retrieval** (RRF merge with k=60, combines dense + sparse)
- **5 example configs** covering all features (all chunkers, all retrievers, local + Voyage)
- **Atlas Full Text Search index setup docs** in `CLAUDE.local.md`

### Changed

- `search()` dispatcher conditionally embeds query (only for dense/hybrid, not sparse)
- Semantic chunker always uses `all-MiniLM-L6-v2` (provider-agnostic, keeps chunking independent of embedding config)

---

## [0.3.0] - 2026-05-02

### Added

- **Local embedding** with sentence-transformers (`all-MiniLM-L6-v2`, 384-dim, ~23MB)
- **Local reranking** with CrossEncoder (`cross-encoder/ms-marco-MiniLM-L-6-v2`, ~23MB)
- **Explicit provider routing** (`provider` field in YAML config drives end-to-end dispatch)
- **Separate vector indexes per dimension** (`vector_index_1024` for Voyage, `vector_index_384` for local)
- **No API key required** for local provider (fully offline embedding + reranking)
- **Model registry** (`server/core/model_registry.py`) — unified catalog for embedding + reranker models
- **Pydantic validators** cross-check model names match declared provider (fast-fail at config parse time)

### Changed

- Provider flows through `RunParams` → orchestrator → embedder/reranker (explicit routing, no runtime lookups)

---

## [0.2.0] - 2026-05-02

### Added

- **Reranking** with Voyage `rerank-2.5-lite` (refines dense search: top-20 candidates → top-5 final)
- **Cartesian product sweep expansion** (N models × M methods × P sizes × Q overlaps → N×M×P×Q runs)
- **Live status tracking** with phase indicators (QUEUED → PARSING → CHUNKING → EMBEDDING → STORING → QUERYING → RERANKING → COMPLETE)
- **Multiple queries from persona JSON** files (loop over all questions per run, store `persona_id` and `focus`)
- **CLI `--watch` flag** for live progress (Rich Live table polling runs every 2s)
- **ExperimentDetailScreen** with drill-down (phase dots, run table, polling until terminal status)

### Changed

- `run_sweep()` + `run_single()` split (sweep management vs pipeline execution, Single Responsibility)
- `on_error: continue/stop` allows partial completion without losing all results
- Experiment status `partial` distinguishes "some failed" from "all failed" or "all complete"

---

## [0.1.0] - 2026-05-02

### Added

- **End-to-end RAG parameter sweep pipeline** (parse PDF → chunk → embed → store → query → search → results)
- **Voyage AI voyage-3.5-lite embedding** (1024-dim, $0.06/1M tokens)
- **Recursive text chunker** (LangChain `RecursiveCharacterTextSplitter`)
- **DENSE vector search** with MongoDB Atlas (cosine similarity)
- **FastAPI server** with `/experiments` endpoints (POST submit, GET list, GET by ID)
- **React dashboard** with experiments list (status badges, run counts, clickable rows)
- **CLI submission** via `rag-params-finder run --config <yaml>`
- **BackgroundTasks** for async sweep execution (no Celery required for MVP)

---

## [0.0.1] - 2026-04-15

### Added

- **Project skeleton** and initial architecture
- **MongoDB Atlas vector search integration** (PyMongo client, collection helpers)
- **Basic experiment orchestration pipeline** (PDF parser, chunker dispatcher, orchestrator stub)
- **CLI submission framework** (Typer app, config loader, API client)

---

[Unreleased]: https://github.com/neomatrix369/rag-params-finder/compare/v0.11.0...HEAD
[0.11.0]: https://github.com/neomatrix369/rag-params-finder/compare/v0.10.0...v0.11.0
[0.10.0]: https://github.com/neomatrix369/rag-params-finder/compare/v0.9.1...v0.10.0
[0.9.1]: https://github.com/neomatrix369/rag-params-finder/compare/v0.9.0...v0.9.1
[0.9.0]: https://github.com/neomatrix369/rag-params-finder/compare/v0.8.1...v0.9.0
[0.8.1]: https://github.com/neomatrix369/rag-params-finder/compare/v0.8.0...v0.8.1
[0.8.0]: https://github.com/neomatrix369/rag-params-finder/compare/v0.7.1...v0.8.0
[0.7.1]: https://github.com/neomatrix369/rag-params-finder/compare/v0.7.0...v0.7.1
[0.7.0]: https://github.com/neomatrix369/rag-params-finder/compare/v0.6.0...v0.7.0
[0.6.0]: https://github.com/neomatrix369/rag-params-finder/compare/v0.5.0...v0.6.0
[0.5.0]: https://github.com/neomatrix369/rag-params-finder/compare/v0.4.1...v0.5.0
[0.4.1]: https://github.com/neomatrix369/rag-params-finder/compare/v0.4.0...v0.4.1
[0.4.0]: https://github.com/neomatrix369/rag-params-finder/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/neomatrix369/rag-params-finder/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/neomatrix369/rag-params-finder/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/neomatrix369/rag-params-finder/compare/v0.0.1...v0.1.0
[0.0.1]: https://github.com/neomatrix369/rag-params-finder/releases/tag/v0.0.1
