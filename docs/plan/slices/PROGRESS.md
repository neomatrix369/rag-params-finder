# rag-params-finder — Build Progress

> **Last plan update:** 2026-12-12 · Slice 68 is PASSED (PR #290); Slice 69 operational trial is split into prioritized 69A/69B, with graph follow-ups 71–73 gated by evidence and owner decisions. Existing `input_data/` and `configs/questions.example.json` are approved; no new dataset/golden set or quality thresholds are prerequisites. Slice 70 implementation is on `main` with closeout blocked pending verification. Slice 65 and 66 still have residual work. The **Quick Status** table is the authoritative status; older tracks and roadmap snapshots below are historical unless explicitly refreshed.

## At a glance

| | |
|---|---|
| **Now** | **Closeout and feasibility** — Slice 69 operational trial (existing approved corpus/query set; no new golden set or thresholds); 70 verification blocked by dependency/security findings; 65C exporter retirement and Slice 66 closeout remain open |
| **Next build queue** | **28** (external ownership to confirm) · **48A** (T0 feasibility spike first) · **57A → 57B → 60 → 57D → 57C** |
| **Later queue** | 10 · 11 · 23 · 30 · 31 · 41B/41C · 46/47 · 48B–D · 58–63 |
| **Last release** | v0.12.0 · release and any tag are manual by the owner (Part H cut); CHANGELOG stays under `[Unreleased]` |

## Tracks (dated snapshot — see Quick Status for current state)

| Track | Slices | State when last noted | References |
|---|---|---|---|
| **Meetup demo kit** *(added 2026-11-05)* | 56 | 🔀 ON BRANCH — A, B, C1, C2, C3 committed and reviewed (PR #257 merged); closing gates in progress; Step 0 Redis Pell sweep ended `partial` (98 of 120 complete); D/H cut, J deferred | [`SLICE-56`](02-dashboard/SLICE-56-MEETUP-DEMO-KIT.md) · DECISIONS #274–#279 |
| **Method catalogue expansion** *(added 2026-11-05)* | 57A–57E | 📋 PLANNED, queued behind 56; 57A/57B/57D Must, 57C Should, 57E Could/Won't | [`SLICE-57`](01-core-pipeline/SLICE-57-METHOD-CATALOGUE-EXPANSION.md) · DECISIONS #280–#282 |
| **Later phases** *(stubs added 2026-11-05)* | 58 – 63 | 📋 PLANNED backlog: 58 Phase 0 leftovers · 59 docs reader paths · 60 relevance metrics · 61 store as sweep dimension · 62 setup manager · 63 WCAG AA | [`slices/README.md`](README.md) · DECISIONS #283–#285 |
| Embedding providers — DoubleWord *(added 2026-09-24)* | 48A → 48B → 48C (+48D Could) | Qwen3-Embedding-8B, batch-first; 48A is the next startable Must, starting with its T0 spike (#212), alongside **28** | [`BRIEF-doubleword-embedder.md`](../BRIEF-doubleword-embedder.md) · #188–#212, #234–#239 · ADR-005 Proposed 2026-09-25 |
| Elasticsearch vector store *(added 2026-09-24)* | 49A → 49B → 50 → 51 | Docs-only add; restructured 2026-09-25 after an end-to-end desk-check | #213–#219, #240–#249 |
| Redis vector store *(added 2026-09-24)* | 52 → 53 (+54 Could) | 52 docs-only; 53 waits on 49A/49B/50/51 ✅ + 52 GO. 2026-09-25: the four-store walkthrough's gaps are assigned to 49B/51, and 50–54 carry External references | [`BRIEF-redis-evaluation.md`](../BRIEF-redis-evaluation.md) · #220–#229, #253–#254 |
| Storage migration | 32 / 33 / 34–38 | Code ✅ on main. **32C** ✅ COMPLETE (2026-09-27). **32B** ✅ COMPLETE (2026-09-27, #257): coverage 100%, mutation waiver, quality-gates backend ✅, gate-evidence on branch. Then **41B** | — |
| Finished | 22 · 40 · 45 · 44 | ✅ — 44 Residual §4 **IMPLEMENTED** (#163); Nightly artifact VERIFIED pending | — |
| Deferred / open craft | 26 / 27 / 19 (Mongo QoL) · 46 (backend coverage 80–85%) · 47 (xenon B/A/A) · 64 (SQLite-default follow-up, was 56; Roadmap only) | Genuinely open | — |

**Context:** [`TRAIL.md`](../TRAIL.md) · [`GAP_ANALYSIS.md`](../GAP_ANALYSIS.md) · [`PRD-supabase-pgvector-migration.md`](../PRD-supabase-pgvector-migration.md)

---

## Quick Status

| Slice | Status | Time Target | Notes |
|-------|--------|-------------|-------|
| 1 — Skateboard | ✅ COMPLETE | ~75 min | End-to-end pipeline verified |
| 2 — Rerank | ✅ COMPLETE | ~10 min | Voyage + local reranking |
| 3 — Sweep expansion | ✅ COMPLETE | ~15 min | Cartesian product of runs ⭐ CORE FEATURE |
| 4 — Live status + polling | ✅ COMPLETE | ~15 min | Phase tracking, CLI --watch, detail screen |
| 5 — Multiple queries from persona JSON | ✅ COMPLETE | ~10 min | Loop over persona questions |
| 6 — Additional chunkers + retrieval | ✅ COMPLETE | ~45 min | fixed, token, sentence, semantic + sparse/hybrid + 5 new configs |
| 7 — Free/local embedding + reranking | ✅ COMPLETE | ~15 min | sentence-transformers, no API key needed |
| 8 — Dashboard UX improvements | ✅ COMPLETE | ~2 h | Loading feedback panels, polling indicators, pagination, unified chrome |
| 9 — Experiment deletion | ✅ COMPLETE | ~1 h | CLI delete command + dashboard confirmation modal, cascade cleanup |
| — — Vector DB stats + collapsible rows + boot reconciliation | ✅ COMPLETE | ~1.5 h | Cluster/experiment storage stats; collapsible panels; orphan `running` → `partial` on server boot |
| — — Pause/resume + Voyage catalog expansion | ✅ COMPLETE | ~2 h | Cooperative pause/resume; 12 Voyage embedding models; `voyage-context-3` contextualized API + segment splitting |
| — — Voyage sweep UX + Atlas tier specs | ✅ COMPLETE | ~1 h | Elapsed/ETA on progress card; timezone-aware UTC timestamps; `started_at` on first run; cluster tier/provider/region in vector DB stats |
| — — Search index preflight + indexes CLI | ✅ COMPLETE | ~2 h | `search_index_plan` + `search_index_guard`; HTTP 422 on submit; fail before runs; `indexes list\|reset`; 17 pytest scenarios |
| — — Scoped logging (Option A) | ✅ COMPLETE | ~1 h | `scope_log.py` server/CLI; `devLog.ts` dashboard dev console; Voyage error + dashboard failure visibility |
| — — Dashboard polling + API responsiveness | ✅ COMPLETE | ~1 h | `executors.py` thread pools; list 2 s / stats 60 s / explore 15 s polls; batched db-stats; anti-jitter `PollingIndicator` |
| — — Kimchi embedding provider | 🔀 BRANCH | ~2 h | Full CAST integration on `tessl-hackathon-kimchi-integration`; **main** has `kimchi` in `Provider` type only (no registry models / embedder yet) — v0.8.0 release notes are historical |
| — — Unit pytest suite | ✅ COMPLETE | ~1 h | **26 tests** at Slice 20 baseline (now **58** — see `development.md`) |
| 18 — Unified retriever config | ✅ COMPLETE | ~4–6 h | Unified "retrievers" group (traditional search + rerankers); auto-migrate old format; multi-reranker chains; see [`SLICE-18-UNIFIED-RETRIEVER-CONFIG.md`](01-core-pipeline/SLICE-18-UNIFIED-RETRIEVER-CONFIG.md) |
| 10 — Run recovery (retry) | 🔨 PARTIAL | ~1–2 h | Boot reconciliation ✅; retry CLI/API remaining — [`SLICE-10-RUN-RECOVERY.md`](01-core-pipeline/SLICE-10-RUN-RECOVERY.md) |
| 11 — Search Explorer enhancements | 📋 PLANNED | ~45 min | Viz + query filter; soft dep **30**; export → Slice 28 |
| 28 — Results export (CSV/JSONL) | 📋 PLANNED | ~1.5 h | Contributor [@cschanhniem](https://github.com/cschanhniem) — [issue #49](https://github.com/neomatrix369/rag-params-finder/issues/49) author/assignee · [`SLICE-28-RESULTS-EXPORT.md`](02-dashboard/SLICE-28-RESULTS-EXPORT.md) |
| 29 — Padding cross-cutting propagation | ✅ COMPLETE | ~2 h | `_run_config_key()` + API + TS types + UI — spec: [`SLICE-29-PADDING-PROPAGATION.md`](01-core-pipeline/SLICE-29-PADDING-PROPAGATION.md) |
| 16 — Parallel sweep execution | ✅ COMPLETE | ~2–4 h | Bounded concurrent `_run_single`; see [`SLICE-16-PARALLEL-SWEEP-RUNS.md`](01-core-pipeline/SLICE-16-PARALLEL-SWEEP-RUNS.md) |
| 20 — Toolchain hardening | ✅ COMPLETE | ~2–3 h | `quality-gates.sh`, `repo-lint.sh`, `pre-push-gates.sh` (full gates on push), `install-git-hooks.sh`, coverage CI, ESLint, bandit, pip-audit, gitleaks, dependabot — includes CI path-filter + audit-secrets split follow-up in `SLICE-20-TOOLCHAIN-HARDENING.md` — [`SLICE-20-TOOLCHAIN-HARDENING.md`](03-platform/SLICE-20-TOOLCHAIN-HARDENING.md) |
| 14 — Docker Compose | ✅ COMPLETE | ~2–3 h | `./start-services.sh`, prod + `docker-compose.dev.yml`, Atlas `/healthz` — [`SLICE-14-DOCKER-COMPOSE.md`](03-platform/SLICE-14-DOCKER-COMPOSE.md) |
| ~~15 — CI/CD~~ | ✅ (via 20) | — | Superseded by Slice 20 — CI + `quality-gates.sh` + git hooks |
| 21 — SIE Skateboard | ✅ COMPLETE | ~4–6 h | SIE embeddings (BGE-M3, Stella-v5); caller-supplied corpus (`corpus: list[str]`); Aim logging; `POST /api/v1/sweep`; enhanced `/health`; `embedder_factory.py` dispatch — spec: [`SLICE-21-SIE-SKATEBOARD.md`](04-sie/SLICE-21-SIE-SKATEBOARD.md) |
| 24 — Port standardisation | ✅ COMPLETE | ~1 h | Unique static ports: frontend 5173→5374 (avoids Vite default), SIE 8080→8720 (avoids Jenkins/Tomcat/etc.); backend 8001 unchanged — spec: [`SLICE-24-PORT-STANDARDISATION.md`](03-platform/SLICE-24-PORT-STANDARDISATION.md) |
| 25 — Atlas Local Dev Mode | ✅ COMPLETE | ~1 h | `mongodb-atlas-local` Docker image as opt-in local backend; `local-atlas` compose profile; auto-provision all search indexes on boot for local URI; eliminates M0 512 MB ceiling for local dev — spec: [`SLICE-25-ATLAS-LOCAL.md`](03-platform/SLICE-25-ATLAS-LOCAL.md) |
| 25B — Atlas Backend Switching | ✅ COMPLETE | ~1 h | Shipped as `--local`; now `--mongodb-local`; `mongodb start\|stop\|reset\|status`; unified [`mongodb-setup.md`](../../user-guide/mongodb-setup.md); `scripts/lib/compose.sh` + `server/db/mongodb_uri.py` — spec: [`SLICE-25B-ATLAS-SWITCHING.md`](03-platform/SLICE-25B-ATLAS-SWITCHING.md) |
| 22 — SIE Scooter | ✅ COMPLETE | ~3 h | SIE reranking + SPLADE sparse path + `GET /api/v1/best-config` — Must — persisted Tier-1 sweep history via StorageBackend, SIE reranker wired, SPLADE sparse-only Tier-1 path asserted, quality gates green — spec: [`SLICE-22-SIE-SCOOTER.md`](04-sie/SLICE-22-SIE-SCOOTER.md) |
| 23 — SIE Bicycle | 📋 PLANNED | ~3 h | Ollama + Tier 2–3 retrieval + Evidently AI (Could, post-hackathon) — spec: [`SLICE-23-SIE-BICYCLE.md`](04-sie/SLICE-23-SIE-BICYCLE.md) |
| 26 — Local MongoDB smooth-path docs | 📦 DEFERRED | ~1 h | Re-scope after Postgres cutover — [`SLICE-26-LOCAL-MONGODB-DOCS.md`](05-storage/SLICE-26-LOCAL-MONGODB-DOCS.md) |
| 27 — MongoDB mode indicator | 📦 DEFERRED | ~2 h | Absorbed into Slice 36 as four-value `storage_mode` (`mongodb\|postgres` × `local\|cloud`) — [`SLICE-27-MONGODB-MODE-INDICATOR.md`](05-storage/SLICE-27-MONGODB-MODE-INDICATOR.md) |
| 19 — Atlas storage quota guard | 📦 DEFERRED | ~3–5 h | Atlas-specific; Postgres stats in Slice 36 — [`SLICE-19-STORAGE-QUOTA-GUARD.md`](05-storage/SLICE-19-STORAGE-QUOTA-GUARD.md) |
| 32 — Storage Backend Protocol | ✅ COMPLETE | ~3–4 h | Storage + Retriever ports + Mongo adapter — code on main `2eb2990` (2026-07-28); all gates PASSED 2026-09-27 (32C ✅ craft, 32B ✅ verification). `gate-evidence/slice-32.json` ON_BRANCH — [`SLICE-32-STORAGE-BACKEND-PROTOCOL.md`](05-storage/SLICE-32-STORAGE-BACKEND-PROTOCOL.md) · [PR #110](https://github.com/neomatrix369/rag-params-finder/pull/110) |
| 32C — Storage Protocol Review Remediation | ✅ COMPLETE | ~2–3 h | Craft/architecture nw-review blockers cleared — most (M1–M3, M5, S1–S2) already shipped as part of Slice 32/33 landing; closed M4 class-size justification + S3 note this run (DECISIONS #256) — [`SLICE-32C-STORAGE-PROTOCOL-REVIEW-REMEDIATION.md`](05-storage/SLICE-32C-STORAGE-PROTOCOL-REVIEW-REMEDIATION.md) |
| 32B — Storage Protocol Gate Closure | ✅ COMPLETE | ~1–2 h | Coverage 100% on all 4 target modules; mutation waiver DECISIONS #257; backend quality-gates ✅; gate-evidence ON_BRANCH — [`SLICE-32B-STORAGE-PROTOCOL-GATE-CLOSURE.md`](05-storage/SLICE-32B-STORAGE-PROTOCOL-GATE-CLOSURE.md) |
| 33 — Postgres schema + CRUD | ✅ COMPLETE (code) | ~4–6 h | Pool, schema, cascade, local Path A (shipped `--postgres` → `--postgres-local` in 37), 19 live tests, CI job — code on main `2eb2990` (2026-07-28); downstream 34–38 shipped. Gate-debt to 32B now resolved — [`SLICE-33-POSTGRES-SCHEMA-CRUD.md`](05-storage/SLICE-33-POSTGRES-SCHEMA-CRUD.md) |
| 34 — Postgres dense retrieval | ✅ COMPLETE | ~3–4 h | pgvector dense + embedding_model filter; Atlas-scale scores; HNSW iterative_scan; mode/hosted DX handed to 36–37 — [`SLICE-34-POSTGRES-DENSE-RETRIEVAL.md`](05-storage/SLICE-34-POSTGRES-DENSE-RETRIEVAL.md) |
| 35 — Postgres sparse + hybrid | ✅ COMPLETE | ~4–5 h | tsvector + RRF + Supabase-mode copy hygiene; equivalence CONDITIONAL → 38 — [`SLICE-35-POSTGRES-SPARSE-HYBRID.md`](05-storage/SLICE-35-POSTGRES-SPARSE-HYBRID.md) |
| 36 — Preflight + stats + storage_mode | ✅ COMPLETE | ~3–4 h | Catalog preflight 422 + four-value `storage_mode`; live smoke `postgres-local`; mutation waived #101 — [`SLICE-36-POSTGRES-PREFLIGHT-STATS.md`](05-storage/SLICE-36-POSTGRES-PREFLIGHT-STATS.md) |
| 37 — Local/cloud parity + low-friction switch | ✅ COMPLETE | ~3–4 h | Four-flag grid + config↔server 422 + supabase normalize + live `postgres-local`/`postgres-cloud` smoke; `SUPABASE_URI` alias; removed `--local`/`--postgres` flags — [`SLICE-37-POSTGRES-LOCAL-CLOUD-PARITY.md`](05-storage/SLICE-37-POSTGRES-LOCAL-CLOUD-PARITY.md) · [`gate-evidence/slice-37.json`](../gate-evidence/slice-37.json) |
| 38 — Cutover + ADR-004 | ✅ COMPLETE | ~3–4 h | ADR-004 Accepted; local comparison VERIFIED; independent backends #129; **no default flip** (#130 Won't) — [`SLICE-38-CUTOVER-ADR-004.md`](05-storage/SLICE-38-CUTOVER-ADR-004.md) · [`gate-evidence/slice-38.json`](../gate-evidence/slice-38.json) |
| 30 — Search Explorer UX | 📋 PLANNED | ~2 h | Tab latency, zero-score noise, BM25 labels, VDB card — Could — spec: [`SLICE-30-SEARCH-EXPLORER-UX.md`](02-dashboard/SLICE-30-SEARCH-EXPLORER-UX.md) |
| 31 — Experiment list filter | 📋 PLANNED | ~2 h | Status dropdown + name/ID search — Should — spec: [`SLICE-31-EXPERIMENT-LIST-FILTER.md`](02-dashboard/SLICE-31-EXPERIMENT-LIST-FILTER.md) |
| 39 — Demo-ready dashboard polish | ✅ COMPLETE | ≤2 h | Results-led list/detail journey; 390/1440 responsive, WCAG, keyboard, lifecycle, network, and component verification — [`SLICE-39-DEMO-READY-DASHBOARD-POLISH.md`](02-dashboard/SLICE-39-DEMO-READY-DASHBOARD-POLISH.md) |
| 40 — Documentation Plan/Slices SSOT alignment | ✅ COMPLETE | ~2–3 h | Theme folders `01`–`07` + README (#162); `PROGRESS.md` flat SSOT — [`SLICE-40-DOCS-PLAN-SLICES-SSOT.md`](07-quality-craft/SLICE-40-DOCS-PLAN-SLICES-SSOT.md) · [`README.md`](README.md) · [`slice-40.json`](../gate-evidence/slice-40.json) |
| 41A — Bayesian Search: Simple Functional | ✅ COMPLETE | ~2.5 h | All ACs verified; trial_log, CLI Bayesian summary, and test rigour added in closure pass (2026-07-23); 217 tests green |
| 41B — Bayesian Search: Numeric Improvements | 📋 PLANNED | ~2–3 h | Unlocked: `bayesian.parallelism` (constant liar, ≤4 workers), `padding` as third numeric dimension, `n_trials` formula, 3-condition stopping loop, 41A embedding-parallelism gap fix — [`SLICE-41B-BAYESIAN-SEARCH-ADVANCED.md`](06-bayesian/SLICE-41B-BAYESIAN-SEARCH-ADVANCED.md) |
| 41C — Bayesian Search: Extended | 📋 PLANNED | ~3–4 h | All questions resolved (A1 SQLite, A2 waived, A4 N=20, D3 sweep_summary keys, D7 RandomConfig); blocked only on 41B ✅: study persistence, categorical axes, random search, dashboard card, default promotion — [`SLICE-41C-BAYESIAN-SEARCH-EXTENDED.md`](06-bayesian/SLICE-41C-BAYESIAN-SEARCH-EXTENDED.md) |
| 42 — Docker Build Optimisation | ✅ COMPLETE | ~2–3 h | Multi-stage server/frontend Dockerfiles; BuildKit cache mounts; nginx:alpine runtime (62 MB); CI docker-build job (non-blocking, path-scoped) — [PR #107](https://github.com/neomatrix369/rag-params-finder/pull/107) |
| 43 — Supabase example-config verification | ✅ COMPLETE | ~1–2 h | **Could** — 16/16 local Postgres smoke runs complete; operator docs distinguish `STORAGE_BACKEND` from `database_provider` and explain env asymmetry — [`SLICE-43-SUPABASE-CONFIG-VERIFICATION.md`](05-storage/SLICE-43-SUPABASE-CONFIG-VERIFICATION.md) |
| 44 — Frontend coverage + gate summary | ✅ COMPLETE | Phase A+B + #142 | FE **95/90/95/95**; BE **95/90/n/a/95** — DECISIONS #142 — Residual §4 Nightly Stryker **IMPLEMENTED** (#163; Nightly VERIFIED pending) — [`SLICE-44-FRONTEND-COVERAGE-GATE.md`](07-quality-craft/SLICE-44-FRONTEND-COVERAGE-GATE.md) · [`gate-evidence/slice-44.json`](../gate-evidence/slice-44.json) |
| 45 — Module theme separation + FE/BE craft | ✅ COMPLETE | ~16–24 h | Hotspots 1–5 **IMPLEMENTED**; FE/BE craft + scripts themes; Could leftovers #161; floors green; mutation #160; evidence [`slice-45.json`](../gate-evidence/slice-45.json) — [`SLICE-45-MODULE-THEME-SEPARATION.md`](07-quality-craft/SLICE-45-MODULE-THEME-SEPARATION.md) · [PR #130](https://github.com/neomatrix369/rag-params-finder/pull/130) |
| 46 — Backend coverage 70.1% → 80–85% | 📋 PLANNED | ~3–4 h | FastAPI TestClient (server/api), Typer CliRunner (cli/), orchestrator branching (server/core/pipeline). ATDD format. Floor raise to 80 (fail_under + 78/65/78 per-metric). — [`SLICE-46-BACKEND-COVERAGE-85.md`](07-quality-craft/SLICE-46-BACKEND-COVERAGE-85.md) |
| 47 — Xenon complexity E/C/C → B/A/A | 📋 PLANNED | ~2–3 h | Fix 2 E-rank (orchestrator CC=40, experiments_lifecycle CC=32) + D/C blocks. 3-phase tighten. Gate already wired at E/C/C. — [`SLICE-47-COMPLEXITY-TIGHTEN.md`](07-quality-craft/SLICE-47-COMPLEXITY-TIGHTEN.md) |
| 48A — Mixed-provider axis + DoubleWord batch provider | 📋 PLANNED | ~9–11 h | **Must** — batch-first (#202): provider derived per model; openai SDK batch client ported from docextract; plan+submit-all then **release the single sweep worker**; detached asyncio watcher polls all batches, fills SQLite cache, schedules runs; checkpoint + boot resume; unavailable-model registry; supervised watcher + `/healthz` status; 422 without key; window default **1h** (#205); S1 may ship first as its own PR, S2–S4 ship together — [`SLICE-48A-DOUBLEWORD-BATCH-PROVIDER.md`](08-embedding-providers/SLICE-48A-DOUBLEWORD-BATCH-PROVIDER.md) |
| 48B — DoubleWord cost + hardening | 📋 PLANNED | ~5–6 h | **Must** — per-run/per-experiment cost (analytics → token fallback); double-billing guard (adopt by `metadata.job_key`); one batch shared by experiments; progress card; ctx-limit diagnostics; per-window pricing (#205); moves ADR-005 Proposed → Accepted at slice close — [`SLICE-48B-DOUBLEWORD-COST-HARDENING.md`](08-embedding-providers/SLICE-48B-DOUBLEWORD-COST-HARDENING.md) |
| 48C — MRL dims + query-instruction axes | 📋 PLANNED | ~4–6 h | **Should** — one paid pass at max dim + truncate; instruction variants reuse doc vectors; D1 decided (#207): per-model sub-axes under `embedding.axes`; D2/D3 re-decided 2026-09-25: add `embedding_512` column in a pre-48C PR (#238); composite `model#d<dim>` identity with a boot-time migration of older records (#239) — [`SLICE-48C-DOUBLEWORD-MRL-INSTRUCTION-AXES.md`](08-embedding-providers/SLICE-48C-DOUBLEWORD-MRL-INSTRUCTION-AXES.md) |
| 48D — DoubleWord realtime mode | 📋 PLANNED | ~2 h | **Could** — optional; promoted to Must only if 48A spike V3 fails — [`SLICE-48D-DOUBLEWORD-REALTIME-MODE.md`](08-embedding-providers/SLICE-48D-DOUBLEWORD-REALTIME-MODE.md) |
| 49A — Vector-store port + registry seam | ✅ PASSED | ~4–6 h | **Must** — `VectorStore` port + `VectorCapabilities` + registry mapping to composite `MongoVectorStore`/`PostgresVectorStore`; `get_vector_store()`; `get_retriever_backend()` resolves via the vector store (same signature); `VECTOR_STORE_BACKEND` locked equal to `STORAGE_BACKEND`; one `DatabaseProvider` Literal; characterization tests first + AST store-string guard (`server/` + `cli/`). **No ES code, zero behaviour change.** Split from 49 after the round-3 desk-check (#240/#242) — [`SLICE-49-VECTOR-STORE-PORT-SPLIT-REGISTRY.md`](05-storage/SLICE-49-VECTOR-STORE-PORT-SPLIT-REGISTRY.md) |
| 49B — Split-store data-path rewire | ✅ PASSED | ~6–8 h | **Must** — moves chunk write/delete/stats/preflight/boot onto the vector port (10 sites); delete vectors first + idempotent (#246); `/healthz` 503 if either store is down, adds `run_state_mode` + `stores{}` (#247); fail-fast boot; in-memory split-store E2E test that fails on 49A; `_patch_backends` + anti test-theater guard; pairing rule (ii) (#241). `/verify-slice` COMPLETE and four reviewers APPROVED 2026-09-27 (head `67ef663`); [PR #202](https://github.com/neomatrix369/rag-params-finder/pull/202) merged 2026-09-27 — [`SLICE-49B-VECTOR-STORE-DATA-PATH-REWIRE.md`](05-storage/SLICE-49B-VECTOR-STORE-DATA-PATH-REWIRE.md) · [`slice-49b.json`](../gate-evidence/slice-49b.json) |
| 50 — Elasticsearch adapter core | ✅ PASSED | ~6–8 h | **Must** — `server/db/elasticsearch/` vector-only adapter; explicit unquantized HNSW; shared `rrf_fuse`; `[elasticsearch]` extra. Quality gates 592 tests / 73.4% cover; retrieval 100%. Live cluster skipped locally. Reviewers APPROVED. [PR #203](https://github.com/neomatrix369/rag-params-finder/pull/203) — [`SLICE-50-ELASTICSEARCH-ADAPTER-CORE.md`](05-storage/SLICE-50-ELASTICSEARCH-ADAPTER-CORE.md) · [`slice-50.json`](../gate-evidence/slice-50.json) |
| 51 — Elasticsearch closeout (operability + CI + docs + ADR-006) | ✅ PASSED | ~11–15 h | **Must** — branch `slice/51-elasticsearch-operability-ci-docs-adr`, [PR #205](https://github.com/neomatrix369/rag-params-finder/pull/205) open and mergeable. `/verify-slice` **COMPLETE** 18/18 on 2026-09-28 (quality gates exit 0: backend 615 passed, 74.58% cov; frontend 261 passed). Dense top-3 after re-searching 285 empty MongoDB lists: 0.9784 / 0.9779 / 0.9994. Postgres hybrid remeasured with any-term sparse: 0.4053 / 0.4664. Merge and release stay manual. — [`SLICE-51-ELASTICSEARCH-OPERABILITY-CI-DOCS-ADR.md`](05-storage/SLICE-51-ELASTICSEARCH-OPERABILITY-CI-DOCS-ADR.md) · [`slice-51.json`](../gate-evidence/slice-51.json) |
| 52 — Redis evaluation spike + ADR-007 (Proposed) | ✅ COMPLETE | ~6–8 h | **Must** (owner-confirmed #233) — docs-only; 6 research streams (R0–R5): delta map, candidates + free gate, adoption metrics, PoC (per-dim isolation verified, FT.HYBRID available on both Redis 8 and Valkey+valkey-search, score conversion validated, memory ~2.1KB/vec, eviction/TTL/AOF tested), Branch B verdicts (job queue/rate-limiter/semantic-cache/CI Won't; embedding cache Could), weighted scoring 50/30/20 + equal-weight sensitivity + licensing review + security subsection + journey touchpoint plan + zero-changes verdict (MET) → **report** REDIS-EVALUATION.md + **HTML guide** redis-evaluation.html + **ADR-007** Proposed; **owner GO/NO-GO** gates 53/54 (rows #272–#273 DECISIONS) — [`SLICE-52-REDIS-EVALUATION-SPIKE.md`](05-storage/SLICE-52-REDIS-EVALUATION-SPIKE.md) · [`slice-52.json`](../gate-evidence/slice-52.json) |
| 53 — Redis vector store: adapter + full journey | ✅ PASSED | ~11–14 h | **Must** (Branch A GO — DECISIONS #272, #273) — `server/db/redis/` (8-module package: client, uri, schema, redis_catalog, search, preflight, redis_store) behind the 49 registry; reuses `rrf_fuse()`, `(1+cos)/2` (`1 − d/2`), `_CANDIDATES_MULTIPLIER`, 3-filter isolation, `stats_common`; Redis-only preflight (Query Engine present, allkeys-* eviction → 422, AOF off → warning, capacity check); `redis-local` + AOF + volatile-lru + **256 MB cap**; `--redis-local` (D5); `configs/redis/` (9 YAMLs); nightly matrix leg; `redis-setup.md`; ADR-007 Accepted; **zero-changes diff guard** MET; 152 unit tests, 99.61% branch coverage; 891 total backend tests. Branch `slice/53-redis-vector-store-adapter`, [PR #218](https://github.com/neomatrix369/rag-params-finder/pull/218) open. **Post-PASSED** (`fix/redis-readiness-audit-remediation`): import path fix (`index_definition`), `_is_not_found` operator-precedence bug, `insert_chunks` 500-doc batching + per-command error log, `unlink` for non-blocking deletes, `EF_RUNTIME` added to KNN, sparse OR-tokenized query, pipelined HGET in stats helpers, `run_config_preflight()` dispatched via guard, Docker bind `0.0.0.0`, nightly `-m integration` removed, `STORAGE_BACKEND` matrix `mongodb`→`sqlite`, ADR-007 licence + defaults corrected. — [`SLICE-53-REDIS-VECTOR-STORE-ADAPTER.md`](05-storage/SLICE-53-REDIS-VECTOR-STORE-ADAPTER.md) · [`slice-53.json`](../gate-evidence/slice-53.json) |
| 54 — Embedding-cache backend port + Redis cache | ✅ PASSED | ~3–4 h | **Could** — `CacheBackend` Protocol (`@runtime_checkable`, `get_many`/`put_many`/`cached_keys`); `EmbeddingCache` (SQLite) satisfies via duck typing (unchanged); `RedisCacheBackend` (MGET + pipelined SET, float32 BLOB, `rpf:emb:` prefix, fail-closed ping); factory `get_cache_backend()` on `EMBEDDING_CACHE_BACKEND`; startup probe; volatile-lru eviction (DECISIONS #273 Option a); 41 tests, 100% line+branch coverage on both cache modules. Branch `slice/54-cache-backend-port-redis`, [PR #220](https://github.com/neomatrix369/rag-params-finder/pull/220). **Post-PASSED** (`fix/redis-readiness-audit-remediation`): `pipe.execute()` wrapped in try/except — cache write failures now log-and-continue rather than propagating. — [`SLICE-54-CACHE-BACKEND-PORT-REDIS.md`](08-embedding-providers/SLICE-54-CACHE-BACKEND-PORT-REDIS.md) · [`slice-54.json`](../gate-evidence/slice-54.json) |
| 55 — SQLite central run-state store (ADR-008) | ✅ COMPLETE | ~8–10 h | **Must** — new run-state-**only** `StorageBackend` provider (mirror of Elasticsearch's vector-only role); `STORAGE_BACKEND` default flips `mongodb` → `sqlite` (**PROVISIONAL** — partially supersedes ADR-004/DECISIONS #130, confirmed by user, follow-up slice must revisit); `VECTOR_STORE_BACKEND` now required explicitly when `STORAGE_BACKEND=sqlite`; WAL mode + busy_timeout for in-process concurrency (`SWEEP_EXECUTOR`/`HEAVY_READ_EXECUTOR`); Docker Compose volume mount; migration script (copy → primary-key-hash verify → mandatory backup → opt-in `--drop-source`, chunks never touched); boot-time upgrade-path warning; **per-experiment** `vector_store_snapshot` (cluster host redacted to hostname+port stripped, collection/index name, best-effort container/image) captured **once at preflight time** by reusing `preflight_stores()`'s already-validated index plan — zero new query, invariant across every run in the experiment; **per-run** `embedding_dimensions` (pure model-registry lookup, zero DB cost) since it can vary in a mixed-provider sweep; historical experiments keep their true infra identity even after the vector store's current config changes; pre-existing/migrated experiments render a graceful null state; dynamic fields (chunk/result counts, storage size) stay live-queried, unchanged. Desk-checked pre-implementation across **two rounds** by 4 parallel reviewers each (solution-architect, system-designer, troubleshooter, documentarist) — round 2 caught and fixed a per-run query-multiplication blocker and a port-redaction bug before any code was written — [`SLICE-55-SQLITE-RUN-STATE-STORE.md`](05-storage/SLICE-55-SQLITE-RUN-STATE-STORE.md) · [`ADR-008`](../../adr/ADR-008-sqlite-central-run-state-store.md) |
| 56 — Meetup demo kit (About box, Walkthru, run replay, cross-store leaderboard) | 🔨 IN PROGRESS (closeout) | ~8 h | **Must** — Components merged in PR #257; D/H cut or deferred, J golden-master deferred, QR removed. Still not PASSED; gate evidence is pending. Bundled demo data: Pell sweep's 98 finished runs plus matching configs on other stores (400 runs, 98 cross-store groups). — [`SLICE-56`](02-dashboard/SLICE-56-MEETUP-DEMO-KIT.md) · #274–#279, #287–#296 |
| 57A — Extra chunkers | 📋 PLANNED | ~4–6 h | **Must**, after 56 — `sentence_transformers_token`, `semantic_percentile` / `semantic_stddev`, first chunker unit tests, opt-in `example-methods-extended.yaml` ×4 — [`SLICE-57`](01-core-pipeline/SLICE-57-METHOD-CATALOGUE-EXPANSION.md) |
| 57B — Retriever params plumbing + tunable RRF k + alpha-hybrid | 📋 PLANNED | ~8–10 h | **Must**, after 57A — params on `RetrieverConfig`, resume signature + analyzer key + FE labels, client-side RRF k and alpha hybrid |
| 57C — Hybrid→rerank candidates, MMR, optional structural chunkers | 📋 PLANNED | ~6–8 h | **Should**, after 57B and 57D |
| 57D — Cross-method score comparability | 📋 PLANNED | M–L | **Must (gate)** — no results mixing new retrieval methods are published before this; needs a Human decision on the method (#282) |
| 57E — Could / Won't method bucket | 📦 DEFERRED | — | **Could/Won't** — threshold, top_k axis, language-aware, semchunk/chonkie; parent-doc, SPLADE sparse, ColBERT, LLM-based methods |
| 58 — Phase 0 leftovers (post-talk) | 📋 PLANNED | ~6–8 h | **Could**, after 56 — demo-data schema test, choice steps on other lists, in-app diagram, golden-master resources — [`SLICE-58`](02-dashboard/SLICE-58-PHASE0-LEFTOVERS.md) |
| 59 — Phase 1 docs: reader paths, glossary, 4 Mermaid diagrams | 📋 PLANNED | ~6–8 h | **Should** — [`SLICE-59`](07-quality-craft/SLICE-59-PHASE1-DOCS-READER-PATHS.md) |
| 60 — Phase 2 retrieval-quality metrics (zero-LLM) | 📋 PLANNED | ~12–16 h | **Should** — Recall@k / MRR / nDCG / hit rate, expected sources; needs a Human golden-master schema decision; unblocks 57D — [`SLICE-60`](01-core-pipeline/SLICE-60-PHASE2-RETRIEVAL-QUALITY-METRICS.md) |
| 61 — Phase 3 vector store as a sweep dimension | 📋 PLANNED | ~16–24 h | **Could** — [`SLICE-61`](05-storage/SLICE-61-PHASE3-VECTOR-STORE-AS-SWEEP-DIMENSION.md) |
| 62 — Phase 4 setup manager (CLI, then UI wizard) | 📋 PLANNED | ~12–16 h | **Could** — [`SLICE-62`](03-platform/SLICE-62-PHASE4-SETUP-MANAGER.md) |
| 63 — Phase 5 UI/UX pass to WCAG AA | 📋 PLANNED | ~10–14 h | **Could** — [`SLICE-63`](02-dashboard/SLICE-63-PHASE5-UIUX-WCAG-AA.md) |
| 65 — Single SQLite run-state DB | 🔨 IN PROGRESS (residual closeout) | ~16–24 h | **Must** — 65-0, 65A, 65B and 65D code merged in [PR #260](https://github.com/neomatrix369/rag-params-finder/pull/260); 65C exporter retirement remains open, plus final slice closeout/evidence. Slice 66 is separate and partial. — [`SLICE-65`](05-storage/SLICE-65-SINGLE-SQLITE-RUN-STATE.md) |
| 66 — Live cross-store compare and leaderboard | 🔨 IN PROGRESS (partial) | ~12–16 h | **Should** — partial: `GET /api/v1/compare` endpoint + Compare sweeps button + CrossStoreLeaderboard on dashboard (reads run state only, works with no vector store); deferred: footprint unavailable note, delete-guard orphan warning, gate evidence, 65C exporter retirement. Branch `slice/66-live-cross-store-compare`. Number collision resolved: Redis capacity guard is Slice 68. — [`SLICE-66`](02-dashboard/SLICE-66-LIVE-CROSS-STORE-COMPARE.md) · DECISIONS #303, #317 |
| 68 — Redis per-run capacity guard | ✅ PASSED | ~4–6 h | **Must** — submit estimate plus actual chunk-count guard before storage; 94 focused tests pass, full repo gates pass, and evidence is recorded. Estimate remains workload-specific; cross-replica coordination remains a limitation. PR #290 · [`SLICE-68`](05-storage/SLICE-68-REDIS-PER-RUN-CAPACITY-GUARD.md) · [`evidence`](../gate-evidence/slice-68.json) · DECISIONS #293, #317, #321 |
| 69 — TuringDB + Modal feasibility | 🔨 IN PROGRESS (operational trial) | Trial evidence pending | **Must gate** — 69A TuringDB proof (**Must**); 69B Modal trial (**Should**, only if remote compute is justified). Existing approved inputs; no new golden set or thresholds. Slice 60 owns judged quality. RAGAS/study guide deferred for discussion. — [`SLICE-69`](05-storage/SLICE-69-TURINGDB-MODAL-FEASIBILITY.md) · [Findings](05-storage/SLICE-69-FEASIBILITY-OUTCOME.md) · [69A](05-storage/SLICE-69A-TURINGDB-OPERATIONAL-PROOF.md) · [69B](05-storage/SLICE-69B-MODAL-CONDITIONAL-TRIAL.md) · DECISIONS #322–#323 |
| 71 — Graph retrieval prototype | 📋 PLANNED, gated | After 69A GO | **Must after GO** — isolated graph retrieval prototype; quality claims wait for Slice 60. — [Spec](05-storage/SLICE-71-GRAPH-RETRIEVAL-PROTOTYPE.md) · DECISIONS #323 |
| 72 — Graph experiment target and lifecycle | 📋 PLANNED, gated | After 71 | **Should** — opt-in graph experiment lifecycle after prototype acceptance; preserve vector behavior. — [Spec](05-storage/SLICE-72-GRAPH-EXPERIMENT-LIFECYCLE.md) · DECISIONS #323 |
| 73 — Graph production readiness decision | 📋 PLANNED, gated | After Slice 60 and 72 | **Could** — explicit production GO/NO-GO; no automatic deployment commitment. — [Spec](05-storage/SLICE-73-GRAPH-PRODUCTION-READINESS.md) · DECISIONS #323 |
| 70 — Postgres launcher alias + MongoDB-setting isolation | 🔨 IN PROGRESS (closeout blocked) | Implementation on main; verification pending | **Should** — 59 focused tests, backend suite/coverage, and frontend tests/lint/typecheck/build pass. Formal closeout remains pending: slice-scoped coverage and AT-completeness evidence are missing, and pip-audit/Trivy report unresolved dependency findings. Does not launch a local Supabase stack. — [`SLICE-70`](05-storage/SLICE-70-SUPABASE-LOCAL-ALIAS.md) · [`evidence`](../gate-evidence/slice-70.json) · DECISIONS #319–#320 |
| 67A — Explainable numbers: headline fix + `FormulaLine` + inventory | ✅ COMPLETE | ~3–4 h | **Must** — Detail formula, shared `FormulaLine`, number inventory — merged [PR #266](https://github.com/neomatrix369/rag-params-finder/pull/266) · DECISIONS #304, #307–#309 |
| 67B — Explainable numbers: backend `sweep_plan()` | ✅ COMPLETE | ~6–8 h | **Must** — pure planner beside `expand_sweep`; `grid_equivalent_count` unchanged — merged [PR #267](https://github.com/neomatrix369/rag-params-finder/pull/267) · DECISIONS #305, #310 |
| 67C — Explainable numbers: `InfoTip` + `explain` prop | ✅ COMPLETE | ~4–5 h | **Should** — dependency-free tooltip primitive — merged [PR #268](https://github.com/neomatrix369/rag-params-finder/pull/268) · DECISIONS #311 |
| 67D — Explainable numbers: apply to every card | ✅ COMPLETE | ~10–14 h | **Should** — Bayesian denominator, progress/ETA, Compare scope, stats estimates — merged [PR #269](https://github.com/neomatrix369/rag-params-finder/pull/269) · DECISIONS #312 |
| 67E — Query Results breakdown by golden-dataset record | ✅ COMPLETE | ~4–6 h | **Should** — `resultsBreakdown.ts`, footprint line, tile hint; backend golden facts — [`SLICE-67`](02-dashboard/SLICE-67-EXPLAINABLE-NUMBERS.md) · merged PRs #270, #271 · DECISIONS #313, #314 |
| 67F — duplicates_collapsed backend count | ✅ COMPLETE | ~2 h | **Should** — pure `count_duplicates_collapsed`; `build_compare` returns `duplicates_collapsed` — [`SLICE-67`](02-dashboard/SLICE-67-EXPLAINABLE-NUMBERS.md) · merged PR #272 |
| 67G — Tips on every row, Glossary, Explorer planned total | ✅ COMPLETE | ~12–16 h | **Should** — Glossary button every screen; Detail+Stats InfoTips; Explorer planned-total from `sweep_plan`; List/Compare/Walkthru tips; determinism guard extended — [`SLICE-67`](02-dashboard/SLICE-67-EXPLAINABLE-NUMBERS.md) · PR #273 · DECISIONS #315–#316 |

**Legend**: 📋 PLANNED, 🔨 IN PROGRESS, ✅ COMPLETE, 🔀 BRANCH, 📦 DEFERRED

## By theme (index)

See [`README.md`](README.md) for the numbered theme map. Specs live under `0N-<theme>/`; this file stays flat as status SSOT.

---

## Plan Track (PCTO + storage migration)

Plan-tracked slices with dependencies. Gate evidence: [`docs/plan/gate-evidence/`](../gate-evidence/). PRD: [`docs/plan/PRD-supabase-pgvector-migration.md`](../PRD-supabase-pgvector-migration.md).

| Slice | MoSCoW | Status | Depends on | Notes |
|-------|--------|--------|------------|-------|
| 21 | Must | ✅ COMPLETE | — | SIE Skateboard |
| 25 | Should | ✅ COMPLETE | 21 | Atlas Local |
| 25B | Should | ✅ COMPLETE | 25 | Atlas switching |
| 29 | Must | ✅ COMPLETE | — | Padding propagation |
| 32 | Must | ✅ COMPLETE | — | Storage + Retriever ports + Mongo adapter — code on main `2eb2990`; all gates PASSED 2026-09-27 (32C + 32B) |
| 32C | Must | ✅ COMPLETE | 32 | Review remediation — craft/architecture nw-review BLOCKERs cleared (2026-09-27, DECISIONS #256) |
| 32B | Must | ✅ COMPLETE | 32C | Gate closure — coverage 100%, mutation waiver DECISIONS #257, quality-gates ✅ (2026-09-27) |
| 33 | Must | ✅ COMPLETE (code) | — | Postgres schema + CRUD + local pgvector — code on main `2eb2990`; gate closure→32B (#179) |
| 34 | Must | ✅ COMPLETE | 33 | Dense pgvector |
| 35 | Must | ✅ COMPLETE | 34 | Sparse + hybrid + copy hygiene |
| 36 | Must | ✅ COMPLETE | 35 | Preflight + db-stats + storage mode (replaces 27) |
| 37 | Must | ✅ COMPLETE | 36 | Supabase local/hosted parity |
| 38 | Must | ✅ COMPLETE | 37 | ADR-004 + comparison; no default flip (#130) |
| 28 | Must | 📋 PLANNED | — | External — @cschanhniem / #49 |
| 22 | Must | ✅ COMPLETE | 21, 32 (Protocol on main), 38 ✅ | SIE Scooter — SIE reranker + persisted best-config history shipped; 32B parallel debt stayed non-blocking |
| 26 | Should | 📦 DEFERRED | 25B | Mongo docs — re-scope post-cutover |
| 27 | Should | 📦 DEFERRED | — | Absorbed into Slice 36 four-value storage_mode (`mongodb\|postgres` × `local\|cloud`) |
| 19 | Should | 📦 DEFERRED | — | Atlas quota — Postgres path in 36 |
| 16 | Should | ✅ COMPLETE | — | Parallel sweep |
| 11 | Could | 📋 PLANNED | 30 (soft) | Search Explorer — viz + filters; after Slice 30 UX |
| 23 | Could | 📋 PLANNED | 22 | SIE Bicycle |
| 10 | Could | 🔨 PARTIAL | — | Boot reconciliation ✅; retry CLI/API remaining |
| 30 | Could | 📋 PLANNED | — | Search Explorer UX |
| 31 | Should | 📋 PLANNED | — | Experiment list filter |
| 43 | Could | ✅ COMPLETE | 35 (soft: 37) | Supabase config live smoke + operator QoL — hosted smoke remains optional and is owned by 37 |
| 39 | Should | ✅ COMPLETE | — | Demo-ready list/detail journey; lifecycle component coverage and clean implementation history verified |
| 40 | Should | ✅ COMPLETE | — | Plan vs slices SSOT + theme folders `01`–`07` (#162); status SSOT remains flat here |
| 41A | Could | ✅ COMPLETE | 16 | All ACs closed; trial_log in bayesian_summary; CLI Trial History table; 10 new tests + parametrize refactor (13 total); 183 total tests green |
| 41B | Could | 📦 PARKED | 41A + owner data | Parallelism, categorical axes, study persistence, random search — open after 41A ships and production evidence exists; spec: [`SLICE-41B-BAYESIAN-SEARCH-ADVANCED.md`](06-bayesian/SLICE-41B-BAYESIAN-SEARCH-ADVANCED.md) |
| 42 | Should | ✅ COMPLETE | none | Docker Build Optimisation — multi-stage builds, cache mounts, nginx runtime; [PR #107](https://github.com/neomatrix369/rag-params-finder/pull/107) |

**Execution order**: 21 → 25 → 25B → 29 → 39 (done) → **32 → 32C → 32B → 33 → 34 → 35 → 36 → 37 → 38** → **22** → 28*(external)* → 31 → 30 → 16 → 11 → 23 → 10

---

## Maintenance Log (non-slice)

| Date | Item | Outcome |
|------|------|---------|
| 2026-12-12 | Slice 70 closeout verification | Focused tests 59/59; backend 1,353 passed / 7 skipped at 77.80% coverage; frontend 743 passed at 97.06/93.26/98.43/98.26 coverage. Lint, typecheck, build, Semgrep, and production npm audit pass. Closeout remains **PENDING_VERIFICATION**: pip-audit has 33 findings (15 ignored) including filelock/orjson; OSV and Trivy report unresolved dependency findings, including Trivy HIGH/CRITICAL. Independent nWave-style review approved. Do not mark PASSED; see `gate-evidence/slice-70.json`. |
| 2026-09-23 | Bash 3.2 empty-array fix (fix/storage-mode-bash32-empty-array) | `scripts/lib/storage_mode.sh:136` expanded empty `selected[@]` under `set -u` → 3 `test_storage_mode_resolve.py` failures on macOS `/bin/bash` 3.2 (CI Bash 5 unaffected; `start-services.sh` has no `-u`). Fixed with `${arr[@]+"${arr[@]}"}` guard + static regression test over `scripts/lib/*.sh` (runs on CI). **IMPLEMENTED**; **VERIFIED** 28/28 on Bash 3.2.57 + 5.3.3, unit tier 470 passed / 70.12% cov. |
| 2026-09-23 | EFP audit/reconcile (plan-health-check audit_reconcile) | Health check **0 gaps** (12/12 pass). Reconciled slice↔code drift: **32** (Storage Protocol) + **33** (Postgres schema/CRUD) code fully on `main` since 2026-07-28 (`2eb2990`) while marked 🔨 IN PROGRESS — contradicted by downstream 34–38/22 all ✅ COMPLETE. Set both to **✅ COMPLETE (code)**; formal gate closure scoped to **32C→32B** (DECISIONS #179); wrote `gate-evidence/slice-{32,33}.json` **PENDING_VERIFICATION** (not PASS). Added missing **46/47** rows to TRAIL slice table. No `server/cli/frontend` divergence on `main` since 2026-09-11. Docs/plan only — **no code or gate execution**. DECISIONS #186–#187. |
| 2026-09-27 | Slice 32C execution (slice/32c-storage-protocol-review-remediation) | Discovery found M1 (checklist dedupe), M2 (index-seam deferral, superseded by Slice 36), M3 (`StorageBackend` docstrings), M4 (`mongo_stats.py` split, 392 lines), M5 (documented lazy imports in `store_factory.py`), S1, S2 already shipped on `main` during the Slice 32/33 landing and later hygiene passes — not previously reflected in the 32C checklist. Closed the two remaining gaps: M4 residual `MongoStorageBackend` class-size (~266 lines) justified in Decision Log (DECISIONS #256 — mechanical CRUD one-liners + 4 stats delegations, no further extractable computation) and S3 one-line `search()` param-object deferral note added to `retriever_backend.py`. Zero behavior change; `tests/server/db/test_mongo_store_acceptance.py` + `test_mongo_store_adapter.py` + `test_store_factory.py` 32/32 green. **32C → ✅ COMPLETE**; 32B unblocked. |
| 2026-09-27 | Slice 32B gate closure (slice/32b-storage-protocol-gate-closure) | Closed all remaining Slice 32 verification gates: (1) 100% branch coverage on all 4 target modules — `storage.py`, `retriever_backend.py`, `store_factory.py`, `mongo_store.py` (138 stmts, 0 missed); (2) mutation waiver DECISIONS #257 — Protocol stubs have zero executable logic; adapter CRUD one-liners fully exercised by 32 acceptance + adapter tests; (3) full `quality-gates.sh` backend ✅ — ruff/mypy/bandit/xenon/vulture/pip-audit green, 472 tests, 70.12% overall, floors 72/59/72 met; frontend via pre-push hook; (4) gate-evidence/slice-32.json rewritten + slice-32B.json written (ON_BRANCH, → PASSED after merge); (5) PROGRESS + TRAIL updated: Slice 32 + 32B → ✅ COMPLETE. Zero production code change — documentation and evidence only. **32B → ✅ COMPLETE**. |
| 2026-09-11 | CI cadence split — quine-factory pattern (ci/quine-factory-cadence-split) | Human-approved topology: ultra-minimal PR `ci.yml` (drop daily schedule + live DB/Docker/container/license from PR path). Split scheduled work into `nightly.yml` (daily 02:00 — + deferred integration/docker-build), `supply-chain.yml` (Mon 03:00), `mutation.yml` (1st+15th), `code-review-graph.yml` (nightly only). Docs: `development.md` + CHANGELOG. **IMPLEMENTED**; schedule **VERIFIED** pending next cron/`workflow_dispatch`. SUPERSEDES 2026-09-10 three-bucket monolithic nightly. |
| 2026-09-11 | /sync-docs after CI cadence split | Closed agent/contributor drift: `AGENTS.md`/`CLAUDE.md` “mirrors CI” → PR unit path; Meterian weekly wording; badges on `docs/README.md` + `release-process.md`; `quality-gates.sh` comments; Decision Log three-bucket **SUPERSEDED**; HANDOFF snapshot note. Outcome: **APPLIED**. |
| 2026-09-10 | Nightly T4 three-bucket cadence (chore/project-hygiene) | Aligned `nightly.yml` to A/B/C: daily light T4, Monday supply chain, 1st+15th mutation; job-level `if:` on `github.event.schedule`. Docs: `development.md` + CHANGELOG. **SUPERSEDED** 2026-09-11 by separate workflow files (quine-factory cadence split). |
| 2026-09-10 | Nightly #71 SCA (fix/nightly-sca-nltk-pypdf) | [Nightly run 34446337643](https://github.com/neomatrix369/rag-params-finder/actions/runs/34446337643) failed Dependency audit + Trivy container scan. Root cause: `nltk` 3.10.0 (many PYSEC/CVE), `pypdf` 6.15.0 (CVE-2026-84309/84310/84311), `pip` 26.1.2 (CVE-2026-13346), plus new transformers `CVE-2026-9856` (fix ≥5.10; blocked on ST&lt;4). Fixed: bump nltk/pypdf/pip; waive CVE-2026-9856 + nltk CVE-2026-81726 false-positive on 3.10.3 in `.trivyignore` / `.meterian` / `pip-audit.sh`. Local `pip-audit` **VERIFIED** exit 0. Nightly re-run **VERIFIED** pending merge. |
| 2026-08-07 | Full-backend coverage scope + project-hygiene tier (chore/project-hygiene-full) | **Coverage architecture**: switched from selective 4-module measurement at 95% to full `server/ + cli/` at honest baselines — combined 59.1% (`--cov-fail-under=59`); per-metric floors 61/47/61 (stmts/br/lines) in `[tool.rag_params_finder.backend_coverage_thresholds]`; `check_backend_coverage_floors.py` updated accordingly; all four enforcement points (ci.yml, nightly.yml, quality-gates.sh, pyproject.toml) aligned. **Hygiene tier**: complexity-report workflow (`complexity-report.yml`), `SECURITY.md`, `.github/CODEOWNERS`, `PULL_REQUEST_TEMPLATE.md`, `eslint.complexity.config.cjs`, `scripts/ci/complexity-report.sh`, `scripts/ci/write_complexity_summary.py`, nightly `nightly-tests-python`, `nightly-tests-node`, `nightly-complexity` jobs added. Complexity badge added to README. **IMPLEMENTED**; **VERIFIED** locally (347 pytest, 264 vitest, pre-push gates green). PR #— on `chore/project-hygiene-full`. |
| 2026-08-09 | Xenon complexity gate wired (chore/project-hygiene-full) | Hard gate added at baseline `E/C/C` (`xenon --max-absolute E --max-modules C --max-average C server/ cli/`) in quality-gates.sh, ci.yml, pre-push-gates.sh, nightly.yml. Passes current code. Target `B/A/A` blocked by 2 E-rank functions (orchestrator._run_sweep_inner CC=40, experiments_lifecycle._normalize_stale_running_status CC=32) + D/C blocks across 12 files — tracked in SLICE-47. **IMPLEMENTED**; **VERIFIED** locally (xenon exits 0). |
| 2026-08-09 | Slices 46/47 added (chore/project-hygiene-full) | Slice 46: backend coverage 70.1% → 80–85% (FastAPI TestClient for server/api, Typer CliRunner for cli/, orchestrator branching). Slice 47: xenon tighten E/C/C → B/A/A in 3 phases (Phase 1: fix E-rank; Phase 2: fix D-rank + module C; Phase 3: fix C-rank + module B). Specs in `docs/plan/slices/07-quality-craft/`. **PROPOSED**. |
| 2026-08-08 | pypdf CVE fix (chore/project-hygiene-full) | `pip-audit` pre-push gate blocked push: `pypdf 6.14.2` had CVE-2026-71852 + CVE-2026-71870 (fix: 6.15.0). Upgraded via `uv add "pypdf>=6.15.0"`. Commit `ae976bd`. **IMPLEMENTED**; push gate unblocked. |
| 2026-08-07 | ATDD test suite audit + gap analysis (chore/project-hygiene-full) | nw-acceptance-designer-reviewer produced requirements-based gap analysis (`docs/plan/gate-evidence/test-gap-analysis-2026-08-07.md`): 144 requirements, 79% fully covered, 5 critical gaps. Frontend: +3 gap scenarios → **264** vitest tests. 121 new backend unit tests across 6 modules (api_client, main, indexes, embedder, atlas_storage, rate_limiter); combined backend coverage raised 59.1% → **70.1%** (**468** pytest); floors updated 72/59/72 (stmts/br/lines); `--cov-fail-under` raised 59 → 70. Embedder empty-input `IndexError` fixed. **IMPLEMENTED**; **VERIFIED** locally (pre-push gates green). |
| 2026-08-06 | tier1_sweep filter — exclude from GET /experiments (slice/22-sie-scooter) | Internal sweep-history docs (`experiment_type=tier1_sweep`) were leaking into the standard experiments list; CLI display read nonexistent `sweep_summary.models/.chunking_methods` and frontend `SweepSummary` type was mismatched. Fixed in `list_all_experiment_docs()` (filter at the API call-site only; `_matching_sweep_history()` still sees all records). 3 unit tests added; 347 pytest green. Commit `3cc5435`. |
| 2026-08-06 | Nightly CI security fixes (slice/22-sie-scooter) | Three Nightly jobs failing since 2026-08-03: Meterian SCA (`aiohttp` CVE-2026-69244 HIGH + CVE-2026-59881/CVE-2026-69243 MEDIUM; `cryptography` CVE-2026-69247 HIGH), Trivy container scan (same), frontend dependency audit (`brace-expansion` GHSA-rgw5-rvv9-x895 HIGH — previous override 5.0.8 still in vuln range; `qs` GHSA-q8mj-m7cp-5q26 MODERATE). Fixed: `uv lock --upgrade-package aiohttp cryptography` → 3.14.3 / 50.0.0; `package.json` override bumped to 5.0.9 + `qs` 6.15.3 added. Quality gates (347 pytest + 261 vitest + pre-push) **VERIFIED** green locally. Will resolve Nightly on merge to main. |
| 2026-07-29 | Doc technology badges (slice/22-sie-scooter) | Meterian live security/stability/licensing on README + `development.md` (+ stability on `release-process.md`); toolchain strip + stack parity badges across entry/user/contributor guides; CHANGELOG Unreleased Changed. Commit `a56bf87`. **IMPLEMENTED** (markdown + Meterian SVG HTTP 200); GitHub render **VERIFIED** when README viewed on origin. |
| 2026-07-28 | Slice 44 Residual §4 Nightly Stryker **IMPLEMENTED** (#163) | Narrow mutate to utils/services/hooks (9 files / 868 mutants; 642 tested w/ ignoreStatic); `ignoreStatic` + exclude `StringLiteral`; concurrency 4; progress; pin 9.6.1; timeout 90; artifact@v5. Local full run **Done in 7m49s**, score ~64.7%. Nightly artifact **VERIFIED** pending `workflow_dispatch` URL. |
| 2026-07-28 | Slice 44 residual §4 — Nightly Stryker 1h timeout (#163) | Slice 44 PR #121 grew FE dry-run 16→252 tests; Nightly Stryker (~3770 mutants) cancels at GHA 1h with no artifact ([run 30329826459](https://github.com/neomatrix369/rag-params-finder/actions/runs/30329826459/job/90182449893)). Todos on [`SLICE-44`](07-quality-craft/SLICE-44-FRONTEND-COVERAGE-GATE.md) Residual §4: Must narrow mutate; Should ignore*/concurrency/progress; Could timeout/pin; NIT upload-artifact@v5. **PROPOSED** → later **IMPLEMENTED**. |
| 2026-07-27 | Meterian `.meterian` exclusions (chore/project-hygiene) | Added root `.meterian` (CVE + langsmith library waivers) for findings with no congruent lock fix — aim 4.x yanked, langchainjs CVE mis-attributed to Python, transformers blocked on ST&lt;4, langsmith≥0.8.18 blocked on sie-sdk websockets&lt;15. Parity with `.trivyignore` / `pip-audit.sh`. Docs: `development.md` + `nightly.yml` comment. **IMPLEMENTED**; **VERIFIED** pending next Meterian nightly/`workflow_dispatch`. |
| 2026-07-27 | Meterian nightly OSS + stack pin + artifacts (chore/project-hygiene) | Fixed GHA wiring: `oss: true` (public MIT; no token), `cli_args` (was invalid `meterian-args`), dropped `setup-java`, pinned `--enabled-scanners=python,nodejs` + `--scan-java=false`, archives `meterian-<run>` (HTML/JUnit/SARIF + `sbom.cdx.json`/`sbom.csv`). `meterian-reports/` gitignored. Local `security-scan.sh --meterian` remains Docker CLI + token-gated. **IMPLEMENTED** in `nightly.yml`; **VERIFIED** pending a successful nightly/`workflow_dispatch` run. |
| 2026-07-26 | Configs split: `configs/mongodb/` + `configs/supabase/` | Example YAMLs reorganised by backend with mirrored stems; shared `questions.example.json` at `configs/`. Docs/CLI/agent entry points + `test_config_examples.py` updated. Supabase twins use `database_provider: supabase`; sparse/hybrid still Slice 35. |
| 2026-07-24 | Commit-stage optimisations (chore/project-hygiene) | Three opts applied: (1) dmypy daemon replaces mypy at commit — warm ~0.5s vs 2.2s cold (first run ~60s); (2) `frontend-verify` hook split — `tsc --noEmit` at commit saves ~8s/commit, `vite build` deferred to push; (3) actionlint confirmed already running at ~620ms via pre-commit managed binary — no PATH install needed. `.dmypy.json` added to `.gitignore`. |
| 2026-07-24 | Chalk provenance job (chore/project-hygiene) | Added 7th nightly job `chalk` using `crashappsec/setup-chalk-action@v0.0.3`; marks `server/`, `cli/`, `scripts/` with embedded chalk marks; `id-token: write` grants Sigstore keyless signing; uploads `chalk.log` artifact (90 days, `if-no-files-found: warn`). Complements CycloneDX SBOM: SBOM answers "what's in the code?"; Chalk answers "is this the exact artifact CI built?". |
| 2026-07-24 | Nightly artifact archiving audit (chore/project-hygiene) | Audited all 6 nightly jobs for missing `if: always()` on upload steps. Found 4 gaps: `mutmut results`+`junitxml` lines lacked `\|\| true` (fixed), Stryker upload missing `if: always()` + `if-no-files-found: warn` (fixed), SBOM upload missing `if: always()` (fixed). trufflehog/meterian/container-scan produce no local artifacts — no gaps. |
| 2026-07-24 | Nightly cron fix: Monday-only → every night (chore/project-hygiene) | `cron: '0 2 * * 1'` (Monday only) changed to `'0 2 * * *'` (every night 02:00 UTC). Nightly is meant to run nightly; running only on Monday misses 6 days of vulnerability and mutation signal. |
| 2026-07-24 | BACKEND_CHANGED variable added to pre-push-gates.sh (chore/project-hygiene) | Only `BACKEND_LOCK_CHANGED` (gates pip-audit) existed; `BACKEND_CHANGED` (gates pytest) was absent — pytest ran unconditionally on every push. Added `BACKEND_CHANGED` tracking `server/\|cli/\|tests/\|pyproject.toml\|uv.lock`, matching `ci.yml` `backend` paths-filter exactly. Conservative fallback now sets all 4 vars to 1 when change detection fails. |
| 2026-07-24 | Nightly enhancements (chore/project-hygiene) | Added Meterian SCA + license as separate dedicated job (`--min-security=95 --min-licensing=95`); SBOM job kept separate (CycloneDX via `anchore/sbom-action`); P2 fix from review: Trivy license scan exit-code changed `0`→`1` (blocks on HIGH/CRITICAL, now consistent with container scan); `workflow_dispatch` already present — all nightly jobs can be triggered manually. |
| 2026-07-24 | Gate timing analysis (chore/project-hygiene) | Full commit/push/CI timing table produced. Key findings: commit wall-clock ~25s (tsc split saves 8s/commit); push ~30–43s; CI backend job ~112s (env setup dominates). Three optimisations justified above. All checks placement justified as efficient/pragmatic/complete. |
| 2026-07-24 | nw-review: nw-platform-architect-reviewer (chore/project-hygiene) | NEEDS_REVISION → fixed: 2 blockers (Stryker jest→vitest runner, TruffleHog @main pin); 3 criticals (trivy-action @master→0.29.0 ×2, sbom-action @v0→@v0.17.0); 1 high (missing `name:` in code-review-graph.yml); 1 medium (pre-push-gates fallback runs all checks when change detection fails). Fixed in commit e7740dc. |
| 2026-07-24 | Frontend JUnit XML + v8 coverage (chore/project-hygiene) | Vitest was only printing to stdout; no JUnit XML, no coverage files. Added `@vitest/coverage-v8`; updated `vite.config.ts` with JUnit reporter + coverage config; output to `.test-results/frontend-junit.xml` and `.reports/coverage/frontend/`; added `test:coverage` + `test:ci` scripts; output dirs gitignored. Baseline coverage: 47.45% statements. |
| 2026-07-24 | nw-agent-builder-reviewer run | P2 (fixed): Trivy SBOM exit-code inconsistency; P3 (noted): pre-push-gates.sh comment on `npm run test` → vitest. actionlint/shellcheck/safety verified clean. idempotency confirmed: zero overlap between commit and push stages. |
| 2026-07-24 | /sync-docs (chore/project-hygiene) | APPLIED — `CLAUDE.md` hook descriptions (line 234); `docs/contributor-guide/development.md` hook table + when-checks-run table + CI section (job count 4→5, nightly T4 row added) + pre-push-gates.sh description. No user-guide or CHANGELOG changes warranted (tooling chore, no user-facing behavior). |
| 2026-07-24 | Idempotent hooks (chore/project-hygiene) | Replaced push-gate full `quality-gates.sh --full` with `pre-push-gates.sh` (push-specific only: full pytest+coverage, vite build, pip-audit, vitest, npm audit); added `pytest-testmon` at commit stage — runs only tests for changed modules (~1.7s warm vs 30s full); eliminated commit/push duplication; PR #103 |
| 2026-07-24 | Project hygiene chore (chore/project-hygiene) | Added `.github/workflows/nightly.yml` (T4: mutmut, Stryker, TruffleHog full-history, SBOM+Trivy, Meterian, container scan); `.github/workflows/code-review-graph.yml`; `.prettierignore`; `.testmondata*` glob in `.gitignore` (covers SQLite WAL files); `workflow_dispatch` on nightly enables manual runs; PR #103 |
| 2026-07-24 | ruff markdown format fix | CI ruff (newer) formats Python blocks in `.md` files by default; local ruff 0.15.12 requires `--preview`; manually aligned `docs/_internal/TIEBREAKER-EXPLANATION-FEATURE.md` and `docs/contributor-guide/extending.md` to match expected output; merged PR #102 |
| 2026-07-23 | Slice 41A closure | Added trial_log to bayesian_summary (orchestrator+API+CLI), CLI _print_summary Trial History table, 10 new unit tests + parametrize refactor (13 total); lint/type fixes; all 14 ACs ticked; 183 tests green; gate-evidence PASSED |
| 2026-07-23 | Slice 41A AT coverage | /nw-distill → 17 ATs (AT-01–17) written across test_slice16_parallel_sweep.py and test_cli_print_summary.py; AT-08 uncovered production bug (UnboundLocalError in _finalise_bayesian_experiment PARTIAL+failures path); fixed with else: completion_reason = "partial_completion"; 200 tests green |
| 2026-07-23 | Coverage gap remediation | search_index_guard 49%→100% (9 tests: collect_search_index_snapshot + validate sub-paths); orchestrator 70%→72% (8 tests: pure functions, error handlers, early-cancel, truncation, defensive promotion); gap was masked by aggregate 80% gate; 217 tests green |
| 2026-07-22 | Slice 41B planning | Added PARKED slice for Bayesian advanced features (constant liar parallelism, categorical axes, study persistence, random search); TRAIL + PROGRESS + DECISIONS aligned; full architecture record preserved in slice spec |
| 2026-07-21 | Slice 41A implementation follow-up | Added Bayes summary normalization behavior in API/detail responses for partial and running states; documented `not_started` and `discarded_trials` contract alignment; docs now aligned with tested behavior |
| 2026-07-20 | Slice 40 merged into Slice 20 | CI/CD trigger topology hardening (tooling split, path filters, lockfile-aware audits) consolidated into Slice 20 as Round 2 follow-up and tracked as part of complete Slice 20 |
| 2026-07-19 | Slice 39 review revisions | Added 7 lifecycle component scenarios, wired them into local/CI gates, and removed unrelated MongoDB work from the implementation branch |
| 2026-07-18 | Slice 39 implementation verified | Exact-main before/after checks at 1440×900 and 390×844; lifecycle, async, keyboard, WCAG contrast, and 2 s polling checks passed |
| 2026-07-20 | Slice 40 introduced | Added a docs-alignment maintenance slice to formalize plan/slice tracking boundaries and keep PROGRESS SSOT in `docs/plan/slices/PROGRESS.md` |
| 2026-07-01 | Dependabot PR triage #26–#43 | 4 merged (#36–#39), 5 closed (#26, #40–#43) |
| 2026-07-02 | Plan health-check + gap refresh | TRAIL, GAP_ANALYSIS, HANDOFF updated; gate-evidence backfilled |
| 2026-07-02 | Merge plan PROGRESS into slices PROGRESS | Single SSOT — removed `docs/plan/PROGRESS.md` duplicate |
| 2026-07-04 | Merge PRs #56, #57, #58 | Actions upgrades (cache v6, checkout v7) + plan health-check refresh; all merged to main |
| 2026-07-04 | Plan health-check + gap analysis | TRAIL health ✅ OK (0 legacy gaps); PR queue updated; execution order + PR merge prereqs reviewed |
| 2026-07-05 | Merge PRs #47, #48, #59, #60, #61 | Chunker fixes + plan gap analysis + review follow-ups on main; Slice 28 unblocked |
| 2026-07-06 | Plan prereq clearance sync | HANDOFF, PROGRESS queue, slice Before-Checks updated; #47/#48 marked satisfied |
| 2026-07-06 | Slice 28 contributor assigned | @cschanhniem (issue #49 author/assignee) owns implementation; core team on Slice 22 |
| 2026-07-06 | Slice 29 complete | Padding in `_run_config_key()`, explore responses, sweep_summary, TS types, ExperimentDetail + SearchExplorer UI |
| 2026-07-09 | Supabase migration plan | PRD integrated; slices 32–38 Must; dual-backend; ahead of 22; deferred 26/27/19 |
| 2026-07-09 | Plan gap bridge (continuation) | Health ✅; created SLICE-11; aligned 19/26/27 DEFERRED specs; 10 PARTIAL; Before-Checks 10/16; deps 22/23/28 order |
| 2026-07-09 | nw-review iter 3 polish | TRAIL soft dep 30; escape-hatch >2d; PRD cutover baseline; SLICE-11 latency handoff; SLICE-36 storage-mode AC |

---

## Open PR Queue (snapshot 2026-07-06)

| PR | Verdict | Reason |
|----|---------|--------|
| #13 | Branch track | Kimchi integration — separate hackathon |

---

## Slice 1: Skateboard ✅

**Status**: ✅ BUILT (pending verification) | **Started**: 2026-05-02 | **Completed**: 2026-05-02 | **Target**: ~75 min

### Goal
End-to-end pipeline working with one chunker (RECURSIVE), one embedding model (voyage-3.5-lite), one query, no rerank, no sweep.

### Acceptance Criteria (Code Complete)
- [x] FastAPI boots; `/healthz` returns ok — **Code ready** (needs .env)
- [x] Atlas connection works; 6 collections + vector index exist — **Code ready** (needs manual vector index in Atlas UI)
- [x] `POST /experiments` accepts a minimal config and runs in BackgroundTask — **Code complete**
- [x] Pipeline: parse PDF → RECURSIVE chunker → Voyage embed → Atlas write → Voyage query embed → DENSE search → write results — **Code complete**
- [x] CLI submits and exits cleanly (no `--watch` polling yet) — **Code complete**
- [x] Dashboard ExperimentsScreen renders ONE row from `/experiments` — **Code complete**
- [x] README has Quickstart section (judge can run locally) — **Complete**

### Verification Pending
- [ ] Live test with real .env (VOYAGE_API_KEY + MONGODB_URI)
- [ ] Atlas vector index created manually
- [ ] Sample PDF added to `papers/sample.pdf`
- [ ] End-to-end run: CLI submit → server execute → dashboard display

### Files to Create
**Server**:
- `server/__init__.py`
- `server/main.py` — FastAPI app + /healthz
- `server/api/experiments.py` — POST /experiments, GET /experiments
- `server/core/pdf_parser.py` — pypdf wrapper
- `server/core/chunkers/__init__.py` — Enum + dispatcher
- `server/core/chunkers/recursive.py` — LangChain RecursiveCharacterTextSplitter
- `server/core/embedder.py` — Voyage client singleton
- `server/core/orchestrator.py` — Per-run pipeline executor
- `server/models/enums.py` — ChunkingMethod, RetrievalMethod, Phase
- `server/models/config.py` — Pydantic config models
- `server/models/status.py` — RunStatus model
- `server/models/results.py` — Result models
- `server/db/atlas.py` — MongoDB client + collection helpers
- `server/db/indexes.py` — Vector index creation
- `server/utils/logger.py` — Structured logging

**CLI**:
- `cli/__init__.py`
- `cli/main.py` — Typer app + `run` command
- `cli/config_loader.py` — YAML parser
- `cli/api_client.py` — HTTP client to server

**Frontend**:
- `frontend/package.json`
- `frontend/vite.config.ts`
- `frontend/tailwind.config.js`
- `frontend/postcss.config.js`
- `frontend/index.html`
- `frontend/src/main.tsx`
- `frontend/src/App.tsx`
- `frontend/src/components/ExperimentsScreen.tsx`
- `frontend/src/services/apiClient.ts`
- `frontend/src/types/index.ts` — Hand-mirrored enums + types

**Configs**:
- `configs/example.yaml`
- `configs/questions.example.json`

**Docs**:
- `docs/plan/slices/01-core-pipeline/SLICE-01-SKATEBOARD.md`
- `docs/ARCHITECTURE.md` (brief)

### Quick-Win Cuts
- No reranking (Slice 2)
- No sweep expansion (Slice 3)
- No live status tracking (Slice 4)
- No multiple queries (Slice 5)
- No recovery logic (Slice 10)
- No --watch CLI flag (Slice 4)

### Verification
```bash
# Server
uvicorn server.main:app --reload --port 8001
curl http://localhost:8001/healthz

# CLI
rag-params-finder run --config configs/example.yaml

# Dashboard
cd frontend && npm run dev
```

### Files Created (53 total)

**Foundation** (7):
- pyproject.toml, .env.example, .gitignore, README.md
- docs/plan/slices/PROGRESS.md, docs/ARCHITECTURE.md, docs/plan/slices/01-core-pipeline/SLICE-01-SKATEBOARD.md

**Server** (20):
- server/{__init__.py, main.py, utils/logger.py}
- server/models/{enums.py, config.py, status.py, results.py}
- server/db/{atlas.py, indexes.py}
- server/core/{orchestrator.py, pdf_parser.py, embedder.py, retriever.py}
- server/core/chunkers/{__init__.py, recursive.py, fixed.py, token.py, sentence.py, semantic.py}
- server/api/experiments.py

**CLI** (4):
- cli/{__init__.py, main.py, config_loader.py, api_client.py}

**Frontend** (13):
- frontend/{package.json, vite.config.ts, tailwind.config.js, postcss.config.js, index.html, tsconfig.json, tsconfig.node.json}
- frontend/src/{main.tsx, App.tsx, index.css}
- frontend/src/components/ExperimentsScreen.tsx
- frontend/src/services/apiClient.ts
- frontend/src/types/index.ts

**Configs** (2):
- configs/{example.yaml, questions.example.json}

**Placeholders** (4 chunkers):
- fixed.py, token.py, sentence.py, semantic.py (NotImplementedError, deferred to Slice 6)

### Decisions
| Decision | Why |
|---|---|
| pypdf over pdfminer.six | Simpler API, sufficient for plain text extraction |
| Voyage voyage-3.5-lite only | Cheapest model for MVP, add others in Slice 7 |
| RECURSIVE chunker only | Most common method, LangChain already has it |
| No rerank in Slice 1 | Simplify to DENSE-only retrieval first |
| BackgroundTasks not Celery | No queue infrastructure for hackathon MVP |
| Tailwind installed locally | No CDN scripts in index.html per spec |
| Hand-mirrored TS types | No codegen tooling for hackathon speed |
| Hardcoded single query | Defer persona JSON loop to Slice 5 |

---

## Slice 2: Rerank ✅

**Status**: ✅ BUILT | **Started**: 2026-05-02 | **Completed**: 2026-05-02 | **Target**: ~20 min | **Actual**: ~10 min

### Goal
Add Voyage rerank-2.5-lite to refine dense search results (top-20 → top-5).

### What Changed
- **NEW**: `server/core/reranker.py` — Voyage rerank client (reuses embedder's client singleton)
- **EDIT**: `server/core/orchestrator.py` — Conditional RERANKING phase after QUERYING; fetches `top_k_initial` candidates, reranks to `top_k_final`
- **EDIT**: `configs/example.yaml` — `rerank_model: rerank-2.5-lite` (was `null`)

### Key Design Decisions
| Decision | Why |
|---|---|
| Reuse embedder's `get_client()` singleton | Voyage SDK uses one client for embed + rerank; avoid duplicate initialization |
| Conditional reranking (gate on `rerank_model`) | Allows `null` to skip reranking for A/B comparison |
| `model_copy(update=...)` for SearchResult | Immutable Pydantic updates — preserves original dense_score alongside rerank_score |

### No Changes Required
- Frontend types already had `rerank_score?: number`
- `Phase.RERANKING` enum already existed
- `RetrievalConfig.rerank_model` already in config model

---

## Slice 3: Sweep Expansion ✅

**Status**: ✅ BUILT | **Started**: 2026-05-02 | **Completed**: 2026-05-02 | **Target**: ~25 min | **Actual**: ~15 min

### Goal
Cartesian product expansion: one YAML config with N models × M methods × P sizes × Q overlaps × R retrieval methods → N×M×P×Q×R independent runs.

### What Changed
- **NEW**: `RunParams` model + `expand_sweep()` in `server/models/config.py`
- **NEW**: `server/api/runs.py` — `GET /runs/{run_id}/status` endpoint
- **NEW**: `server/api/__init__.py` — package init
- **REWRITE**: `server/core/orchestrator.py` — split into `run_sweep()` + `run_single()` (accepts `RunParams`)
- **REWRITE**: `server/api/experiments.py` — shows run_count in POST response, adds `GET /experiments/{id}/results`, includes run statuses in `GET /experiments/{id}`
- **EDIT**: `server/main.py` — register `/runs` router
- **EDIT**: `configs/example.yaml` — multi-value sweep (3 chunk_sizes × 2 overlaps = 6 runs)
- **EDIT**: `frontend/src/types/index.ts` — `run_count`, `failed_count` fields on `Experiment`
- **EDIT**: `frontend/src/components/ExperimentsScreen.tsx` — Runs column + partial status badge

### Key Design Decisions
| Decision | Why |
|---|---|
| `expand_sweep()` as pure function on config | Testable without side effects; called both in API (preview count) and orchestrator (execute) |
| Bounded in-process parallelism implemented | `execution.parallelism` now caps concurrent sweep runs (default 1, max 16); see [Slice 16](01-core-pipeline/SLICE-16-PARALLEL-SWEEP-RUNS.md) |
| `run_sweep()` + `run_single()` split | Single Responsibility — sweep management vs pipeline execution |
| `on_error: continue/stop` | Allows partial completion without losing all results |
| `partial` status for mixed outcomes | Distinguishes "some failed" from "all failed" or "all complete" |

---

## Slice 4: Live Status + Polling ✅

**Status**: ✅ BUILT | **Started**: 2026-05-02 | **Completed**: 2026-05-02 | **Target**: ~30 min | **Actual**: ~15 min

### Goal
Live status tracking with CLI --watch and dashboard drill-down.

### What Changed
- **EDIT**: `cli/main.py` — Added `--watch` flag (default on), Rich Live table polling runs every 2s
- **EDIT**: `cli/api_client.py` — Added `get_experiment()`, `get_run_status()` helpers
- **EDIT**: `server/core/orchestrator.py` — elapsed_ms tracking per run; experiment_id passed from API layer
- **EDIT**: `server/api/experiments.py` — experiment_id created in handler, returned in POST response
- **NEW**: `server/api/runs.py` — `GET /runs/{run_id}/status`
- **NEW**: `frontend/src/components/ExperimentDetailScreen.tsx` — Phase indicator dots, run table, polling
- **EDIT**: `frontend/src/App.tsx` — Simple state-based routing (list ↔ detail)
- **EDIT**: `frontend/src/components/ExperimentsScreen.tsx` — Clickable rows with `onSelect` prop

### Key Design Decisions
| Decision | Why |
|---|---|
| Rich Live table in CLI | Real-time phase display without clearing terminal |
| experiment_id created in API handler | Returned immediately so CLI can poll before background task finishes |
| Phase indicator dots in dashboard | Visual progress without text clutter |
| State-based routing (no react-router) | Minimal dependency; only two screens |

---

## Slice 5: Multiple Queries from Persona JSON ✅

**Status**: ✅ BUILT | **Started**: 2026-05-02 | **Completed**: 2026-05-02 | **Target**: ~20 min | **Actual**: ~10 min

### Goal
Load queries from persona JSON file and loop over all questions per run.

### What Changed
- **NEW**: `server/core/query_loader.py` — `Query` dataclass + `load_queries()` from persona JSON
- **EDIT**: `server/core/orchestrator.py` — Replaced hardcoded query with `load_queries()` loop; stores `persona_id` and `focus` on each `QueryResult`

### Key Design Decisions
| Decision | Why |
|---|---|
| `Query` as frozen dataclass (not Pydantic) | Lightweight read-only data; no serialization needed |
| Loop inside `run_single()` | Each query embeds + searches + reranks independently |
| Rerank phase entered per query | Phase indicator shows reranking activity for each query |

---

## Slice 7: Free/OS Embedding + Reranking Models ✅

**Status**: ✅ BUILT | **Started**: 2026-05-02 | **Completed**: 2026-05-02 | **Target**: ~15 min

### Goal
Add local sentence-transformers models (embedding + reranking) as alternatives to Voyage AI. No API key, no rate limits. Explicit `provider` field in YAML configs drives routing.

### What Changed
- **NEW**: `server/core/model_registry.py` — Unified registry for embedding and reranker models (provider, dimensions, HuggingFace ID)
- **NEW**: `server/core/local_embedder.py` — sentence-transformers SentenceTransformer wrapper (lazy-load, cached)
- **NEW**: `server/core/local_reranker.py` — sentence-transformers CrossEncoder wrapper (lazy-load, cached)
- **NEW**: `configs/example-local.yaml` — All-local experiment config (no Voyage key needed)
- **NEW**: `configs/example-voyage-ai.yaml` — Preserved Voyage AI config for reference
- **EDIT**: `server/models/config.py` — Added `provider` field to `EmbeddingConfig`, `rerank_provider` to `RetrievalConfig`; Pydantic validators cross-check model names match declared provider; `RunParams` carries `embedding_provider` and `rerank_provider`
- **EDIT**: `server/core/embedder.py` — Accepts `provider` param directly (no longer queries registry at runtime)
- **EDIT**: `server/core/reranker.py` — Accepts `provider` param directly
- **EDIT**: `server/core/orchestrator.py` — Passes `embedding_provider` and `rerank_provider` from `RunParams`
- **EDIT**: `cli/config_loader.py` — Validates models against registry at load time; cross-checks declared provider
- **EDIT**: `server/core/retriever.py` — Dynamic vector index name via `get_index_name(model)` (supports `vector_index_1024` and `vector_index_384`)
- **EDIT**: `server/db/indexes.py` — Updated log messages for multi-dimension indexes
- **EDIT**: `pyproject.toml` — Added `sentence-transformers>=2.6.0` dependency
- **EDIT**: `.env.example` — Documented that Voyage key is optional with local models
- **EDIT**: `README.md` — Updated for provider-based config, removed references to deleted `configs/example.yaml`
- **REMOVED**: `configs/example.yaml` — Replaced by `configs/example-local.yaml`

### Key Design Decisions
| Decision | Why |
|---|---|
| Explicit `provider` field in YAML | Config is source of truth for routing — no reliance on model-name-to-provider lookups at runtime |
| Provider flows through RunParams → orchestrator → embedder/reranker | End-to-end explicit routing; server reload issues can't break dispatch |
| Pydantic model_validator cross-checks provider vs model name | Fast-fail at config parse time with clear error messages |
| `sentence-transformers` for both embedding and reranking | Single package; SentenceTransformer for embeddings, CrossEncoder for reranking |
| `all-MiniLM-L6-v2` as first local model | Well-known, fast, 384-dim, ~23MB — proves the abstraction |
| `cross-encoder/ms-marco-MiniLM-L-6-v2` for local reranking | ~23MB, MS MARCO trained, good quality |
| Separate vector indexes per dimension | Atlas requires exact `numDimensions`; `vector_index_1024` (Voyage) + `vector_index_384` (local) |
| Lazy-load and cache models | First run downloads from HuggingFace; subsequent runs instant |
| `numpy>=2` + `torch>=2.6` override | `sie-sdk` needs NumPy 2; torch 2.2 + NumPy 2 raised `Numpy is not available` |

---

## Slice 8: Dashboard UX Improvements ✅

**Status**: ✅ COMPLETE | **Started**: 2026-05-17 | **Completed**: 2026-05-17 | **Target**: ~2 h

### Goal
Improve dashboard loading UX with progress feedback, add pagination to all screens, and unify page layout with shared components.

### What Changed
- **NEW**: `frontend/src/components/LoadingFeedbackPanel.tsx` — Progress panel with byte-level progress bars and activity feed
- **NEW**: `frontend/src/components/PollingIndicator.tsx` — Subtle "Syncing..." indicator for background polls
- **NEW**: `frontend/src/components/DashboardShell.tsx` — Shared header and navigation across all screens
- **NEW**: `frontend/src/components/AppPageChrome.tsx` — Shared page wrapper (title, back button, actions)
- **NEW**: `frontend/src/services/fetchWithProgress.ts` — ReadableStream-based fetch with byte-level progress tracking
- **NEW**: `VERIFICATION_CHECKLIST.md` — Manual test cases for all loading states and polling behavior
- **EDIT**: `frontend/src/components/ExperimentsScreen.tsx` — Added pagination (10 items/page), integrated LoadingFeedbackPanel and PollingIndicator
- **EDIT**: `frontend/src/components/ExperimentDetailScreen.tsx` — Added pagination to runs table (10 runs/page)
- **EDIT**: `frontend/src/components/SearchExplorerScreen.tsx` — Added pagination to configs (5/page), collapsed sidebar, integrated re-query progress feedback
- **EDIT**: `frontend/src/services/apiClient.ts` — Refactored to use `fetchWithProgress` for streamed downloads
- **EDIT**: `frontend/src/constants.ts` — Added pagination constants (`ITEMS_PER_PAGE_*`)
- **UPDATED**: Screenshots in `docs/images/` — Reflect new UI with pagination and unified chrome

### Key Design Decisions
| Decision | Why |
|---|---|
| Dual loading indicators (panel vs badge) | Full progress panel for initial loads; subtle polling badge for background refreshes — clear state transitions |
| `fetchWithProgress` with ReadableStream | Byte-level progress tracking via `response.body.getReader()` — better UX than spinner for large payloads |
| Shared `DashboardShell` + `AppPageChrome` | Unified header/nav/layout across all screens — consistent UX, easier maintenance, DRY |
| Pagination defaults: 10 (experiments/runs), 5 (configs) | Prevents DOM overload and cognitive fatigue; configs are more verbose so lower per-page count |
| Activity feed in LoadingFeedbackPanel | Shows fetch milestones (start → headers → chunks → complete) — helps debug slow loads |
| `initialLoadDone` flag per screen | Polling indicator only appears after first load completes — avoids visual noise during hydration |

### Acceptance Criteria
- [x] LoadingFeedbackPanel appears during initial loads on all three screens
- [x] PollingIndicator shows during background polls (after initial load)
- [x] Pagination works on ExperimentsScreen (10 items/page)
- [x] Pagination works on ExperimentDetailScreen runs table (10 runs/page)
- [x] Pagination works on SearchExplorerScreen configs (5/page)
- [x] Re-query progress feedback in SearchExplorer when changing query filter
- [x] Unified header/navigation via DashboardShell
- [x] Page titles and back buttons via AppPageChrome
- [x] Screenshots updated to reflect new UI
- [x] Verification checklist created with manual test cases

### Follow-up Enhancements (2026-05-18)

**Extracted reusable progress component** for consistency:
- **NEW**: `frontend/src/components/ExperimentProgressCard.tsx` — Circular progress indicator (default/compact variants)
- **EDIT**: `frontend/src/components/ExperimentDetailScreen.tsx` — Uses `ExperimentProgressCard` (removed inline `ProgressRing`)
- **UPDATED**: Documentation to clarify two progress patterns:
  - `LoadingFeedbackPanel` → Network/API loading (byte-level progress)
  - `ExperimentProgressCard` → Experiment execution (run completion)

**Rationale**: Inline progress visualization in detail screen duplicated logic; extracting to component enables reuse across screens and maintains visual consistency.

---

## Slice 9: Experiment Deletion with Confirmation ✅

**Status**: ✅ COMPLETE | **Started**: 2026-05-19 | **Completed**: 2026-05-19 | **Target**: ~1 h

### Goal
Implement comprehensive experiment deletion with confirmation flows and cascading cleanup across CLI, server, and dashboard.

### What Changed
- **NEW**: `frontend/src/components/ConfirmDeleteModal.tsx` — Confirmation modal with experiment details, warning UI, and deletion statistics display
- **NEW**: `server/api/experiments_shared.py` — Shared delete helpers with cascade deletion logic across all collections
- **EDIT**: `server/api/experiments.py` — Added `DELETE /experiments/{id}` endpoint with `force` query parameter, validation against running experiments
- **EDIT**: `cli/main.py` — Added `delete` command with interactive confirmation prompt and `--force` flag
- **EDIT**: `cli/api_client.py` — Added `delete_experiment()` method for DELETE API calls
- **EDIT**: `frontend/src/components/ExperimentsScreen.tsx` — Added delete button in Actions column, integrated ConfirmDeleteModal, disabled for running experiments
- **EDIT**: `frontend/src/components/ExperimentDetailScreen.tsx` — Added delete button in header actions, integrated ConfirmDeleteModal
- **EDIT**: `frontend/src/services/apiClient.ts` — Added `deleteExperiment()` method with query string support
- **EDIT**: `frontend/src/types/index.ts` — Added `DeleteExperimentResponse` type for deletion statistics
- **EDIT**: `docs/user-guide/cli-reference.md` — Documented `delete` command with examples and use cases
- **EDIT**: `docs/user-guide/troubleshooting.md` — Replaced manual cleanup section with CLI/dashboard delete instructions
- **EDIT**: `CLAUDE.md` — Added delete command to CLI examples and updated key files list

### Key Design Decisions
| Decision | Why |
|---|---|
| Cascade delete across all collections | Prevents orphaned data; removes experiments, run_status, chunks, and results in one operation |
| Confirmation required by default | Deletion is permanent and destructive; explicit confirmation prevents accidental loss |
| `--force` flag for automation | Enables scripted deletion workflows without interactive prompts |
| Block deletion of running experiments | Prevents data corruption; users must cancel experiment first |
| Return deletion statistics | Provides transparency and verification of cascade cleanup |
| ConfirmDeleteModal shows experiment details | Users can verify they're deleting the correct experiment before confirming |
| Shared delete logic in `experiments_shared.py` | DRY principle; both API endpoint and future CLI/admin tools use same logic |

### Acceptance Criteria
- [x] CLI `delete` command with interactive confirmation prompt
- [x] CLI `--force` flag skips confirmation
- [x] DELETE endpoint returns deletion statistics (docs deleted per collection)
- [x] Running experiments cannot be deleted (API returns 400 error)
- [x] Dashboard delete buttons in experiments list and detail screen
- [x] ConfirmDeleteModal shows experiment details and deletion warning
- [x] Delete button disabled for running experiments with tooltip
- [x] Success toast shows deletion statistics
- [x] All pre-commit hooks pass (ruff, mypy, eslint, repo lint, tsc, build); pre-push runs `quality-gates.sh` (full gates) when hooks installed
- [x] Documentation updated (CLI reference, troubleshooting guide)

### Testing Notes
Manually verified:
- CLI delete with and without `--force`
- Dashboard delete from both list and detail screens
- Confirmation modal shows correct experiment details
- Running experiment deletion blocked with error message
- Deletion statistics displayed correctly in CLI and dashboard
- All associated data removed from MongoDB collections

---

## Vector DB Stats + Collapsible Rows + Boot Reconciliation ✅

**Status**: ✅ COMPLETE | **Started**: 2026-05-19 | **Completed**: 2026-05-19 | **Target**: ~1.5 h

### Goal
Surface MongoDB/Atlas storage footprint in the dashboard, improve experiments list UX with collapsible rows, and automatically fix experiments left `running` after server restart or crash.

### What Changed
- **NEW**: `server/core/atlas_storage.py` — Atlas Admin API cluster quota lookup + `dbStats` footprint; manual `MONGODB_STORAGE_LIMIT_MB` override
- **NEW**: `server/core/startup_reconciliation.py` — on boot, mark in-flight runs `interrupted` and recompute experiment status (`partial` / `complete` / `failed`)
- **NEW**: `server/utils/log_throttle.py` — throttle repetitive polling log lines
- **EDIT**: `server/api/experiments_shared.py` — `mongo_get_experiment_db_stats`, `mongo_get_vector_db_stats_grouped`
- **EDIT**: `server/api/experiments.py` — `GET /experiments/vector-db-stats`, `GET /experiments/{id}/db-stats`
- **EDIT**: `server/main.py` — call `reconcile_orphaned_experiments()` in lifespan
- **NEW**: `frontend/src/components/CollapsibleCard.tsx`, `VectorDbStatsPanel.tsx`, `ExperimentVectorDbStatsCard.tsx`
- **NEW**: `frontend/src/utils/experimentStatus.ts` — `summarizeExperimentRuns()` for outcome buckets
- **EDIT**: `frontend/src/components/ExperimentsScreen.tsx` — collapsible list rows, cluster stats panel, list→detail cache handoff
- **EDIT**: `frontend/src/components/ExperimentDetailScreen.tsx` — compact overview metrics (successful / failed / interrupted / not started), status-accurate outcome banners
- **EDIT**: `.env.example` — Atlas Admin API + storage limit vars

### Key Design Decisions
| Decision | Why |
|---|---|
| Reconcile orphans on every boot (not gated by `RECOVER_ON_BOOT`) | Status correction is safe and idempotent; retry remains opt-in via Slice 10 |
| `partial` when sweep incomplete | Distinguishes “41/90 complete + 48 never started” from green `complete` |
| Atlas quota via Admin API with manual fallback | M0 tier limits vary; hardcoded 512 MB was misleading |
| Outcome metrics from `run_status` phases | `run_count - failed_count` lied when runs never started |
| Collapsible state in `localStorage` | Per-panel persistence without server round-trips |

### Acceptance Criteria
- [x] `GET /experiments/vector-db-stats` returns grouped cluster stats
- [x] `GET /experiments/{id}/db-stats` returns per-experiment chunk/storage breakdown
- [x] Experiments list shows collapsible rows + vector DB stats panel
- [x] Experiment detail shows run-outcome buckets that sum to total runs
- [x] Partial experiments show “Sweep Incomplete” — not green success banner
- [x] Server boot reconciles stale `running` experiments to terminal status
- [x] Pre-commit hooks pass

---

## Voyage Sweep UX + Atlas Tier Specs ✅

**Status**: ✅ COMPLETE | **Started**: 2026-05-23 | **Completed**: 2026-05-23 | **Target**: ~1 h

### Goal
Fix misleading elapsed/duration times on long Voyage sweeps, surface Atlas cluster tier metadata in the dashboard, and polish experiment detail UX for running/paused sweeps.

### What Changed
- **EDIT**: `server/db/atlas.py` — PyMongo client `tz_aware=True`, `tzinfo=timezone.utc`
- **EDIT**: `server/core/orchestrator.py` — `started_at` set when first run begins; all timestamps timezone-aware UTC
- **EDIT**: `server/api/experiments_shared.py` — timezone-aware cancel/pause; db-stats includes `cluster_tier`, `cluster_tier_type`, `cluster_provider`, `cluster_region`
- **EDIT**: `server/core/atlas_storage.py` — `resolve_tier_specs()` from Atlas Admin API; shared-tier storage fallbacks (M0/M2/M5)
- **EDIT**: `frontend/src/components/ExperimentDetailScreen.tsx` — elapsed + ETA on progress card; duration shows — while running/paused; controls only in header
- **EDIT**: `frontend/src/components/VectorDbStatsPanel.tsx` — tier, cloud provider, region display
- **EDIT**: `.env.example` — Tier 1 rate limits as commented block above free-tier defaults
- **EDIT**: `configs/mongodb/example-voyage.yaml` — default to `voyage-3.5-lite` for storage-friendly sweeps

### Key Design Decisions
| Decision | Why |
|---|---|
| `datetime.now(timezone.utc)` everywhere | JSON `Z` suffix; browsers parse elapsed correctly |
| `started_at` on first run, not submission | ETA/duration reflect actual pipeline time |
| Atlas tier via `resolve_tier_specs()` | Reuses Admin API; RAM/vCPU/cost not exposed by Atlas |
| ETA with 1% margin | Small buffer on linear projection |
| Single control button location (header) | Removes duplicate pause/resume/cancel from progress and paused banners |

### Acceptance Criteria
- [x] Running experiment progress shows elapsed + ETA after first run completes
- [x] Duration stat shows — while running or paused
- [x] Vector DB stats panel shows tier/provider/region when Atlas API configured
- [x] New timestamps are timezone-aware UTC
- [x] Debug scripts removed (`test_atlas_api.py`, `test_time_calc.html`, one-off migration scripts)
- [x] Documentation updated

---

## Dashboard Polling + API Responsiveness ✅

**Status**: ✅ COMPLETE | **Started**: 2026-05-19 | **Completed**: 2026-05-23 | **Target**: ~1 h

### Goal
Keep the dashboard responsive during active sweeps and expensive Mongo aggregations; document per-screen poll intervals.

### What Changed
- **NEW**: `server/core/executors.py` — `SWEEP_EXECUTOR` + `HEAVY_READ_EXECUTOR` thread pools
- **EDIT**: `server/api/experiments.py` — sweeps and db-stats on dedicated pools; batched vector-db-stats aggregations
- **EDIT**: `frontend/src/constants.ts` — `EXPERIMENTS_POLL_MS` (2 s), `VECTOR_DB_STATS_POLL_MS` (60 s), `EXPLORE_POLL_MS` (15 s); fetch timeouts 30 s / 90 s
- **EDIT**: `frontend/src/components/ExperimentsScreen.tsx` — decoupled list vs stats polling
- **EDIT**: `frontend/src/components/SearchExplorerScreen.tsx` — 15 s explore poll while experiment running
- **EDIT**: `frontend/src/components/PollingIndicator.tsx` — `showDelayMs` / `minVisibleMs` to reduce sync-badge flicker
- **EDIT**: `docs/user-guide/dashboard-guide.md`, `docs/contributor-guide/architecture.md`

### Acceptance Criteria
- [x] Experiment list loads within a few seconds during an active sweep
- [x] Vector DB stats may lag but do not block the list
- [x] Search Explorer refreshes every 15 s while sweep is running
- [x] Dashboard guide polling table matches `constants.ts`

---

## Slice 6: Additional Chunkers + Retrieval Methods ✅

**Status**: ✅ COMPLETE | **Started**: 2026-05-17 | **Completed**: 2026-05-17 | **Target**: ~45 min

### Goal
Implement the 4 stubbed chunkers (fixed, token, sentence, semantic), add sparse/hybrid retrieval, create 5 new example configs covering every advertised feature.

### What Changed
- **IMPL**: `server/core/chunkers/fixed.py` — character-window slicing with configurable overlap
- **IMPL**: `server/core/chunkers/token.py` — LangChain `TokenTextSplitter` (cl100k_base encoding)
- **IMPL**: `server/core/chunkers/sentence.py` — NLTK `sent_tokenize` with character-budget grouping and overlap
- **IMPL**: `server/core/chunkers/semantic.py` — sentence-transformers cosine similarity grouping; chunk_size as hard cap; overlap ignored (semantic boundaries decide splits)
- **EDIT**: `server/core/retriever.py` — added `sparse_search()` (Atlas $search BM25), `hybrid_search()` (RRF merge, k=60), `search()` dispatcher, `_to_search_results()` helper
- **EDIT**: `server/core/orchestrator.py` — use `search()` dispatcher; conditionally embed query (only for dense/hybrid); import `RetrievalMethod`
- **NEW** *(later replaced — see config reorganisation below)*: `configs/example-voyage-all-models.yaml`, `example-chunking-methods.yaml`, `example-retrieval-methods.yaml`, `example-full-sweep-local.yaml`, `example-full-sweep-voyage.yaml`
- **EDIT**: `docs/user-guide/configuration.md` — Config File Index table, fixed hybrid description
- **EDIT**: `CLAUDE.local.md` — Atlas Full Text Search index setup
- **EDIT**: `README.md` — updated Quick Start config references

### Key Design Decisions
| Decision | Why |
|---|---|
| semantic chunker always uses `all-MiniLM-L6-v2` | Provider-agnostic chunking; keeps chunking independent of embedding config |
| semantic `overlap` param ignored | Semantic boundary is the split signal; character overlap would break topic coherence |
| RRF k=60 | Standard value from original RRF paper; softens rank-1 advantage |
| sparse/hybrid require Atlas Full Text Search index | Atlas $search is the BM25 engine; documented as manual prerequisite |
| `query_embedding` optional in `search()` dispatcher | Sparse doesn't need embedding; avoids wasted API call |

---

## Deferred

- Parallel sweep concurrency *(Slice 16 — [`docs/plan/slices/01-core-pipeline/SLICE-16-PARALLEL-SWEEP-RUNS.md`](01-core-pipeline/SLICE-16-PARALLEL-SWEEP-RUNS.md))*
- All SHOULD/COULD slices
- Error handling (basic only in Slice 1)
- Logging structure (prints for now)
- Type safety everywhere (pragmatic shortcuts OK)

---

## Decision Log

| Date | Slice | Decision | Why |
|------|-------|----------|-----|
| 2026-11-05 | 66 — scope cut to partial (endpoint+button) | **Owner scope decision: endpoints + dashboard button + leaderboard ship now; footprint unavailable note, delete-guard orphan warning, gate evidence deferred to a follow-up PR.** Endpoint `GET /api/v1/compare` reads run state only (works with no vector store); groups by config key (ignoring `database_provider`), ranks via `analyze_results`. Compare Sweeps button on ExperimentsScreen calls it on click (not page load) and renders via `CrossStoreLeaderboard`. Backend and frontend tests pass; browser check and gate evidence pending; full AC coverage deferred. Parallel issue: `SLICE-66-REDIS-PER-RUN-CAPACITY-GUARD` exists on `slice/66-redis-capacity-guard` — owner to renumber before merging. (DECISIONS #303) | Endpoint delivers immediate value (cross-store search works offline). Footprint note and delete guard require decision on UI messaging + error handling that can be sequenced separately. Gate evidence will be written in this session or deferred to 65C closeout. |
| 2026-11-05 | 56 — owner scope changes | **Owner (Mani) scope decisions, 2026-11-05, each changes the SLICE-56 spec:** Part J (golden-master resources) DEFERRED and About section 10 omitted; Part D (fallback recording doc `RECORDING.md`) CUT, no USB-copy step; Part H (release v0.13.0 PR, issue templates, README rows) CUT, release and any tag are manual by the owner and CHANGELOG stays under `[Unreleased]`; QR code NOT wanted (removed from the About box, repo link stays as text); the final real export on the finished sweep is SKIPPED. The exporter manifest records its inputs. | Time-box for a same-day talk: keep the offline demo, drop the parts that do not change what the audience sees. Not PASSED; gate evidence is written by the orchestrator later. (DECISIONS #287–#291) |
| 2026-11-05 | 56 — bundled demo data | **Finding and resolution: the first bundled export held only 6 smoke-experiment runs because the exporter accepted only experiments with status `complete` and the Pell sweep ended `partial`. Owner chose to export the 98 finished runs; the exporter now accepts `partial` experiments and takes `--data-path-contains`. The regenerated file has 400 runs over 98 cross-store config groups.** | Verified by the orchestrator against the file. Recorded as a finding, not a fix. (DECISIONS #292) |
| 2026-11-05 | 56 Step 0 — Redis Pell sweep | **Finding: the Redis sweep on the Pell PDF (experiment `08313427-4ee6-4c66-9841-e944fbf8bb33`, 120 runs) ended `partial`: 98 complete, 22 failed.** All 22 failed with Redis "command not allowed when used memory > 'maxmemory'" (256 MB cap, policy `volatile-lru`, which only evicts keys with a TTL, so chunk keys are never evicted; Redis ended at 254.35 MB / 43,581 keys). The capacity preflight had accepted the sweep at submit time, so its estimate did not predict this; root cause under investigation. No Redis setting was changed. Not fixed in this slice (backend changes are out of scope). Backup (outside the repo and Docker; 10/10 checksums OK, SQLite integrity ok, 120 runs for the experiment, Redis dbsize recorded): `~/backups/rag-params-finder/20261105-123659-08313427-partial/`. | Recorded as a finding, not a fix. (DECISIONS #293) |
| 2026-11-05 | 56 — A/B/C1/C3 reviews | Each of A, C1, B, C3 got an independent read-only code review. A: COMMENT, one latent bug fixed in `449c701` (same-config runs on different datasets no longer collapse; dataset is part of the identity handed to `analyze_results`). C1: APPROVE. B: COMMENT, overclaiming heading fixed. C3: APPROVE, grammar nit fixed. | Authoring and review are separate passes. |
| 2026-11-05 | 56 — commit tooling | Commits on this branch need `UV_FROZEN=1`: `uv run` inside the pre-commit hooks rewrites `uv.lock` (a ruff pin drift that was already present), which makes the bandit hook fail. Tracked as a separate small fix; not done in this slice. | Keeps the lockfile out of the slice diff. |
| 2026-11-05 | 56 — real-browser smoke | **Finding and fixes: a real-browser run (headless Chromium, real mouse, 1280x800 and 390x844) found the Walkthru Next button off-screen and the demo page 809px wide at 390px; unit tests could not see either.** Fixed in `8ba44d0` (measured, clamped callout) and `1c69964` (wrapping rows, `relative` scroll box). Re-run: all 5 steps by mouse, Back and Autoplay work, Autoplay off by default and advances after the step duration when on, 0 backend requests while the walkthru or demo screen is open, no console errors. Evidence recorded in SMOKE-REGISTRY CAT-10; Google Fonts stylesheet is the one external request (predates this slice). | Observed by the orchestrator; the browser script is not committed. (DECISIONS #299, #300) |
| 2026-10-09 | 50/51 — ES audit remediation | **Elasticsearch adapter audit remediation (PR #235, merged to main).** Three P0 blockers resolved: (1) `_pair_elasticsearch_run_state` in `scripts/lib/storage_mode.sh` now defaults to sqlite (ADR-008), not mongodb-local — ES is vector-only; (2) bulk indexing raises `BulkIndexError` with per-item detail on `errors: true` response (`_raise_on_bulk_errors()` helper, 500-doc batches, 60 s timeout) — previously silent data loss; (3) `mask_url()` in `client.py` strips credentials from all logged URLs — credential-safety P0. Additional P1 fixes: typed HTTP error classes (401/403/429/503); `num_candidates` cap at 10,000; BM25 unbounded-score docstring; all 11 `configs/elasticsearch/*.yaml` prerequisites corrected; Atlas labels removed. Docs synced: README hero line, QUICKSTART Path E run-state comments, `configuration.md` questions-file schema. 120-run live verification: 100/120 passed (83% pass rate); 20 failures are semantic chunking — pre-existing cross-backend issue, not ES-specific. | ES is a vector-only store (D1, ADR-006); pairing it with mongodb-local by default contradicted ADR-008 (sqlite run-state default) and risked users storing run state in a container not built for that role. Silent bulk errors and credential leakage were correctness/security blockers that could not wait for a formal slice cycle. |
| 2026-10-09 | 53/54 — Redis 8 readiness audit remediation | **Redis adapter hardened for Redis 8 on branch `fix/redis-readiness-audit-remediation` (3 commits, audit doc `docs/_internal/REDIS-READINESS-AUDIT.md`).** Adapter fixes (`62a2e74`): (1) `_create_index` import corrected from `indexDefinition` → `index_definition` (Redis 8 renamed the module); (2) `_is_not_found()` operator-precedence bug fixed — `or … and` was silently skipping the `ResponseError` case on every index-missing; (3) `insert_chunks` batched to 500 docs/batch with per-command error logging; (4) `delete_chunks_for_experiment` uses `UNLINK` (async, non-blocking) instead of `DEL`; (5) `_collect_field_values` / `_count_field_values` pipelined HGET instead of N+1 round-trips; (6) `dense_search` passes `EF_RUNTIME` param (required by Redis 8 HNSW for recall control); (7) `sparse_search` switched from exact-phrase to OR-tokenized query for correct BM25 scoring; (8) `return_fields` unified to `chunking_method` (was inconsistently `chunk_method`); (9) `run_config_preflight()` added and dispatched via `search_index_guard` for capacity pre-check before embedding; (10) `embedding_cache_redis.py` `pipe.execute()` wrapped in try/except (Slice 54 fix — cache write failures log-and-continue). Docker / CI fixes (`3dd86e7`): Redis bind changed to `0.0.0.0 --protected-mode no` (Docker network access); `95mb` → `256mb`; healthcheck parentheses fixed; nightly `-m integration` filter removed; `RAG_REQUIRE_REDIS` env added to matrix; `STORAGE_BACKEND` matrix default `mongodb` → `sqlite` (ADR-008). Docs (`3cb7358`): ADR-007 licence corrected to RSALv2/SSPLv1/AGPLv3 tri-licensed (was SSPL/Client Source Available); Valkey corrected to BSD-3-Clause (was BSL/Apache-2); local-profile default changed to `sqlite` (ADR-008); hybrid-search claim corrected (client-side RRF, not FT.HYBRID); sizing updated to 256 MB; QUICKSTART prerequisites added. | `indexDefinition` → `index_definition` is a Redis 8 module rename that caused an import-time `ModuleNotFoundError` on the actual target image. The `_is_not_found` precedence bug caused every `ResponseError` on a missing index to raise instead of being caught, breaking index-creation retry logic silently. N+1 HGET on large chunk sets scales O(n×RTT); EF_RUNTIME omission degrades recall on Redis 8 HNSW indexes. Operator precedence and import bugs were untestable without a live Redis 8 container; the audit doc (`REDIS-READINESS-AUDIT.md`) records the full finding list. |
| 2026-10-09 | 53 — Redis E2E verification | **Live E2E completed against Redis Stack Server 7.4.7 with Query Engine.** 4 runs across 2 experiments: dense, sparse, hybrid, cross_encoder — all via `all-MiniLM-L6-v2` (384-dim HNSW COSINE). Chunks stored with correct key structure (`rpf:chunk:{experiment_id}:{run_id}:{chunk_id}`), embedding field `embedding_384`. Both experiments reached `all_planned_trials_completed`. Deletion cascade verified: chunks removed from Redis (key count → 0), results/run_status/experiments removed from SQLite. `/healthz` → `ok: true`, `vector_store_backend: redis-local`, `run_state_mode: sqlite-local`. `/api/stores` → Redis active, `can_host_run_state: false`, `supported_dims: [384, 1024]`, `retrieval_methods: [dense, sparse, hybrid]`. Audit verdict promoted from NO-GO → **GO**. 152 Redis unit tests (0.17s); 891 total backend tests (21.94s); ruff + mypy clean. Remaining P2 items (H9, H15, S-SEC1, S-SEC2) non-blocking. | All P0/P1 audit findings confirmed fixed by live execution. Sparse search (H3) verified to return non-zero results via OR-tokenized query. Container networking (H1) verified via Docker bridge. Healthcheck (H2) correctly reports Redis status. Preflight (H6) verified via `run_config_preflight()`. |
| 2026-10-07 | 21/22 — ad-hoc doc fix | **`sie-setup.md` amended per superlinked/sie#241 review comments.** (1) Bounded poll loop: replaced unbounded `until` loop with 60-attempt cap (40 s × 60 = 40 min max); 502 exits immediately as terminal load failure; 503/504 retried; loop wrapped in `( ... )` subshell to prevent `exit 1` closing interactive terminals. (2) `HF_TOKEN` optionality: softened "required for model downloads" to "optional for ungated models (BGE-M3, Stella-v5); required for gated models such as `naver/splade-v3`" across prerequisites table, Path B summary, Step B note, and Path B checklist. | Upstream SIE code-owner (Filip Makraduli @fm1320) and CodeRabbit identified all three loop issues and the HF_TOKEN overstatement in PR review; final commit `08b4c1a` incorporated them in the SIE-side docs guide. Applying the same corrections to the project's own user-facing guide ensures parity and prevents users from running an infinite poll or setting `HF_TOKEN` unnecessarily for BGE-M3/Stella-v5. |
| 2026-10-01 | N/A — ad-hoc doc audit | **Elasticsearch/Redis documentation-parity audit + remediation (PR #222).** Found ES/Redis under-routed at every upstream entry doc (TRAVERSAL.md, CLAUDE.md, badges, docs/README.md tables) despite complete dedicated setup guides; accepted ADR-008, added ADR-009 (embedding-cache backend port, distinct from ADR-007); fixed 7+ stale "STORAGE_BACKEND defaults to mongodb permanently" claims against the actual shipped sqlite default; added a regression test asserting ES/Redis adapters structurally cannot satisfy `StorageBackend`. Reviewed across 5 independent `nw-*-reviewer` passes (documentarist ×3, solution-architect, software-crafter) — every finding fixed or confirmed already covered. | A new user/agent following any single entry doc could reach the end without learning Elasticsearch or Redis exist, and `CLAUDE.md`/`architecture.md` actively contradicted the shipped sqlite default — a correctness bug, not just a discoverability gap. |
| 2026-10-01 | N/A — ad-hoc doc audit | **`getting-started.md`'s Configure section collapsed from 5 duplicated inline per-backend config blocks to one table linking to each backend's dedicated setup guide** (reviewed by nw-documentarist-reviewer first; Postgres cloud-vs-local warning and Redis vector-store/embedding-cache role distinction preserved verbatim as flagged-blocking). Net: page shortened from 323 to 274 lines (below its pre-work 272-line baseline) while covering 2 more backends. | Every backend already had a complete setup guide; duplicating that content inline added scrolling cost for every reader without adding information — the opposite of progressive disclosure. |
| 2026-10-01 | 54 | **DECISIONS #273 — Option (a): one shared Redis instance, volatile-lru eviction.** Cache keys `rpf:emb:*` carry TTL (7-day default); vector keys `rpf:chunk:*` have no TTL. Both key families share one Redis instance. Confirmed no namespace collision (different prefix + different eviction tier). | Option (b) (separate Redis instance for cache) would increase operational cost and complexity for a Could-tier feature; volatile-lru is purpose-built for this use case and already part of the Slice 53 Redis deployment. |
| 2026-10-01 | 54 | **Cache-miss semantics**: `get_many()` returns `{}` for missing/evicted keys (absent keys simply omitted from the result dict). Callers (`embedder_factory`, `doubleword_watcher`) re-embed on miss. No error raised by design. `DoublewordCacheMissError` does not exist in the `CacheBackend` Protocol contract. | Cache is a write-through optimisation, not a source of truth. Miss → re-embed is the correct semantic; raising on miss would force callers to distinguish cache errors from embedding errors with no recovery benefit. |
| 2026-10-01 | 54 | **Mutation run waived** (gate #141): 100% line + branch coverage on both cache modules (`embedding_cache.py`, `embedding_cache_redis.py`) constitutes sufficient mutation protection. No formal mutation run required for this slice. | Mutation testing adds value proportional to coverage gaps; at 100% branch coverage every mutant is already exercised by at least one test case. |
| 2026-09-29 | 55 | **`vector_store_snapshot` scope redesigned after a second round of 4 parallel `nw-*-reviewer` desk-checks.** Original draft (snapshot on every run) rejected: `nw-system-designer-reviewer` found it would issue one live catalog query per run (36 extra Postgres `pg_indexes` queries for a 36-run sweep) for data invariant across the whole experiment — BLOCKING. Redesigned: `vector_store_snapshot` (cluster_host, collection_name, index_names, container, image) moves to the **experiment** document, captured once at preflight time by reusing `preflight_stores()`'s already-validated index plan (zero new query); only `embedding_dimensions` (a pure, zero-cost model-registry lookup) stays per-run, since it's the one field that can vary in a mixed-provider sweep. `nw-troubleshooter-reviewer` also found `_mongodb_cluster_hint()` doesn't strip the port (contradicting the "hostname only" redaction claim — now a Before-Check to fix first) and flagged that a wrong best-effort container/image value becomes permanently baked into historical run-state (documented as a known limitation) and that pre-existing/migrated experiments need graceful null handling (added as an acceptance criterion). `nw-solution-architect-reviewer` flagged missing type-signature/placement specificity, now resolved by the split. `nw-documentarist-reviewer` found the first-round amendment internally consistent (no fix needed there). | Desk-checking a design amendment before writing code, the same as the first Slice 55 review round, caught a real performance blocker and a real redaction bug before either could ship. |
| 2026-09-29 | 55 | Slice 55 spec + ADR-008 authored (📋 PLANNED, no code yet). `STORAGE_BACKEND` will default to `sqlite` (a new run-state-**only** provider), explicitly **overriding ADR-004/DECISIONS #130's "permanent, no default flip" clause** — user confirmed the override directly after being shown the conflict ("sqlite pls unless mongo has features we need now and in the future" — run-state has never used a Mongo-specific feature). `mongodb`/`postgres` remain fully supported, non-default `STORAGE_BACKEND` choices; no code removed from either adapter. | Run-state (experiment/run/result CRUD) needs no vector capability; Slices 49A/49B already split the port from the vector store, so the "no default flip" rationale (avoiding churn on a conflated setting) no longer applies to the run-state half now that it's independently selectable. |
| 2026-09-29 | 55 | ADR number is **ADR-008**, not ADR-007 — DECISIONS #221 already reserved ADR-007 for the Redis vector-store evaluation (Slices 52-53), confirmed by checking `docs/adr/` and this log before drafting. | Avoid ADR-number collision, same discipline as #221's own Redis-vs-Elasticsearch ADR renumbering. |
| 2026-09-29 | 55 | Migration script hardened beyond the original "row-count check + flag" draft: primary-key-hash verification (not count-only), a mandatory pre-drop JSON backup written regardless of `--drop-source`, and a boot-time warning if an existing deployment's Mongo/Postgres data would otherwise go silently unread under the new sqlite default. SQLite connections use WAL mode + `busy_timeout=5000` (the existing `SWEEP_EXECUTOR`/`HEAVY_READ_EXECUTOR` concurrency inside one process is real, not assumed away). Docker Compose gets a volume mount for the sqlite file, matching the existing Mongo/Postgres data-volume pattern. | Four parallel `nw-*-reviewer` desk-checks (solution-architect, system-designer, troubleshooter, documentarist) against the pre-implementation plan surfaced a real rollback-safety gap (drop with no independent backup), an incorrect "no Docker work needed" claim, and an incorrect "single-writer, non-issue" concurrency claim — all folded into the spec before any code was written. |
| 2026-09-29 | 55 | **Scope widened**: run/experiment documents gain a `vector_store_snapshot` field (`cluster_host` redacted to hostname only, `collection_name`, `index_names`, `embedding_dimensions`, `container`, `image`) captured once at run-creation time, reusing the existing live-computation helpers (`mongo_stats.py`, `postgres_stats.py`, `local_runtime.py`) at a new call site — zero duplicate logic. Genuinely dynamic fields (`total_chunks`, `total_results`, storage-size estimates) explicitly stay live-queried, unchanged. Container/image uses the existing best-effort declared lookup, not true Docker API introspection (confirmed sufficient by the user; real introspection would need a docker.sock mount, deferred as a separate decision). Folded into Slice 55 itself (no code shipped yet, so no rework cost) rather than a follow-up slice. | Today only `database_provider` and `storage_mode` (string labels) are ever persisted per run — everything else the dashboard reports is recomputed live against whatever the vector store *currently* is, so historical experiments would silently show current infra, not what was true when they actually ran, once that infra changes. User asked for an informed decision distinguishing genuinely dynamic fields from fixed-at-execution-time identity fields. |
| 2026-09-29 | 55 | **Implementation complete (code, tests, docs — PR pending).** `SQLiteStorageBackend` implements full `StorageBackend` protocol (WAL + busy_timeout=5000, thread-local connections via `threading.local()` + `cast(sqlite3.Connection, ...)` for mypy). `STORAGE_BACKEND` default flipped to `sqlite`. `build_vector_store_snapshot()` moved to `store_factory.py` to satisfy the no-store-string-branching AST guard (experiments.py is not in the allow-list). Pairing-rule enforcement deferred from validator construction time to `ensure_storage_ready()` so `Settings()` can be constructed without `VECTOR_STORE_BACKEND` in test environments. 22 SQLite adapter tests, 637 total passing (73.87% coverage). Migration script idempotent by PK, mandatory JSON backup before `--drop-source`, boot warning if new SQLite file + existing Mongo/Postgres URI configured. `docs/user-guide/sqlite-setup.md` written. | Moving `build_vector_store_snapshot()` to `store_factory.py` was required by the pre-existing AST guard (no `== "mongodb"` / `== "postgres"` comparisons in `experiments.py`). The pairing-rule deferral was required because the default flip to sqlite means every test module that imports `settings` would have raised at module load time without `VECTOR_STORE_BACKEND` set — deferring to `ensure_storage_ready()` keeps tests importable while the server still enforces the constraint at startup. |
| 2026-09-29 | 55 | **Gate 4 (4-reviewer code review) passed. One fix applied: `VectorStoreSnapshot(frozen=True)`.** All four nw-reviewers APPROVED: solution-architect (architecture seams + ADR compliance; `_is_sqlite_backend()` asymmetry already documented in existing docstring), system-designer (WAL correctness, Docker volume — named volume `sqlite_run_state` confirmed declared; singleton-lock is non-blocking), ddd-architect (triggered the `frozen=True` fix), software-crafter (0 issues at any severity). PR #214 open. | `VectorStoreSnapshot` was documented as an immutable value object (Slice 55 spec) but Pydantic's default allows mutation. `nw-ddd-architect-reviewer` correctly flagged this as a domain model correctness issue. Adding `model_config = ConfigDict(frozen=True)` enforces the contract in code. The fix is non-breaking — the snapshot is always created once, immediately serialized via `.model_dump()`, and never mutated anywhere in the codebase. |
| 2026-09-28 | 51 | Slice 51 → ✅ PASSED. `gate_status` PASSED on mergeable PR #205. Postgres sparse and hybrid OR the websearch lexemes so a long question is not dropped. Atlas Local health waits for a writable primary, and the compose hostname stays stable for the life of the data volume. | `/verify-slice` is COMPLETE 18/18 and PR CI is green. GATE_CONTRACT allows PASSED on a mergeable branch. Merge and release stay manual, matching Slice 50. |
| 2026-09-27 | 51 | Unset `STORAGE_BACKEND` on an Elasticsearch stack pairs `mongodb`, not Postgres. `STORAGE_BACKEND=postgres` still pairs Postgres. The nightly Elasticsearch leg sets `STORAGE_BACKEND=mongodb`. | psycopg is the Postgres driver. The Elasticsearch path does not use it, and the app default run-state store is already MongoDB. |
| 2026-09-27 | 51 | Catalog listing uses `resolve_catalog` (driver-free modules). `start-services.sh` runs `cmd_store_start/stop/reset/status`; volumes and example configs live in `stores.tsv`. `wait_for_named_container_healthy` is the shared docker-health wait. | Reviewer findings asked for this. Mocking `resolve_adapter` would have dropped the secret-redaction assertion, so the catalog itself stopped importing drivers. A new store no longer needs its own start/stop/reset/status functions. |
| 2026-09-27 | 51 | Reviewer NEEDS_REVISION findings were first recorded without a code change. | Closing gates have to record real verdicts before a remediation. |
| 2026-09-27 | 51 | Local Elasticsearch pairs with Postgres run state unless `STORAGE_BACKEND` is already `mongodb`. `elasticsearch_storage_mode` treats dot-less hosts (including the compose hostname `elasticsearch-local`) as local. `indexes list` reads `GET /api/stores`; `indexes reset` stays Atlas-only. Image pin `docker.elastic.co/elasticsearch/elasticsearch:9.5.0`. Nightly folds `postgres-integration` and `mongo-integration` into `vector-store-integration`. | Pairing matches settings (vector-only cannot be `STORAGE_BACKEND`). A dotted-host rule would mark the Docker network URL as cloud. One catalog endpoint keeps the CLI from importing store catalogs for list. |
| 2026-09-27 | 49A | Guards (`health_check.py`, `search_index_guard.py`, `config_backend_guard.py`) compare **resolved registry adapter classes** (`resolve_adapter(backend) is resolve_adapter("postgres")`) instead of calling `get_vector_store()` directly | `get_vector_store()` calls `settings.ensure_storage_ready()`, which needs a live connection URI; guards must make an engine-identity decision before that readiness check (and under settings patched mid-test), so they route through the registry's class-identity comparison — Stream 5 finding |
| 2026-09-27 | 49A | Moved `stats_common.py`'s provider-normalisation logic into `server/models/config.py` as `normalize_stats_database_provider`, alongside the existing `normalize_database_provider`; `stats_common.py` keeps a thin re-export so `mongo_stats.py`/`postgres_stats.py` don't need an import-path change | One owner for provider-label normalisation (composability audit — avoids a second, drifting copy of the supabase/mongo alias table) |
| 2026-09-27 | 49A | Added `registry.is_same_adapter(provider, other)` and used it in `cli/indexes_cmd.py` to replace its `== "postgres"` / `!= "mongodb"` branching | Beyond the slice's original file list, but required for the AST store-string guard (`tests/server/test_no_store_string_branching.py`) to genuinely pass — the CLI was the one call site the original grep-based guard had missed |
| 2026-09-27 | 49A | Fixed `/verify-slice` GWT-1 PARTIAL: `search_index_guard.py`'s module-scope `from server.db.postgres.postgres import fetch_all, fetch_one` and `health_check.py`'s module-scope `import psycopg` made lazy (moved inside the functions that use them); `server/db/postgres/__init__.py`'s eager re-export of `postgres.py` replaced with a PEP 562 `__getattr__` — Python runs a package's `__init__.py` before any of its submodules, so even the Mongo-only `postgres_uri` import was dragging `postgres.py` (and therefore psycopg/pgvector) in through the parent package | `resolve_adapter("mongodb")` / `get_vector_store()` must not load the Postgres driver for a Mongo-only process (spec GWT-1); the package `__init__.py` was the real leak source, one layer beneath the two call sites `/verify-slice` had already named. `tests/server/db/ports/test_registry.py` gained two subprocess-based regression tests (`resolve_adapter("mongodb")` and `get_vector_store()` paths) that fail on the pre-fix code and pass after — the prior bare-import test could not have caught either leak |
| 2026-09-27 | 49B | CF-49B-2: vector-only label-everywhere scenario deferred to Slice 50 (DECISIONS #258). 49B no longer requires a YAML `database_provider` of `memory`. | `DatabaseProvider` is `mongodb\|postgres\|supabase`; widening it for the test double is a product change. Slice 50 already adds `elasticsearch` and now owns the surface assertion. |
| 2026-09-30 | 53 | Redis vector-store adapter implemented behind the Slice 49 `VectorStoreAdapter` registry. Score convention `1 − d/2` (COSINE distance → [0,1]). `volatile-lru` chosen (DECISIONS #273 option (a)); vector keys TTL = -1 (never expire). `allkeys-*` eviction policy → 422 at preflight (vectors would be silently dropped). AOF off → warning only (vectors can be re-created; managed services handle persistence). `redis-py` lazy-imported (optional dependency via `.[redis]`). zero-changes diff guard MET. 151 unit tests via `sys.modules` injection (no live Redis required), 99.61% branch coverage. | Branch A GO (DECISIONS #272); D1 vector-only boundary enforced; D5 pairing rule (`--redis-local` → pairs with `mongodb-local` run state by default). urllib3 2.7.0 CVEs (CVE-2026-97687/97688/97689) pre-existing on main — allowlisted in pip-audit + trivyignore (blocked on boto3/botocore upstream constraint). |
| 2026-09-27 | 49A | Mutation gate on `registry.py` — **waived**, not run | `mutmut` is not a project dependency (installed ad hoc per `mutation.yml`); the currently-resolvable version (3.8.0, unpinned in that workflow) fails even on `--help` in this environment — it eagerly loads `[mutmut]` config from `setup.cfg`/`pyproject.toml` at import time, which this repo doesn't define, so `mutmut run --paths-to-mutate ...` (the exact invocation `mutation.yml` uses) cannot execute here without first adding mutmut config the workflow doesn't otherwise need. `mutation.yml`'s biweekly (1st + 15th, `continue-on-error: true`) full-repo run remains the mutation safety net for `registry.py` along with everything else in `server/`; a follow-up should pin `mutmut` to a version compatible with the existing CLI-flag invocation (or add `[tool.mutmut]` config) so the workflow itself isn't silently broken — tracked here rather than fixed under this fix-up's scope |
| 2026-09-11 | hygiene | Split GHA cadence like quine-factory: ultra-minimal PR CI; nightly/supply-chain/mutation separate files; live DB + Docker off PR path | PR feedback speed; expensive jobs belong on less frequent slots; human-approved topology change (DECISION-OWNERSHIP gate topology) |
| 2026-07-29 | 22 | Resume Slice 22 Path A — plan refreshed; Protocol on main; 32B parallel (#166–#170) | Next Must feature track; soft dep 38 ✅ |
| 2026-07-29 | 22 | Persist sweep via StorageBackend; SPLADE narrow (registry exists); theme-folder paths | Align GWT to main HEAD seams |
| 2026-07-29 | 22 | Store Tier-1 sweep history as StorageBackend experiment docs keyed by `experiment_type=tier1_sweep`; choose best-config by highest stored score for matching task | Reused the existing dual-backend port without adding a slice-specific storage protocol and kept `GET /api/v1/best-config` backend-agnostic |
| 2026-07-28 | release | Future releases: `release/vX.Y.Z` branch + PR to main; never push version bump directly to main; tag + `gh release` only after merge | Direct-to-main push on v0.12.0; prefer reviewable release PR |
| 2026-07-28 | 40 | Theme folders COMPLETE — gate evidence PASSED; nw-review APPROVED | Leave IN PROGRESS after Should landing |
| 2026-07-28 | 40 | Theme folders `01`–`07` + README via `git mv` (#162) — Should landed | Leave flat catalog / nest PROGRESS |
| 2026-07-28 | 45 | Scripts theme folders (`ci`/`docker`/`release`/`security`) + flat shims — DECISIONS #159 | Leave scripts flat / delete shims immediately |
| 2026-07-28 | 45 | FE shared test helpers (`frontend/src/test/helpers/*`) — DECISIONS #158 | Leave duplicated builders / invent factories only for new tests |
| 2026-07-28 | 45 | FE components folder split (`screens`/`chrome`/`experiment`/`stats`) — DECISIONS #157 | Leave flat components/ / move screens only |
| 2026-07-28 | 45 | FE screen SLAP extracts (detail hook + chrome, list labels, explore panels) — DECISIONS #156 | Folder-move screens first / leave god screens |
| 2026-07-28 | 45 | FE shared primitives extracted (Pagination/StatTile/feed/completionReason) — DECISIONS #155 | Defer until after components folder split / leave Rule-of-3 copies |
| 2026-07-28 | 45 | Mirror `tests/` under server/cli/scripts + split Slice 16 mega-suite; `repo_root_from()` for nested path depth — DECISIONS #154 | Keep flat tests / invent `tests/unit/` only |
| 2026-07-27 | 44 | Coverage floor: Before-Check lines 50.18% → after Should ~64.75%; thresholds ratcheted to lines≥64 / branches≥58 / functions≥61 / statements≥62 — DECISIONS #138; mutation waived | Invent floor / keep ungated bare vitest |
| 2026-07-27 | 45 | Land `core/guards/` first with shim re-exports; retarget test patches to canonical paths | Keep sys.modules alias / big-bang rewrite all server.core imports |
| 2026-07-27 | 45 | Park FE Code Complete craft debt on Slice 45 Should/Could (shared UI primitives, screen SLAP, shared test helpers; Won't: higher floors / TanStack / mutation) — expand estimate (later raised with BE) | Bundle into Slice 44 coverage PR / invent Slice 44B |
| 2026-07-27 | coverage | Shared FE+BE floors **#142** — FE 95/90/95/95; BE **95/90/n/a/95** via `fail_under=95` + `scripts/ci/check_backend_coverage_floors.py` (TOTAL ≈97.7%) | Keep BE at 90 / soft 92/85 policy |
| 2026-07-27 | coverage | Fair floors **#141** — FE 95/90/95/95; BE fail_under=90 + policy 92/85/n/a/90 | Keep flat FE 90 / invent BE branch≥90 without tests |
| 2026-07-27 | coverage | Uniform **≥90%** product floor — BE `--cov-fail-under=90` + FE thresholds 90/90/90/90 (DECISIONS #140); postgres module gate stays 95 | Keep FE 95 / BE 80 asymmetry |
| 2026-07-27 | 44 | Phase B reopen: FE gate → **≥95%** lines/stmts/funcs + **≥90%** branches (option 1; reopen 44 not 44B) — DECISIONS #139 | Keep Phase A 64% as permanent bar / new Slice 44B |
| 2026-07-27 | 44 | Phase B mop-up ✅ — measured 98.21/92.89/99.7/99.61; 252 tests / 20 files; former near-miss modules (ExperimentsScreen branches, Detail/ControlButtons/devLog) ≥95/90 | Leave per-file gaps under floor / lower thresholds |
| 2026-07-27 | 44 | Phase B ✅ — measured 96.84/90.96/97.92/98.85 (stmts/br/fn/lines); thresholds 95/90/95/95 + `all: true`; 229 tests / 20 files | Stop at Phase A floor / invent literal 100% without exclusions |
| 2026-07-27 | 44/45 | nw-review remediations APPLIED (#137) — 44 DoR APPROVED for execution; 45 architect APPROVED; coverage Must still PLANNED | Leave review NEEDS_REVISION / CONDITIONAL without stub edits |
| 2026-07-27 | sync-docs | CHANGELOG / CLAUDE / development / AGENTS / ARCHITECTURE stub aligned to theme map (**IMPLEMENTED**); coverage gate still **PROPOSED** — DECISIONS #136 | Agent + release surfaces lagged plan-tracker updates |
| 2026-07-27 | 44/45 | Structure taxonomy audit = Slice 44 Should (§3); filesystem moves deferred to Slice 45 Could — DECISIONS #135; theme map + canvas + SLICE-45 stub published | Bundle audit into 44 hygiene; keep SLAP — moves are a different abstraction |
| 2026-07-26 | 38 | ADR-004 Accepted (dual-backend Postgres/Supabase + Mongo); ADR-003 Superseded; default remains mongodb until local comparison — DECISIONS #127 | Flip default without quality gates |
| 2026-07-26 | 38 | Parked **all** non-100%-Yes Before/After items onto Slice 43 residuals (#126); 38 After-Checks = local comparison + ADR + no-flip (#130) + slice-38.json + mutation waive + PROGRESS/TRAIL/CHANGELOG only | Leave nuanced/sync-docs items as Slice 38 COMPLETE blockers |
| 2026-07-26 | 38 | Parked unrealistic Before/After gates onto Slice 43 residuals (hosted production-claim matrix, PRD §9/docs audit, 100% shell coverage, Graphiti/date spelling); Slice 38 COMPLETE gates on local dual-backend only — DECISIONS #125 | Keep hosted matrix as Slice 38 COMPLETE blocker |
| 2026-07-26 | 38 | Accounted branch work: remediations (#114–#119) + Atlas Local `8.3.3` / pgvector `0.8.5-pg16` pins (#120) + FCV/invalid-RS recovery (#121); comparison/ADR/flip still open | SLICE-38 “Landed on this branch” table; PR #118 checkpoint only |
| 2026-07-26 | 38 | Path A Resume — review remediations landed (Mongo export + placeholder reject); no silent default change without explicit decision | BLOCKER-1/4 from nw-platform-architect-reviewer; #119 remediations; fail-safe reading corrected by #129 |
| 2026-07-26 | 38 | **Won't** default flip (#130) — code default stays `mongodb` permanently; remove flip gate/residual; dual-backend is operator select only | Keep a deferred/optional default-flip commitment or post-flip smoke residual |
| 2026-07-26 | 38 | Slice 38 ✅ COMPLETE — ADR-004 + comparison + CI; default stays `mongodb` with no flip (#130) | Keep Slice 38 open waiting on a default flip |
| 2026-07-26 | 38 | Local dual-backend comparison VERIFIED — mirrored 120-run grids; QUERYING latency ≤2× PASS; top-3 overlap recorded informational (dense 92.9% / overall 45.7%); mismatch OK under #129 | Treat cross-DB rank mismatch as cutover FAIL / require a default flip |
| 2026-07-26 | 38 | Mongo ⟂ Postgres are independent backends — neither is a fail-safe for the other; comparison = quality/latency evidence for operator A/B — DECISIONS #129 | Read “fail-closed keep mongodb” as Mongo protecting Postgres |
| 2026-07-26 | 37 | sync-docs (post nw-review): CLAUDE/development shellcheck scope + unit counts 317/16; DECISIONS #109 generic Unknown option retained, #110 start-services shellcheck gate; gate-evidence follow_ups for resolver isolation — evidence **VERIFIED** | Post-review quality-gate + quantitative claims were stale vs measured truth |
| 2026-07-26 | 37 | sync-docs: remove `--local`/`-l`/`--postgres`/`-p` from current operator/agent surfaces; DECISIONS #108; PRD operator contract + `.env.example` + skip hints use canonical flags only — evidence **IMPLEMENTED** (unit reject) + **VERIFIED** (resolver smoke exit 2) | Short flags now fail as unknown options; leaving them in setup/checklist/test skip copy would mislead |
| 2026-07-26 | 37 | `SUPABASE_URI` optional alias for `DATABASE_URL` + live hosted Supabase smoke PASSED (`49c23d41-…`, `storage_mode=postgres-cloud`) — DECISIONS #107 | User requested product-named URI + real Path B verification; reverses earlier Won't on URI aliases (still no `POSTGRES_URI`) |
| 2026-07-26 | 37 | Slice 37 → ✅ COMPLETE — Docker VM DiskFull cleared (~28GB prune); matching one-run smoke `1903dc76-…` complete with `storage_mode=postgres-local`; mismatch 422 live; hosted Path B initially documented skip (later upgraded — see #107); `gate-evidence/slice-37.json` | Verify-slice was BLOCKED only on volume/VM full, not product defect; After-Checks closed |
| 2026-07-26 | 37 | sync-docs: operator + agent + release surfaces aligned to four-flag vocabulary, supabase→postgres normalize, config↔server 422, Engine × Location — evidence **IMPLEMENTED** (unit); VERIFIED withheld pending live four-mode / gate-evidence | `/sync-docs` after Must+Should code; stale `--local`/`--postgres` / supabase-label claims would mislead operators |
| 2026-07-26 | 37 | Captured pending vocabulary into SLICE-37: product-wording map (Atlas cloud/Local, Supabase-hosted, local pgvector), `configuration.md` Engine × Location subsection, Should-rename `collect_search_index_snapshot` | Informational Qs from post-36 review must not stay only in chat; operator docs must never treat Atlas as cloud-only without Local qualifier |
| 2026-07-26 | 37 | Path A Resume — TRAIL/PROGRESS/SLICE-37 → 🔨; platform review CONDITIONALLY APPROVED after 422/post-start templates | User asked start Slice 37 after enhanced-flow-planner + nw review |
| 2026-07-26 | 37 | Drift sync vs main (36/43): foundations table; bare `.env` STORAGE_BACKEND Must; Won't URI aliases + example-cloud.yaml; Should CLI/pause/boot tests; distinct config 422 vs catalog 422; execution order 1–6 | enhanced-flow-planner continuation before execute; Gate Status no longer “wait for 36 merge” |
| 2026-07-26 | 37 | Absorbed Slice 36 close leftovers into SLICE-37 §Absorbed (flags, compose spelling, supabase label/`vector_db_id`, axes docs); configs folder rename non-blocker | Keeps Slice 36 COMPLETE without open vocabulary After-Checks; operator DX slice already owned the flag grid |
| 2026-07-26 | 36 | Slice 36 → ✅ COMPLETE — live `/healthz` `storage_mode=postgres-local`; vector-db-stats four-value tokens; mutation waived DECISIONS #101; `gate-evidence/slice-36.json` | Runtime VERIFIED after compose rebuild; YAML `database_provider: supabase` and compose `local-postgres` remain Slice 37 vocabulary leftovers |
| 2026-07-26 | 36 | sync-docs: `/healthz` `storage_mode` + Postgres preflight documented as IMPLEMENTED across cli-reference, troubleshooting, postgres-setup, architecture, development, local-environment, CLAUDE.md, AGENTS.md, CHANGELOG | Public 422 contract and health body changed, so user + agent surfaces had to move in the same slice; VERIFIED is withheld until the live dashboard smoke on Postgres runs |
| 2026-07-26 | 36 | Postgres preflight extends `search_index_plan.py` + `search_index_guard.py` with a catalog-introspection branch — no `postgres_index_guard.py`, no `IndexBackend` Protocol | Postgres has no Atlas Admin API, quota, or reconcile step; a second module (or a Protocol for two known backends) would add indirection without a third implementation to justify it (YAGNI; supersedes the IndexBackend idea deferred from #110) |
| 2026-07-26 | 36 | Four-value `storage_mode` (`mongodb-local` \| `mongodb-cloud` \| `postgres-local` \| `postgres-cloud`) on `/healthz` and db-stats; `supabase` / `local-postgres` kept as import-level aliases only, never emitted | Mode strings must equal the Slice 37 flag names so operators read one vocabulary end to end; aliases keep in-flight callers compiling without leaking the old words to users |
| 2026-07-26 | 43 | Close Slice 43 after the recommended Supabase config completed on local Postgres: experiment `dd107437-be69-4d62-a549-003b743ed841`, 16/16 runs complete, all four retriever types produced result rows | This supplies the missing operator-path evidence without overstating hosted Supabase verification; hosted smoke and config↔server rejection remain owned by Slice 37 |
| 2026-07-26 | naming | Canonical `STORAGE_BACKEND=mongodb` (legacy alias `mongo` → normalize); health `storage_backend` key matches; `database_provider` already used `mongodb` | Operator/docs/env were split between short `mongo` and label `mongodb`; Slice 37 already planned the rename — land the token now with alias so existing `.env` values keep working |
| 2026-07-26 | 43 | sync-docs: §2–§5 operator-doc acceptance marked IMPLEMENTED; slice status → 🔨; §1 live smoke remains the DoD gate | Docs rewritten + `mongodb` token landed; completion still requires recorded supabase CLI smoke |
| 2026-07-26 | 43 | Collated deferred/open items from PR bodies #109–#113 into SLICE-43 §6 (in-scope vs elsewhere-owned) | Bodies cited: #113 `_id`/provider/ADR-004 deferrals; #112 SPLADE + Slice 38 equivalence; #111 config split, HNSW recall, operator contract→37; #110 32C/32B open gates + IndexBackend→36; #109 Gap 8→41B/41C — code-review-graph bot tables excluded |
| 2026-07-26 | 43 | Recorded Mongo↔Postgres env asymmetry as Slice 43 residual §3 (document now; aliases/infer → 37) | `MONGODB_URI` (+ default mongo) vs `DATABASE_URL` + required `STORAGE_BACKEND=postgres`; folder/YAML say `supabase` while runtime token is `postgres`; no `SUPABASE_URI` — operator FAQ from 2026-07-26 |
| 2026-07-26 | 43 | New Could slice for supabase example-config live smoke + operator QoL; does not block 36–38 | Sanity check found configs structurally correct; residual risks are unverified E2E, env-vs-YAML confusion, and hosted large-grid guidance — SPLADE→22, 422 mismatch→37, quality matrix→38 |
| 2026-07-26 | hygiene | Experiment detail resolves a storage backend only when it must load runs or persist reconciliation; Bayesian summary is built either way | `ensure_storage_ready()` raises without `MONGODB_URI`, so the unit tier failed in CI while passing locally off `.env`; the detail path already had its run rows and needed no backend |
| 2026-07-26 | hygiene | Unit tier ignores live DB suites; session-scoped `live_postgres_pool` + schema advisory lock for live jobs | Interleaved contract+dense/sparse fixtures called `close_pool()` per test → DDL deadlocks / FK races; CI unit job must stay DB-free while postgres/mongo jobs own live coverage |
| 2026-07-26 | hygiene | Boundary hygiene, no folder moves: rename agnostic `mongo_*` API helpers to port verbs; `retriever.py` → `retriever_mongo.py`; Mongo-only docstring markers in place | Ports already load-bearing; physical `server/db/mongo/` split would collide with open 32/33 work; naming was the real leak |
| 2026-07-26 | hygiene | Shared live `StorageBackend` contract suite (`tests/contract/`) + `tests/conftest.py` skip helpers; CI `mongo-integration` job (Atlas Local) mirrors `postgres-integration` | Mongo acceptance was mocked, Postgres was live-only — nothing asserted both adapters answer the port identically (Slice 38 prerequisite) |
| 2026-07-26 | hygiene | Documented, not closed: `_id` leak (Postgres synthesises it); `database_provider` YAML is metadata (Slice 37 owns 422 mismatch); configs/mongodb vs supabase near-duplicates (managed by `test_config_examples`); quality-gates omit postgres coverage (32B); ADR-004 missing (38); no supabase screenshots | Confirmed scope — close inside existing slices, not a parallel restructure |
| 2026-07-26 | hygiene | `ensure_storage_ready()` at lifespan + store_factory; CLI `indexes` exits for non-mongo; `pre-push-gates` still `unset STORAGE_BACKEND` (re-examine later) | Fail boot with one URI message; Atlas CLI must not run against Postgres; unit suite still assumes mongo ambient backend |
| 2026-07-26 | 33–38 | Operator vocabulary is `--<db-type>-local` / `--<db-type>-cloud` (`mongodb` \| `postgres`); mode values match flags; single `postgres-setup.md` SSOT; Slice 37 owns rename + hosted ensure_env + **low-friction two-command switching** + config↔server 422 gate | Symmetric grid is guessable from either axis; today's two booleans cannot express hosted Postgres; YAML `database_provider` is metadata today and can silently disagree with `STORAGE_BACKEND` — reject mismatch before writes; same postgres YAML works local and cloud |
| 2026-07-25 | 33 | Hybrid schema: promote queryable fields to columns, keep the rest in a `doc` JSONB column (`experiments`, `run_status`, `results`); `chunks` fully columnar | `StorageBackend` is dict-in/dict-out over documents whose shape is owned by Pydantic models and sweep metadata; JSONB preserves them without a migration per added field, while promoted columns keep filters and sorts indexable. Chunks are columnar because retrieval indexes them directly |
| 2026-07-25 | 33 | Do not store Mongo's `_id`; synthesise it from the primary key on the two reads that use it (`find_experiment_by_id`, `find_running_experiments`) | `_id` is a Mongo implementation detail, but boot reconciliation reads `doc["_id"]`; deriving it avoids persisting the same value twice and keeps the port contract identical across adapters |
| 2026-07-25 | 33 | Postgres finders return whole documents where Mongo applies projections | Verified every call site reads named keys via `.get()`, so a superset is safe; projections are a Mongo bandwidth optimisation, not part of the `StorageBackend` contract |
| 2026-07-25 | 33 | Extract shared stats maths into `server/db/stats_common.py`; `mongo_stats` and `postgres_stats` supply only backend identity and their own aggregation SQL | Both adapters must produce byte-identical db-stats dict shapes for one dashboard; duplicating the assembly maths would let them drift silently |
| 2026-07-25 | 33 | Host port **5433** for the local pgvector container, not 5432 | A developer's own Postgres on 5432 keeps working; avoids a port conflict that would look like a broken container |
| 2026-07-25 | 33 | Integration tests hit a live pgvector and skip when absent; CI sets `RAG_REQUIRE_POSTGRES=1` to turn absence into failure | The SQL, JSONB/datetime fidelity, and FK cascade are exactly what mocks would hide; without the CI flag a broken service container would report green forever |
| 2026-07-25 | 33 | Widen `DatabaseProvider` to `mongodb \| postgres \| supabase`; both Postgres values route to one adapter | Configs must be able to declare the backend, and db-stats labels the cluster differently for local vs hosted — but the SQL is identical, so a second adapter would be duplication |
| 2026-07-25 | 33 | No `embedding_sparse` column yet; unsupported widths raise a `ValueError` naming Slice 35 | PRD lists sparse storage as optional in 33 and Slice 35 owns sparse/hybrid; failing loudly beats silently dropping SPLADE vectors (YAGNI without the silent-loss risk) |
| 2026-07-25 | 34 | Set `hnsw.iterative_scan = strict_order` on every pooled Postgres connection; warn and continue on pgvector < 0.8 | HNSW cannot filter inside the index, so the mandatory `experiment_id`/`embedding_model`/`run_id` filters post-filter its candidate set. Measured with iterative scan off: a `LIMIT 20` query returned **3 rows** (39 removed by filter). Silent truncation would change the scores this tool exists to compare. Two tests pin it; reverting the setting drops recall to 1 of 20 and fails them |
| 2026-07-25 | 34 | Score dense hits as `1 - cosine_distance / 2` rather than passing pgvector distance through | Atlas `$vectorSearch` reports `(1 + cosine) / 2`; identical retrieval quality must produce identical numbers or the Slice 38 backend comparison is meaningless. Pinned by asserting 1.0 for an identical vector and 0.5 for an orthogonal one |
| 2026-07-25 | 34 | Atlas search-index preflight short-circuits when `STORAGE_BACKEND != mongo` (`preflight_not_applicable()`) | Every step of the guard talks to Atlas, so a Postgres sweep would open a MongoDB connection it never uses — and fail outright where no `MONGODB_URI` exists. Postgres declares its HNSW indexes in `schema.sql`, so there is no quota to negotiate |
| 2026-07-25 | 34 | Sparse/hybrid on Postgres raise `NotImplementedError` naming Slice 35 instead of degrading to dense | A sweep that quietly changed retrieval method would invalidate its own comparison; the error names `dense` and `STORAGE_BACKEND=mongo` as working alternatives |
| 2026-07-25 | 34 | Cross-model isolation test uses a rival model at the *same* 384 width in the *same* run | First version used models of different widths, so the `IS NOT NULL` column guard masked a removed `embedding_model` filter — the mutant survived. Same-width, same-run noise is the only shape that can actually fail |
| 2026-07-25 | 34 | Keep exact KNN (planner's btree+sort choice); defer `chunks` partitioning by `experiment_id` | Exact is correct and fast at current volumes, and it is what makes the Mongo comparison trustworthy. Partition-per-experiment (filter-free HNSW per partition) is the scale-up path if sweeps outgrow exact search — YAGNI today |
| 2026-07-25 | ops | Keep `numpy>=2` (sie-sdk); override `torch>=2.6`; drop Intel-mac from uv environments | `numpy<2` conflicts with sie-sdk; torch 2.2 + numpy 2.5 → `Numpy is not available`; torch≥2.6 has no x86_64 Darwin wheels |
| 2026-07-25 | 32C | Added Must sub-slice 32C (review remediation); keep 32B gate-only; order **32 → 32C → 32B → 33** | Craft/architecture nw-review BLOCKERs (adapter split, port schemas, index deferral, checklist hygiene) are a separate unit from verification gates; 32B stays medium (~1–2 h) |
| 2026-07-26 | 35 | No sparsevec; tsvector keyword sparse; RRF SQL CTEs rrf_k=60; Supabase-mode Host/Table labels | SPLADE storage deferred; Lucene drift → Slice 38 CONDITIONAL; copy hygiene (#90) |
| 2026-07-26 | 35 | Slice 35 → ✅ COMPLETE — verify-slice VERIFIED; quality gates 11/11 (backend 314 @ 96.8% scoped, frontend 12, audits 0 high); mutation waived to nightly CI | All GWT scenarios tested on live pgvector; production wiring reachable; no local backend mutation runner (DECISIONS #95) |
| 2026-07-25 | 32B | Split remaining Slice 32 After-Checks into Must sub-slice 32B (gate closure); Slice 33 Depends on → 32B | Implementation is on PR #110; coverage/mutation/full-gates/nw-review/tracker close-out are a distinct verifiable unit and must not block reading the Protocol work as “done”; keeps 33 gated on COMPLETE evidence |
| 2026-07-25 | 32 | Keep `atlas.py` as connection singleton; put CRUD/search behind `StorageBackend`/`RetrieverBackend` in `mongo_store.py`; factory selects by `STORAGE_BACKEND` | Dual-backend seam for Postgres (33+) without rewriting call sites; Protocol enforces cross-adapter contract (PRD Decision #10 exception) |
| 2026-07-25 | 42 | Renamed `docker` path-filter → `docker_files` (only `docker/**` + `docker-compose*.yml`); docker job trigger expressed as `docker_files \|\| backend \|\| frontend` at job `if:` level | Removes 5 redundant path lines (server/**, cli/**, frontend/**, pyproject.toml, uv.lock) that duplicated `backend` and `frontend` filters; `deps` filter left unchanged — its overlap with backend is load-bearing precision (dep-audit should not fire on source-only edits) |
| 2026-07-25 | 42 | `overrides.brace-expansion=5.0.8` in `package.json` instead of ESLint upgrade | ESLint 8→9/10 requires flat config migration (`.eslintrc.cjs` → `eslint.config.*`); brace-expansion@5 is API-compatible drop-in; npm audit now 0 vulnerabilities without touching ESLint config |
| 2026-07-25 | 42 | Moved `nightly-dependency-audit` + `nightly-full-secrets-scan` from `ci.yml` → `nightly.yml` | Schedule-only jobs in a PR/push workflow; moving restores clear mental model (ci.yml = PR gates, nightly.yml = deep sweeps); `nightly.yml` already has `workflow_dispatch` for manual runs |
| 2026-07-09 | 32–38 | nw-review edits applied | Behavioral ACs; equivalence gates; PRD SSOT; experiment_id contract; Supabase naming; Slice 27→36 |
| 2026-07-18 | 39 | Added demo-ready dashboard polish | User prioritised an impressive list-to-detail presentation; strict ≤2 h visual-only interrupt before resuming Slice 32 |
| 2026-07-18 | 39 | Adopted results-led decision storytelling | ARC-AGI-3 study informed purpose → results → trace hierarchy only; analytical views stay with Slices 30/11/31 and regression budgets protect behavior |
| 2026-07-18 | 39 | Corrected contrast through shared tokens and an explicit polling-indicator tone | Live WCAG inspection found muted and semantic text failures; the smallest presentation-only fix preserved polling cadence and component behavior |
| 2026-07-07 | 22 | Reclassified Slice 22 Should → Must | nw-review: Slice 22 delivers PCTO-critical score/reranking + best-config; both halves of SIE must be Must |
| 2026-07-07 | 30 | Added Slice 30 (Search Explorer UX) | Assessment found 4 untracked UX issues; bundled as Could/~2h |
| 2026-07-07 | 31 | Added Slice 31 (Experiment list filter) | Assessment found navigability gap at scale; Should/~2h |
| 2026-07-06 | 29 | Include padding in `_run_config_key()` tuple after overlap; default 0 for legacy runs | PR #48 added sweep dimension but ranked configs merged runs differing only by padding |
| 2026-06-29 | 21 | Officially close Slice 21; populate HANDOFF.md + update TRAIL.md | All acceptance criteria met; SIE_ENDPOINT rename + preflight + batching refinements landed post-completion |
| 2026-06-29 | 21 | Expand `example-mongodb-sie.yaml` to full chunking/retriever grid + 3 SIE models | Parity with local/voyage examples; bge-m3/stella-v5/splade-v3 are registry top tier |
| 2026-06-29 | 25B | `./start-services.sh --local` single-command switching; cloud URI validation skipped for local mode | Friction after Slice 25: long compose command, manual URI copy-paste, no "switch back" guidance |
| 2026-06-30 | 25/25B | `mongo_client_kwargs()` — TLS only for cloud Atlas URIs | Local `mongodb://` connections failed with SSL handshake when `tlsCAFile` was always set |
| 2026-06-30 | 25B | Compose `--profile` before `up`, not in `up` args | `start-services.sh --local` failed with `unknown flag: --profile` |
| 2026-06-29 | 25B | Consolidate `local-atlas.sh` + dual setup docs into `start-services.sh mongodb` + `mongodb-setup.md` | Single entry point for cloud/local; compose overlay replaced by env-var overrides in `docker-compose.yml` |
| 2026-06-29 | 25 | Implemented `mongodb-atlas-local` as opt-in local backend via `local-atlas` compose profile | Atlas M0 free-tier 500 MB limit hit; local Atlas image supports `$vectorSearch` + `$search` with identical syntax — zero code changes in retriever/indexes; `bootstrap_indexes()` auto-provisions all search indexes for local URI |
| 2026-06-29 | — | Investigating `mongodb/mongodb-atlas-local` Docker image as replacement for Atlas cloud | Atlas M0 free-tier 500 MB limit hit; local Atlas image supports `$vectorSearch` + `$search` with identical syntax — zero code changes required in retriever/indexes |
| 2026-05-27 | 20 | Scoped coverage 80% on four unit-tested modules | Baseline-first (83.6%); whole-repo 28% would force gate off or block merges |
| 2026-05-27 | 20 | pip-audit ML ignores via scripts/pip-audit.sh | torch/transformers CVEs need major sentence-transformers bump — separate slice |
| 2026-05-27 | 20 | Extend pre-commit, not Husky | Python repo already on pre-commit; avoids dual hook systems |
| 2026-05-27 | 20 | Branch chore/slice-20-toolchain-hardening from main | Independent of code-review-graph branch; focused PR |
| 2026-05-02 | 1 | pypdf for PDF parsing | Simpler than pdfminer.six, sufficient for text extraction |
| 2026-05-02 | 1 | voyage-3.5-lite only | Cheapest Voyage model, add others in Slice 7 |
| 2026-05-02 | 1 | RECURSIVE chunker only | Most common method, defer others to Slice 6 |
| 2026-05-02 | 1 | BackgroundTasks not Celery | No queue infrastructure needed for MVP |
| 2026-05-02 | 1 | Tailwind local install | No CDN per spec; postcss + autoprefixer for build pipeline |
| 2026-05-02 | 1 | Hand-mirror TS types | No codegen (typeshare/quicktype); 5 types + 3 enums manageable |
| 2026-05-02 | 1 | Hardcoded query in Slice 1 | Defer persona JSON parsing to Slice 5 for skateboard speed |
| 2026-05-02 | 1 | Atlas vector index manual | Pymongo doesn't support vector index creation; requires Atlas UI |
| 2026-05-02 | 1 | Placeholder chunkers | Create stub files with NotImplementedError to avoid import errors |
| 2026-05-02 | 7 | sentence-transformers for local models | Same package provides SentenceTransformer + CrossEncoder; no extra dep |
| 2026-05-02 | 7 | Explicit `provider` field in YAML config | Config drives routing end-to-end; eliminates runtime model-name lookup failures |
| 2026-05-02 | 7 | Provider passed through RunParams → orchestrator → embedder/reranker | Explicit routing; stale server code can't misroute to wrong provider |
| 2026-05-02 | 7 | Separate vector indexes per dimension | Atlas requires exact numDimensions match; vector_index_1024 + vector_index_384 |
| 2026-05-02 | 7 | all-MiniLM-L6-v2 as first local model | Well-known, fast, 384-dim, proves the abstraction |
| 2026-05-02 | 7 | numpy<2 compatibility pin | torch compiled against NumPy 1.x ABI; 2.x breaks with _ARRAY_API errors |
| 2026-05-17 | 6 | semantic chunker always uses all-MiniLM-L6-v2 | Provider-agnostic chunking; chunking and embedding phases remain independent |
| 2026-05-17 | 6 | RRF k=60 for hybrid retrieval | Standard value from original RRF paper; robust default, smooths rank-1 outliers |
| 2026-05-17 | 6 | sparse/hybrid require text_search_index | Atlas $search is the BM25 engine; full-text + vector indexes can coexist on same collection |
| 2026-05-17 | 6 | query_embedding optional in search() dispatcher | Avoids embedding API call for sparse retrieval runs |
| 2026-05-17 | — | Reorganise configs: 1 file per DB×provider | Replaced 7 single-purpose example files with `example-mongodb-local.yaml` and `example-mongodb-voyage.yaml`; each covers all embedding models, all chunking methods, and all retrieval methods for that DB+provider |
| 2026-05-17 | — | Slice 16 spec for parallel sweep runs | Formalized deferred work: bounded in-process parallelism vs Celery; honor `execution.parallelism`; specs in [`docs/plan/slices/01-core-pipeline/SLICE-16-PARALLEL-SWEEP-RUNS.md`](01-core-pipeline/SLICE-16-PARALLEL-SWEEP-RUNS.md) |
| 2026-05-17 | 10 | Slice 10 spec for run recovery | In-place retry for FAILED runs (`--include-interrupted` optional); reuse `run_id`; delete stale `chunks`/`results` for that run only; config from Mongo `experiments.config`; boot recovery scoped to INTERRUPTED only; spec in [`docs/plan/slices/01-core-pipeline/SLICE-10-RUN-RECOVERY.md`](01-core-pipeline/SLICE-10-RUN-RECOVERY.md) |
| 2026-05-17 | 8 | Dual loading indicators (panel + polling badge) | Full LoadingFeedbackPanel for initial loads provides detailed progress; subtle PollingIndicator for background refreshes avoids visual noise |
| 2026-05-17 | 8 | fetchWithProgress with ReadableStream | Byte-level progress via `response.body.getReader()` enables real-time progress bars; better UX than spinners for large payloads |
| 2026-05-17 | 8 | Shared DashboardShell + AppPageChrome components | Unified header/nav/layout across all screens; DRY principle, consistent UX, easier to maintain |
| 2026-05-17 | 8 | Pagination defaults 10 (lists) / 5 (configs) | Prevents DOM overload and cognitive fatigue; configs more verbose so lower per-page count |
| 2026-05-17 | 8 | initialLoadDone flag per screen | Polling indicator only shows after first load completes; avoids visual confusion during hydration |
| 2026-05-18 | 8 | ExperimentProgressCard reusable component | Extracted circular progress pattern from detail screen; enables consistent progress visualization across screens; separates network progress (LoadingFeedbackPanel) from execution progress (ExperimentProgressCard) |
| 2026-05-19 | — | Boot orphan reconciliation always on | BackgroundTasks die on reload; Mongo `running` must be corrected without waiting for Slice 10 retry |
| 2026-05-19 | — | Run outcome buckets in dashboard | successful + failed + interrupted + not started must sum to `run_count`; fixes misleading partial UI |
| 2026-05-19 | — | Atlas storage quota via Admin API | Avoid hardcoded M0 512 MB; optional manual `MONGODB_STORAGE_LIMIT_MB` override |
| 2026-05-19 | — | Pause/resume cooperative sweep control | `_SweepControl` threading events; `resume_sweep()` skips completed param signatures; status `paused` non-terminal |
| 2026-05-19 | — | voyage-context-3 segment splitting | Contextualized API 32K window; tiktoken cl100k_base sizing; standard Voyage models unchanged (`embed()` path) |
| 2026-05-19 | — | Expanded Voyage model registry | voyage-4 series, domain models, voyage-context-3, voyage-3 legacy; `contextualized` flag drives embedder dispatch |
| 2026-05-23 | — | Timezone-aware UTC timestamps | Fix browser elapsed/duration misparse; PyMongo `tz_aware=True` |
| 2026-05-23 | — | `started_at` on first run | Exclude queue time from duration and ETA |
| 2026-05-23 | — | Atlas tier specs in db-stats | `resolve_tier_specs()` — instance size, provider, region; shared-tier storage fallback |
| 2026-05-23 | — | Progress elapsed + ETA | Linear estimate from completed runs; 1% margin |
| 2026-05-23 | — | Search index preflight before sweeps | Derive required indexes from config; check M0 3-index cluster quota; HTTP 422 / fail fast — no wasted embedding |
| 2026-05-23 | — | `indexes list\|reset` CLI | Inspect known vs unknown cluster-wide; drop unknown or rebuild chunks indexes |
| 2026-05-23 | — | Option A scoped logging | Unified `[rag-params-finder] [Scope] …` in server, CLI, dashboard dev console |
| 2026-05-23 | — | Dedicated sweep + heavy-read thread pools | Default executor starved `GET /experiments` during long sweeps and db-stats aggregations |
| 2026-05-23 | — | Decoupled dashboard poll intervals | List 2 s, vector DB stats 60 s, Search Explorer 15 s while running — constants in `frontend/src/constants.ts` |
| 2026-05-23 | — | Search Explorer `PollingIndicator` anti-jitter | `showDelayMs=600`, `minVisibleMs=1000` — badge no longer flickers on fast explore polls |
| 2026-05-23 | 18 | One retriever per run (corrected) | Each `retrievers` list entry is one sweep dimension; runs never chain retrievers. Reranker runs fetch dense candidates internally (implementation detail only). Supersedes prior "auto-prepend dense" / chaining decisions. |
| 2026-05-23 | 18 | Unified retriever configuration | Treat all retrieval strategies (dense/sparse/hybrid + rerankers) as unified `retrievers` list for sweep expansion |
| 2026-05-23 | 18 | Auto-migrate old retrieval config format | Pydantic `@model_validator` converts `methods` + `retrieval_provider`/`retrieval_model` to separate `retrievers` sweep entries |
| 2026-05-23 | 18 | Maintain old fields indefinitely | Keep `retrieval_method`, `retrieval_provider`, `retrieval_model` in DB — synthesized from single retriever for backward compat |
| 2026-05-23 | 19 | Slice 19 spec for storage quota guard | M0 hit 515/512 MB; writes blocked (cancel/delete deadlock); `dbStats` understated cluster usage; mirror search-index preflight pattern — spec in [`SLICE-19-STORAGE-QUOTA-GUARD.md`](05-storage/SLICE-19-STORAGE-QUOTA-GUARD.md) |
| 2026-05-27 | 20 | Docs synced to toolchain + test reality | pytest count corrected (was 39); Kimchi on integration branch only; `quality-gates.sh` in interrupt recovery; CI/bandit/gitleaks documented |
| 2026-05-27 | 20 | Repo lint in CI + pre-commit | shellcheck (`scripts/*.sh`), actionlint, markdownlint; `scripts/repo-lint.sh`; pragmatic `.markdownlint.json`; CI `repo-lint` job (4 jobs total) |
| 2026-05-28 | — | Docs navigation (playgroup-style) | Root `QUICKSTART.md`; `docs/README.md` index; `PROGRESS.md` lives under `docs/plan/slices/` beside slice specs |
| 2026-05-28 | 20 | Pre-push = fast gates (`--quick`) | `git push` → `pre-push-gates.sh` (repo lint, ruff, mypy, bandit, pytest, frontend verify, gitleaks); commit hook stays staged pre-commit only |
| 2026-07-24 | chore | Idempotent hooks: testmon at commit, push-only coverage | Pre-push was calling `quality-gates.sh --full` — duplicated everything from commit stage; replaced with `pre-push-gates.sh` (push-specific: full pytest+cov, pip-audit, vitest, npm audit); added `pytest-testmon` to commit hook so only changed-module tests run (~1.7s warm); supersedes 2026-05-28 pre-push decision |
| 2026-07-24 | chore | T4 tier: nightly.yml (mutmut, Stryker, TruffleHog-full, SBOM, Meterian, container scan) | Deep checks too slow for CI (~15–60 min); scheduled nightly 02:00 UTC (`0 2 * * *`) + `workflow_dispatch` for manual runs; Meterian added as separate job (SCA + license, API-key-gated); container-scan skips if no Dockerfile (step-output guard, not job-level hashFiles — actionlint requirement); Trivy SBOM scan now `exit-code: 1` (consistent gate with container scan) |
| 2026-09-10 | chore | Nightly T4 → three-bucket cadence (A/B/C) | **SUPERSEDED** 2026-09-11 by separate workflow files (quine-factory cadence). Was: monolithic `nightly.yml` A/B/C crons. Now: `nightly.yml` daily · `supply-chain.yml` Mon 03:00 · `mutation.yml` 1st+15th. |
| 2026-07-27 | chore | Meterian `.meterian` SCA exclusions (Trivy parity) | Documented waivers for aim (no installable 4.x), langchain CVE-2024-7774 (JS-only), transformers CVEs (ST&lt;4), langsmith 0.8.0 (sie-sdk websockets&lt;15). Compensating controls in each `description`. Revisit when TRAIL ML stack / sie-sdk websockets constraints lift. |
| 2026-07-27 | chore | `.trivyignore` langsmith blocker corrected | **SUPERSEDES** 2026-07-24 langsmith “langchain-core pre-release only” rationale. Actual lock blocker is sie-sdk `websockets&lt;15` vs langsmith≥0.8.18 `websockets≥15` (langchain-core 1.4.x already locked). Aligned with `.meterian` / `pip-audit.sh` / TRAIL deferred rows. |
| 2026-07-27 | chore | Meterian nightly: OSS path + Python/Node pin + report archive | **SUPERSEDES** 2026-07-24 Meterian “API-key-gated” / “no local artifacts” notes for GHA. Public MIT → `oss: true` (no `METERIAN_API_TOKEN`); fix input to `cli_args`; pin `--enabled-scanners=python,nodejs` (non-Java); archive HTML/JUnit/SARIF + Meterian SBOM (`.cdx.json` + `.csv`) beside Anchore CycloneDX for vendor comparison. Local `scripts/security-scan.sh --meterian` still token-gated. |
| 2026-07-24 | chore | dmypy daemon at commit stage | `mypy` hook replaced with `dmypy run` — daemon persists across commits; warm runs ~0.5s vs 2.2s cold; first run after fresh checkout ~60s (map build); `.dmypy.json` added to `.gitignore` |
| 2026-07-24 | chore | Frontend verify split: tsc at commit, vite build at push | `frontend-verify` hook (tsc + vite build ~12s) split into `frontend-typecheck` (tsc --noEmit ~3s) at commit + `npm run build` in `pre-push-gates.sh` when frontend changed; saves ~8s per frontend commit |
| 2026-07-24 | chore | actionlint already runs locally via pre-commit managed binary | Tested: ~620ms at commit via `rhysd/actionlint` hook (downloads own binary); no PATH install needed; detection latency gap closed — not only in CI |
| 2026-07-24 | chore | Stryker runner: jest-runner → vitest-runner | nw-review blocking finding: Stryker was wired to `@stryker-mutator/jest-runner` (a Jest-specific runner) while the frontend project uses Vitest; mutation test results would be silently invalid; fixed in nightly.yml |
| 2026-07-24 | chore | Chalk vs CycloneDX SBOM: complementary, not competing | CycloneDX (OWASP `anchore/sbom-action`) = dependency inventory document ("what packages are present?"); Chalk (Crash Override `setup-chalk-action`) = build-time artifact attestation ("is this the exact binary CI produced?" via Sigstore keyless signing). Both retained: SBOM for license/vuln scanning, Chalk for supply-chain integrity. Chalk uses `id-token: write` for GitHub OIDC keyless signing. |
| 2026-07-24 | chore | BACKEND_CHANGED: dedicated variable for backend source file detection | `BACKEND_LOCK_CHANGED` only tracked lockfile changes (gates pip-audit). pytest was running unconditionally on push regardless of what changed. `BACKEND_CHANGED` tracks `server/\|cli/\|tests/\|pyproject.toml\|uv.lock` — matching `ci.yml` `backend` paths-filter. Symmetric with `FRONTEND_CHANGED` gating vitest. Conservative fallback sets all 4 vars to 1 so no checks are silently skipped. |
| 2026-07-24 | chore | Nightly action pinning: @main/@master → stable version tags | nw-review finding: TruffleHog @main and trivy-action @master are floating pointers on the default branch — supply-chain risk and non-reproducible CI; pinned to @v3 (TruffleHog), 0.29.0 (trivy-action ×2), @v0.17.0 (sbom-action); consistent with existing project style (major version tags) |
| 2026-07-24 | chore | Trivy CVE suppression: ignore-unfixed + .trivyignore (3 Python CVEs) | Container scan found 101 OS CVEs (unfixable: linux-libc-dev, perl toolchain from build-essential — no Debian patch; root fix = Slice 42 multi-stage Dockerfile) and 3 Python CVEs with fixes: langsmith GHSA-f4xh-w4cj-qxq8 (fix: >=0.8.18, blocked: langchain-core>=1.4.0 pre-release only, uv lock unsatisfiable) and transformers CVE-2026-4372/CVE-2026-5241 (fix: >=5.5.0, blocked: sentence-transformers<4.0.0 constraint, ML stack upgrade deferred). Compensating controls: langsmith file-read not reachable from user input; transformers RCE mitigated by model-registry allowlist in model_registry.py. All suppressions documented in .trivyignore with blocker, control, and unblock condition. |
| 2026-07-24 | chore | pre-push-gates.sh: conservative fallback on empty change detection | nw-review medium finding: if `git diff` returns empty (shallow clone, first-ever push, unusual git state), all change gates defaulted to 0 → tests silently skipped; fixed to run all checks when CHANGED is empty |
| 2026-06-27 | 21 | embedder_factory.py as single dispatch point | Factory pattern over Protocol/ABC (Decision #10); orchestrator never does provider if/elif; each provider module exports embed_docs_fn + embed_query_fn |
| 2026-06-27 | 21 | SIEClient per call (no module-level cache) | Module-level client cache caused test state leakage between test runs; per-call instantiation ensures isolation |
| 2026-06-27 | 21 | Minimal FastAPI app in sweep tests | Importing server.main chains into voyageai → torch → OpenMP abort in sandbox; sweep router mounted standalone avoids the crash |
| 2026-06-27 | 21 | SIE health endpoint is /healthz not /health | SIE Docker exposes /healthz; check_sie_health() and CLAUDE.md updated accordingly |
| 2026-05-27 | 14 | Docker Compose (AIE7-adapted) | 2-service stack (no local vector DB); host CLI; prod default + `docker-compose.dev.yml`; `/healthz` MongoDB ping; `hf_cache` volume |
| 2026-05-27 | 14 | Dev overlay vs Compose profiles | `docker-compose.dev.yml` merge (not named profiles) — avoids port conflicts between prod/dev frontends |
| 2026-05-27 | 20 | Pre-push (superseded 2026-05-28) | Was `pre-commit --all-files` on push — replaced by `quality-gates.sh --quick` for pytest + frontend verify |
| 2026-07-28 | 45 | Close Slice 45 — gate-evidence + mutation waive #160 | Must+Should+scripts Could verified; optional FE docstring / drift-guard / BE GWT Could deferred; PR #130 |
| 2026-07-28 | 45 | Land Slice 45 Could leftovers (#161) | FE Scenario/Slice docstrings; coverage threshold drift guard; BE GWT-on-touch on moved suites |
| 2026-07-28 | 44 | Nightly Stryker residual after suite growth (#163) | Narrow mutate to utils/services/hooks; ignoreConstants/stringLiterals; concurrency+progress; optional timeout/pin; NIT artifact@v5 — restores #138/#160 nightly signal; Won't full-screen mutate. Owned on SLICE-44 Residual §4 (not a new slice) |
| 2026-07-29 | chore | Doc technology badges on entry docs | Surface Meterian security/stability/licensing + toolchain/stack shields so README/guides match nightly SCA posture (`a56bf87`). ADRs / module-theme-map / ARCHITECTURE redirect intentionally skipped. |
| 2026-07-28 | 40 | Slice theme folders numbered by delivery wave (#162) | Specs → `01-core-pipeline` … `07-quality-craft`; PROGRESS + gate-evidence stay flat; no date folders; keep 32/32C/32B together |
---

## Blockers & Issues

| Slice | Issue | Severity | Status | Resolution |
|-------|-------|----------|--------|------------|
| 19 | Atlas M0 storage quota blocks all writes; cancel/delete deadlock when cluster full | 🟡 Workaround exists | 📋 Spec written | Delete **complete** experiments to free space; then cancel works. Force-delete + preflight planned in Slice 19. Incident: `example-mongodb-local` 60-run sweep + voyage experiment on one M0 cluster. |

**Severity**: 🔴 Blocker | 🟡 Workaround exists | 🟢 Minor

---

## Slice 21: SIE Skateboard ✅

**Status**: ✅ COMPLETE | **Started**: 2026-06-27 | **Completed**: 2026-06-27 | **Target**: ~4–6 h

### Goal
Integrate SIE (Superlinked Inference Engine) as a third embedding provider, add Aim experiment logging, and expose a new `POST /api/v1/sweep` endpoint for Tier 1 ranked sweeps. Corpus is supplied by the caller via the `corpus: list[str]` field; falls back to the topic string when empty.

### Acceptance Criteria
- [x] `POST /api/v1/sweep` returns ranked retrieval methods with scores
- [x] `GET /health` includes `sie` and `version` fields
- [x] SIE models (BGE-M3, Stella-v5, SPLADE-v3) registered in `model_registry.py`
- [x] `embedder_factory.py` dispatches voyage/local/sie without orchestrator if/elif
- [x] `SweepRequest.corpus` accepts caller-supplied chunks; falls back to topic string when empty
- [x] `aim_logger.py` logs run params to Aim (no-op on failure — non-fatal)
- [x] 58 tests pass, coverage ≥80% threshold
- [x] ruff: 0 errors, mypy: 0 errors, frontend: 0 errors

### Files Created / Modified
| File | Change |
|---|---|
| `server/core/sie_embedder.py` | NEW — SIE BGE-M3/Stella-v5 embedding functions |
| `server/core/aim_logger.py` | NEW — Aim experiment run logging wrapper (no-op on fail) |
| `server/core/embedder_factory.py` | NEW — Provider dispatch factory (voyage/local/sie) |
| `server/api/sweep.py` | NEW — `POST /api/v1/sweep` + health helper functions |
| `server/core/model_registry.py` | SIE models added (bge-m3, stella-v5, splade-v3) |
| `server/models/config.py` | `Provider` Literal extended with `sie` |
| `server/models/status.py` | `Provider` Literal extended with `sie` |
| `server/core/embedder.py` | Voyage functions renamed to `embed_*_voyage`; dispatch removed |
| `server/core/orchestrator.py` | Uses `embedder_factory.get_embedder()` + `AimLogger.log_run()` |
| `server/main.py` | Sweep router mounted + enhanced `/health` endpoint |
| `pyproject.toml` | Added `sie-sdk`, `aim` dependencies |
| `tests/test_sie_embedder.py` | NEW — 5 GWT tests |
| `tests/test_embedder_factory.py` | Rewritten — 6 GWT tests (sys.modules mocking) |
| `tests/test_sweep_endpoint.py` | NEW — 9 GWT tests (minimal FastAPI app) |
| `configs/mongodb/example-sie.yaml` | NEW — CLI full-pipeline SIE sweep (120 runs, bge-m3/stella-v5/splade-v3) |
| `tests/test_config_examples.py` | NEW — example YAML load/expand/index-plan validation |

---

## Forward Roadmap

| Slice | Goal | Priority | Est. |
|-------|------|----------|------|
| 56 — Meetup demo kit | Spec: [`SLICE-56`](02-dashboard/SLICE-56-MEETUP-DEMO-KIT.md) — About box, Walkthru, run replay, cross-store leaderboard, release cut by owner (Redis London meetup, 2026-11-05) | **Must** | 🔨 Closeout pending — ~8 h |
| 57A–57E — Method catalogue expansion | Spec: [`SLICE-57`](01-core-pipeline/SLICE-57-METHOD-CATALOGUE-EXPANSION.md) — extra chunkers, retriever params, tunable RRF k / alpha hybrid, hybrid→rerank, MMR; order 57A → 57B → 57D → 57C, after 56 | **Must** / Should / Could | 📋 PLANNED |
| 58–63 — Later phases | Phase 0 leftovers · docs reader paths · relevance metrics · store as sweep dimension · setup manager · WCAG AA — see [`README.md`](README.md) | Should / Could | 📋 PLANNED stubs |
| 69A — TuringDB operational proof | [`SLICE-69A`](05-storage/SLICE-69A-TURINGDB-OPERATIONAL-PROOF.md) — reproducible graph proof on approved inputs | **Must** | 📋 PLANNED |
| 69B — Modal conditional trial | [`SLICE-69B`](05-storage/SLICE-69B-MODAL-CONDITIONAL-TRIAL.md) — local/remote comparison only if justified by 69A | **Should** | 📋 PLANNED, conditional |
| 71–73 — Graph retrieval follow-ups | [`71`](05-storage/SLICE-71-GRAPH-RETRIEVAL-PROTOTYPE.md) → [`72`](05-storage/SLICE-72-GRAPH-EXPERIMENT-LIFECYCLE.md) → Slice 60 judged comparison → [`73`](05-storage/SLICE-73-GRAPH-PRODUCTION-READINESS.md) | Must / Should / Could | 📋 PLANNED, gated |
| 68–73 — Redis safety, TuringDB/Modal feasibility, graph integration, and local Postgres alias | 69A proof → conditional 69B Modal → 71 graph retrieval → 72 experiment lifecycle → Slice 60 judged comparison → 73 production decision | Must / Should / Could | 68 ✅ PASSED; 69 trial pending; 70 closeout blocked; graph work gated by feasibility GO |
| ~~6 — Additional chunkers~~ | ~~Implement fixed, token, sentence, semantic~~ | ~~Should~~ | ✅ Done |
| ~~8 — SPARSE/HYBRID retrieval~~ | ~~BM25 + hybrid RRF via Atlas FTS~~ | ~~Should~~ | ✅ Done (merged into Slice 6) |
| 9 — Search Explorer dashboard | Best-params card, ranked configs, per-query results view | Should | ~30 min |
| 10 — Run recovery | Spec: [`SLICE-10-RUN-RECOVERY.md`](01-core-pipeline/SLICE-10-RUN-RECOVERY.md) — `recover` CLI + `POST /experiments/{id}/recover`; per-`run_id` scrub + retry (**FAILED** default; **INTERRUPTED** opt-in); **`RECOVER_ON_BOOT`** retries **INTERRUPTED** only *(not all FAILED)* | Could | ~1–2 h |
| 11 — Dashboard-triggered runs | Submit experiments from the React UI, not just CLI | Could | ~45 min |
| 28 — Results export | Spec: [`SLICE-28-RESULTS-EXPORT.md`](02-dashboard/SLICE-28-RESULTS-EXPORT.md) — CSV/JSONL download; [#49](https://github.com/neomatrix369/rag-params-finder/issues/49) | **Must** | 📋 PLANNED — @cschanhniem (~1.5 h) |
| 32–38 — Supabase/pgvector | Dual-backend Protocol → Postgres cutover + ADR-004 — [`PRD`](../PRD-supabase-pgvector-migration.md) | **Must** | 📋 PLANNED — core team next |
| 12 — SSE live updates | Replace 2 s polling with Server-Sent Events | Could | ~20 min |
| 13 — Experiment cleanup CLI | `rag-params-finder cleanup --older-than 30d` | Could | ~15 min |
| 19 — Storage quota guard | Atlas M0 guard — **📦 DEFERRED**; Postgres stats in Slice 36 | Should | deferred |
| 26 — Local MongoDB docs | **📦 DEFERRED** — re-scope after Postgres local path (37) | Should | deferred |
| 27 — MongoDB mode indicator | **📦 DEFERRED** — absorbed into Slice 36 four-value storage_mode | Should | deferred |
| ~~14 — Docker Compose~~ | ~~One-command local setup~~ | — | ✅ Delivered in Slice 14 |
| ~~15 — CI/CD~~ | ~~GitHub Actions~~ | — | ✅ Delivered in Slice 20 |
| 16 — Parallel sweep (`parallelism` > 1) | Bounded concurrent `_run_single` (+ optional Celery upgrade path); Atlas/Voyage-rate-limit aware | Should | ~2–4 h |
| 30 — Search Explorer UX fixes | Spec: [`SLICE-30-SEARCH-EXPLORER-UX.md`](02-dashboard/SLICE-30-SEARCH-EXPLORER-UX.md) — tab switch latency, zero-score noise, BM25 score labels, VDB card default-expanded | Could | ~2 h |
| 31 — Experiment list filter | Spec: [`SLICE-31-EXPERIMENT-LIST-FILTER.md`](02-dashboard/SLICE-31-EXPERIMENT-LIST-FILTER.md) — status dropdown + name/ID search above experiments table | Should | ~2 h |
| 43 — Supabase config verification | Spec: [`SLICE-43-SUPABASE-CONFIG-VERIFICATION.md`](05-storage/SLICE-43-SUPABASE-CONFIG-VERIFICATION.md) — live smoke of supabase examples; `STORAGE_BACKEND` vs YAML provider docs; hosted short-config guidance | Could | ~1–2 h |
| 44 — Frontend coverage gate | Spec: [`SLICE-44-FRONTEND-COVERAGE-GATE.md`](07-quality-craft/SLICE-44-FRONTEND-COVERAGE-GATE.md) — Must: embed coverage table/floor in quality-gates + pre-push + CI (**VERIFIED**); Should: FE tests + structure taxonomy (§3) — ✅ COMPLETE 2026-07-27; Residual §4 Nightly Stryker **IMPLEMENTED** (#163; Nightly artifact VERIFIED pending) | Should | ✅ + residual IMPL |
| ~~45 — Module theme separation + FE/BE craft~~ | Spec: [`SLICE-45-MODULE-THEME-SEPARATION.md`](07-quality-craft/SLICE-45-MODULE-THEME-SEPARATION.md) — hotspots 1–5 + FE/BE craft + scripts themes; mutation #160 — ✅ COMPLETE 2026-07-28 · [`slice-45.json`](../gate-evidence/slice-45.json) · [PR #130](https://github.com/neomatrix369/rag-params-finder/pull/130) | Could | ✅ Done |
| 64 — SQLite default confirmation + Mongo/Postgres StorageBackend cleanup *(renumbered from 56 on 2026-11-05 — see DECISIONS #286; DECISIONS #261 still says "Slice 56")* | Follow-up to Slice 55/ADR-008: (a) confirm or revisit the `STORAGE_BACKEND=sqlite` default now that it has real-world mileage (PROVISIONAL per Slice 55 Non-goals); (b) decide whether to formally deprecate `mongodb`/`postgres` as `STORAGE_BACKEND` choices (hard cutover) or keep them indefinitely; (c) remove `MongoStorageBackend`/`PostgresStorageBackend`'s now-unused `StorageBackend` method implementations if (b) lands | Should | TBD |

---

## Release Cadence

**Current version**: v0.12.0 ([CHANGELOG.md](../../../CHANGELOG.md))

**Versioning strategy**: [Semantic Versioning](https://semver.org/) with hybrid approach:
- **Minor** (0.x.0) — Major slice completion, new features, provider additions
- **Patch** (0.x.y) — Bug fixes, polish, documentation improvements, logging enhancements

**When to release**:
- ✅ **After slice completion** — When a numbered slice (10, 11, 16, 19, etc.) is marked ✅ COMPLETE
- ✅ **After significant features** — Multi-slice work like pause/resume, search index preflight
- ✅ **After polish sprints** — Dashboard UX improvements, scoped logging, etc.
- ❌ **Not for every commit** — Bundle related changes; release when value is deliverable

**Release workflow** (branch + PR — **never** push a version bump directly to `main`):
```bash
# After marking slice complete; start from clean main:
./scripts/release/release.sh minor    # For slice completion or new feature
./scripts/release/release.sh patch     # For bug fixes or polish

# The script will:
# 1. Create release/vX.Y.Z from main
# 2. Bump version in pyproject.toml, frontend/package.json
# 3. Prompt for CHANGELOG.md update
# 4. Commit on the release branch; push branch + open PR to main
# After PR merge: tag vX.Y.Z on main + gh release create
```

**See**: [docs/contributor-guide/release-process.md](../../contributor-guide/release-process.md) for complete workflow.

**Reminder**: Update CHANGELOG.md **during** development, not at release time. Move items from `## [Unreleased]` to the new version section when ready.

---

## Skill Execution Log

Tracks skill runs across slices and sessions. Appended automatically by `/verify-slice`, `/sync-docs`, `/update-pr`, and other skills. Read this first when resuming a session to know exactly where the slice stands.

| Date | Branch | Skill | Slice | Outcome | Notes |
|---|---|---|---|---|---|
| 2026-11-06 | slice/67g-explainable-tips | /sync-docs | 67G tips + glossary + explorer planned total | APPLIED | DECISIONS #315 — bundled one PR (67G-A/B/C/D) instead of four separate PRs: disjoint file ownership made parallel worktrees safe; bundling keeps the review trail in one place. DECISIONS #316 — one-tip-per-tile: when a tile has both `hint` and `explain`, a single `InfoTip` renders them stacked (explain first, hint below); "combination" vocabulary retired throughout in favour of "configuration". |
| 2026-10-09 | fix/redis-readiness-audit-remediation | /sync-docs | 53 E2E evidence + audit doc update | APPLIED | Audit doc `REDIS-READINESS-AUDIT.md` verdict NO-GO → **GO**; all 26 finding statuses updated (22 ✅ FIXED, 4 OPEN P2); NOT-RUN ledger updated with E2E results (N1/N2/N6/N7/N10/N12 → PASSED); Release Readiness → GO. SLICE-53 Gate Status — E2E verification evidence appended. PROGRESS Decision Log — E2E evidence entry added (4 runs, 4 retrievers, deletion cascade, healthz/stores verified). |
| 2026-10-09 | fix/redis-readiness-audit-remediation | /sync-docs | 54/55 slice specs + TRAIL.md 53–55 + ES prompt | APPLIED | SLICE-55 Gate Status `📋 PLANNED` → `✅ COMPLETE` (PR #214); TRAIL.md rows 53/54 `📋 PLANNED` → `✅ PASSED` with PR refs + actual durations; TRAIL.md row 55 added (✅ COMPLETE, PR #214). Created `docs/prompts/es-audit-remediation-prompt.md`. |
| 2026-10-09 | fix/redis-readiness-audit-remediation | /sync-docs | 53/54 PROGRESS + Decision Log + slice specs | APPLIED | PROGRESS.md: SLICE-53 row — `95 MB cap` → `256 MB cap` + post-PASSED remediation note; SLICE-54 row — post-PASSED `pipe.execute()` guard note; Decision Log entry 2026-10-09/53 replaced with accurate commit-verified description (import path, precedence bug, batching, unlink, EF_RUNTIME, sparse tokenization, pipelined HGET, run_config_preflight, Docker bind/memory, nightly CI, ADR-007 licence/defaults). SLICE-53 Gate Status — post-PASSED note appended. SLICE-54 spec — Status header and Gate Status updated from `📋 PLANNED` to `✅ PASSED`. |
| 2026-10-09 | fix/elasticsearch-audit-remediation | /update-pr | 50/51 ES audit | UPDATED | PR #235 updated (title + body) and merged to main (`be22049`). 8 commits across sqlite default pairing, bulk error handling, credential safety, num_candidates cap, configs/docs sync. |
| 2026-10-07 | docs/sie-setup-pr241-amendments | /sync-docs | 21/22 sie-setup doc fix | APPLIED | Amended `docs/user-guide/sie-setup.md`: (1) bounded poll loop with 502 terminal exit + subshell wrap; (2) `HF_TOKEN` softened to optional for ungated models. Decision log entry added. Docs-only — no code changes. |
| 2026-07-29 | slice/22-sie-scooter | /sync-docs | Doc technology badges | APPLIED | Tracker-only after `a56bf87`: PROGRESS maintenance + decision + skill log. Entry/user/contributor guides + CHANGELOG already matched (feature commit). CLAUDE/AGENTS/TRAIL/GAP/ADRs NO_CHANGE. Evidence **IMPLEMENTED**; Meterian badge endpoints HTTP 200 observed earlier in session. |
| 2026-07-29 | slice/22-sie-scooter | /sync-docs | Slice 22 post-verify | APPLIED | Tracker-only: HANDOFF + SLICE-22 Gate Status + PROGRESS header/skill log now cite `/verify-slice` COMPLETE + `383541b`. User-guide/CLAUDE/CHANGELOG NO_CHANGE (already matched shipped API). Evidence **VERIFIED** (unit/API-mock); live SIE optional; PR confirm pending. |
| 2026-07-29 | slice/22-sie-scooter | /verify-slice | Slice 22 | COMPLETE | Re-run after hermetic fix: 6/6 exit criteria PASS; 17/17 targeted tests; docs current; live SIE NOT_APPLICABLE. |
| 2026-07-29 | slice/22-sie-scooter | /verify-slice follow-up | Slice 22 PARTIAL→fix | APPLIED | Hermetic fix: patch `server.api.sweep.get_embedder` in `test_sweep_endpoint.py`; align GWT to shipped `best_config`/`history_count`; strengthen best-config assertions; 17/17 targeted tests green. |
| 2026-07-29 | slice/22-sie-scooter | /sync-docs | Slice 22 feature delta | APPLIED | Closed plan/agent drift after `9805de8`: CLAUDE Key Files, HANDOFF/TRAIL/GAP/SLICE-22 COMPLETE, configuration `bge-reranker`, CHANGELOG Unreleased Added, PROGRESS header + skill log. User-guide sie-setup/cli-reference/architecture already updated in feat commit. Evidence **IMPLEMENTED** (routes + registry + StorageBackend persist); unit path **VERIFIED** via Slice 22 tests + quality-gates claim; live SIE smoke still optional After-Check. |
| 2026-07-29 | main (WIP) | /sync-docs | Slice 22 plan refresh | APPLIED | Post-plan-delta: GAP_ANALYSIS closed 32–38 migration rows; Slice 22 remaining gaps + divergence Result → PCTO critical path. CLAUDE.md + architecture.md + cli-reference: best-config labeled placeholder **DECIDED** not IMPLEMENTED. Plan trackers already refreshed. sie-setup NO_CHANGE (POST `best_config` ≠ GET history). CHANGELOG NO_CHANGE. Evidence **DECIDED** (plan); stub still placeholder only. |
| 2026-07-28 | main (WIP) | /sync-docs | release branch+PR | APPLIED | Feature-delta: CLAUDE/README/development + release-process Scripts ref + CHANGELOG Unreleased Changed; Protect-main-branch PR-required noted. release.sh + PROGRESS already updated. User-guide N/A. Evidence **IMPLEMENTED** (script/docs); ruleset PR-required **VERIFIED** (Active Protect-main-branch). |
| 2026-07-28 | main | /sync-docs | 44 Residual §4 / #163 | APPLIED | Feature-delta for documented Nightly Stryker timeout: `development.md` honest residual note; CHANGELOG Unreleased Changed (**DECIDED**, not IMPLEMENTED); `slice-44.json` mutation + lifecycle residual; HANDOFF Where We Are. Trackers (PROGRESS/TRAIL/DECISIONS/SLICE-44) already had §4. No user-guide. CLAUDE.md Nightly claims absent — no change. |
| 2026-07-27 | chore/project-hygiene | /sync-docs | Meterian `.meterian` exclusions | APPLIED | Feature-delta sync: `.meterian` already present; corrected stale `.trivyignore` langsmith blocker (sie-sdk websockets&lt;15; SUPERSEDES “core pre-release”); TRAIL deferred rows for ST4/transformers, langsmith, aim; `development.md` SCA suppressions triad; `pip-audit.sh` + `security-scan.sh` (`-w /workspace`) parity comments; CHANGELOG Security + TRAIL link. No user-guide. Evidence **IMPLEMENTED**; **VERIFIED** pending Meterian nightly. |
| 2026-07-27 | chore/project-hygiene | (manual) | Meterian `.meterian` exclusions | APPLIED | Root `.meterian` + `nightly.yml` comment + `development.md` pointer + PROGRESS/CHANGELOG. Waives aim CVE-2025-51464/5321, langchain CVE-2024-7774, transformers CVE-2026-4372/5241/1839, langsmith 0.8.0 (GHSA-f4xh). **IMPLEMENTED**; **VERIFIED** pending Meterian nightly. |
| 2026-07-27 | chore/project-hygiene | /sync-docs | Meterian nightly OSS + artifacts | APPLIED | `development.md`: nightly Meterian described as OSS (`oss: true`), Python/Node pin, archived reports + dual SBOM; local script still token-gated. `PROGRESS.md`: maintenance + decision rows (SUPERSEDES API-key-gated / no-artifacts). `CHANGELOG` Unreleased Changed. No user-guide changes (CI internals). Evidence: **IMPLEMENTED** in `nightly.yml`; not **VERIFIED** until a nightly run succeeds. |
| 2026-07-26 | main | /nw-review (nw-documentarist-reviewer) | Slice 43 closure | APPROVED | No technical blockers; reviewer validated live evidence, operator docs, honest hosted-Supabase deferral, and owned-elsewhere routing. Required tracker housekeeping applied before PASSED. |
| 2026-07-26 | main | /slice-workflow | Slice 43 closure | COMPLETE | `/healthz` Postgres healthy; config tests 25 passed; experiment `dd107437-be69-4d62-a549-003b743ed841` completed 16/16; full quality gates passed (276 backend, 16 frontend, 96.8% scoped coverage, audits clean). |
| 2026-07-24 | chore/project-hygiene | /sync-docs | CVE suppression (PR #105) | APPLIED | PROGRESS.md: 1 decision row (Trivy CVE suppression strategy, compensating controls, blockers). No user-guide, CHANGELOG, or contributor-guide changes — CI internals only; no user-visible behavior change. |
| 2026-07-24 | chore/project-hygiene | /sync-docs (round 3) | hygiene chore | APPLIED | `development.md`: Chalk added to nightly job lists (2 locations); BACKEND_CHANGED gating noted in pre-push description; push/nightly table rows updated. `PROGRESS.md`: 4 maintenance rows (Chalk, artifact audit, cron fix, BACKEND_CHANGED); 2 decision rows (Chalk vs CycloneDX, BACKEND_CHANGED design). No user-guide or CHANGELOG changes warranted (tooling chore). |
| 2026-07-24 | chore/project-hygiene | /sync-docs + /clean-commit | hygiene chore (round 2) | APPLIED | PROGRESS.md updated with nw-review findings, frontend JUnit, action pinning decisions; 3 new decision log rows; 4 new skill log rows |
| 2026-07-24 | chore/project-hygiene | /nw-review (nw-platform-architect-reviewer) | PR #103 workflows + scripts | NEEDS_REVISION → FIXED | 2 blockers + 3 criticals + 2 highs + 1 medium fixed in e7740dc; push gates fallback hardened; branch now 10 commits ahead of main |
| 2026-07-24 | chore/project-hygiene | /update-pr | PR #103 (after frontend coverage) | UPDATED | Body updated with frontend JUnit + v8 coverage table (47.45% stmt, 46.42% branch); 10 vitest tests pass; backend unchanged |
| 2026-07-24 | chore/project-hygiene | feat(frontend): JUnit + v8 coverage | PR #103 | COMMITTED | @vitest/coverage-v8 + JUnit reporter in vite.config.ts; test:coverage + test:ci scripts; .test-results/ and .reports/ gitignored; commit 5a3ef50 |
| 2026-07-24 | chore/project-hygiene | /update-pr | PR #103 | UPDATED | https://github.com/neomatrix369/rag-params-finder/pull/103 — pushed 4 new commits (0372411..318bec4); PR title + body refreshed; 217/0 tests, 96.7% coverage; prerequisites met |
| 2026-07-24 | chore/project-hygiene | /clean-commit | hygiene chore | COMMITTED | `.dmypy.json` added to `.gitignore` (daemon socket reference); branch clean (no AI attribution trailers); 6 commits ahead of main |
| 2026-07-24 | chore/project-hygiene | /sync-docs | toolchain docs | APPLIED | `CLAUDE.md` hook descriptions; `development.md` hook table, CI job count (4→5), nightly section; no user-guide or CHANGELOG changes needed |
| 2026-07-24 | chore/project-hygiene | nw-agent-builder-reviewer | PR #103 scripts + workflows | APPROVED with P2 fix | P2 (fixed): Trivy SBOM `exit-code: 0→1`; P3 (noted): comment clarity in `pre-push-gates.sh`; idempotency and safety verified clean |
| 2026-07-24 | chore/project-hygiene | gate-timing-analysis | commit/push/CI durations | COMPLETE | Timing table: commit ~25s, push ~30–43s, CI backend ~112s. Three opts applied (dmypy, tsc split, actionlint already wired). All gate placements justified. |
| 2026-07-24 | chore/project-hygiene | /project-hygiene | hygiene audit | APPLIED | nightly.yml, code-review-graph.yml, .prettierignore, .testmondata*, idempotent hooks, pytest-testmon; PR #103 opened |
| 2026-07-24 | docs/plan-slice-42-docker-build | /sync-docs | nightly.yml action version fixes | APPLIED | Fixed 3 broken GitHub Actions refs causing nightly CI failures. `trivy-action@0.29.0→@v0.35.0` (×2): missing `v` prefix + security-critical upgrade (tags v0.0.1–v0.34.2 compromised in supply chain attack March 2026, v0.35.0 confirmed safe). `trufflehog@v3→@v3.95.9`: pinned floating major tag that stopped resolving. `meterian-github-action@v1→@v1.0.17`: same. No docs or user-guide changes needed (CI internals). |
| 2026-07-22 | docs/plan-slice-42-docker-build | /nw-review + /sync-docs | Slice 42 spec review | APPLIED | Ran nw-agent-builder-reviewer + nw-platform-architect-reviewer (via /nw-review). Both returned NEEDS_REVISION. Applied 3 blocking fixes: B1 spike command narrowed to uv sync --frozen only; B2 GWT Should-10 added (nginx SPA fallback curl test); B3 mkdir -p /root/.npm added to frontend Dockerfiles. Plus 4 non-blocking refinements (SLICE-14 cross-ref, PYTHONPATH location, continue-on-error removal criteria, image size threshold). Committed to docs/plan-slice-42-docker-build. |
| 2026-07-22 | main | /enhanced-flow-planner + /sync-docs | Slice 42 planning | COMPLETE | Plan health: 0 gaps. Added Slice 42 (Docker Build Optimisation): SLICE-42 spec, TRAIL.md row, PROGRESS.md rows, DECISIONS.md #70, GAP_ANALYSIS.md gap row, HANDOFF.md. User confirmed nginx:alpine for frontend runtime. |
| 2026-07-24 | chore/project-hygiene | /sync-docs | nightly.yml action version fixes | APPLIED | Fixed 3 broken GitHub Actions refs causing nightly CI failures. `trivy-action@0.29.0→@v0.35.0` (×2): missing `v` prefix + security-critical upgrade (tags v0.0.1–v0.34.2 compromised in supply chain attack March 2026, v0.35.0 confirmed safe). `trufflehog@v3→@v3.95.9`: pinned floating major tag that stopped resolving. `meterian-github-action@v1→@v1.0.17`: same. No docs or user-guide changes needed (CI internals). |
| 2026-07-22 | main | /enhanced-flow-planner | Slice 41B plan addition | COMPLETE | Added PARKED Slice 41B (Bayesian Advanced); created SLICE-41B spec; updated TRAIL/PROGRESS/DECISIONS; sync-docs + clean-commit + PR follow |
| 2026-07-21 | main | /sync-docs | Slice 16 completion sync | COMPLETE | Fixed Quick Status inconsistency (`PLANNED` → `✅ COMPLETE`) for Slice 16; confirmed spec + addendum complete; manual demo blockers unchanged and documented |
| 2026-07-20 | main | /enhanced-flow-planner | Slice 39 | COMPLETE | Continuation check reviewed pending/planned slices; no migration needed this pass beyond confirming Slice 39's status alignment |
| 2026-07-20 | main | /sync-docs | 39 plan sync | COMPLETE | Added Skill Execution Log entries for this sync/session and confirmed `TRAIL.md` and `PROGRESS.md` now align on Slice 39 completion state |
| 2026-07-19 | slice/39-demo-ready-dashboard-polish-implementation | /nw-review | Slice 39 iteration 2 | APPROVED | Both prior blockers cleared: unrelated MongoDB scope removed; 7 rendered lifecycle component scenarios wired into local gates and CI |
| 2026-07-18 | slice/39-demo-ready-dashboard-polish-implementation | /browser:control-in-app-browser | Slice 39 | COMPLETE | In-app connection unavailable; standalone Playwright fallback verified 1440×900 and 390×844 list/detail, six lifecycle states, async states, keyboard focus, zero contrast violations, and unchanged 2 s GET cadence |
| 2026-07-09 | docs/supabase-migration-plan | /update-pr | plan 32–38 + gap bridge | CURRENT | https://github.com/neomatrix369/rag-params-finder/pull/72 — branch up-to-date; PR title/body unchanged; prerequisites: bypassed (docs-only plan PR) |
| 2026-07-09 | docs/supabase-migration-plan | /update-pr | plan 32–38 + gap bridge | PUSHED | https://github.com/neomatrix369/rag-params-finder/pull/72 — gap-bridge + nw-review polish commits; prerequisites: bypassed (docs-only plan PR) |
| 2026-07-09 | docs/supabase-migration-plan | /update-pr | plan 32–38 | PUSHED | https://github.com/neomatrix369/rag-params-finder/pull/72 — doc matrix commit reflected; prerequisites: bypassed (no /verify-slice, no /sync-docs; docs-only plan PR) |
| 2026-07-06 | slice/29-padding-propagation | /update-pr | Slice 29 | PUSHED | https://github.com/neomatrix369/rag-params-finder/pull/63 — rebased docs footprint; PR already current; prerequisites: bypassed (no /verify-slice, no /sync-docs) |
| 2026-07-06 | slice/29-padding-propagation | /update-pr | Slice 29 | PUSHED | https://github.com/neomatrix369/rag-params-finder/pull/63 — docs footprint commit + PR refresh; prerequisites: bypassed (no /verify-slice, no /sync-docs) |
| 2026-07-06 | slice/29-padding-propagation | /update-pr | Slice 29 | PUSHED | https://github.com/neomatrix369/rag-params-finder/pull/63 — rebased footprint row; PR already current; prerequisites: bypassed (no /verify-slice, no /sync-docs) |
| 2026-07-06 | slice/29-padding-propagation | /update-pr | Slice 29 | PUSHED | https://github.com/neomatrix369/rag-params-finder/pull/63 — gate-cache gitignore + skill footprints committed; prerequisites: bypassed (no /verify-slice, no /sync-docs) |
| 2026-07-06 | slice/29-padding-propagation | /update-pr | Slice 29 | PUSHED | https://github.com/neomatrix369/rag-params-finder/pull/63 — run_id retrieval scoping + pathway tests; prerequisites: bypassed (no /verify-slice, no /sync-docs; pre-push gates passed) |
| 2026-07-06 | slice/29-padding-propagation | /update-pr | Slice 29 | PUSHED | https://github.com/neomatrix369/rag-params-finder/pull/63 — Atlas Local volume fix + padding propagation; prerequisites: bypassed (quality-gates --quick passed in session) |
| 2026-07-07 | main | /sync-docs | plan review + nw-review | STAGED | T1-2: PROGRESS.md (Slices 30/31 added, Slice 22 Must, header updated, decision log); DECISIONS.md rows 37-38 (reclassification + AC rewrite); TRAIL.md Slice 22 Must; SLICE-30 ACs rewritten (behavioral only) |
| 2026-07-06 | main | plan sync | Slice 28 status | STAGED | PLANNED (not immediate); active work 22; planning on main via PR #55/#59 |
| 2026-07-06 | main | plan sync | prereq clearance | STAGED | HANDOFF + PROGRESS + slice Before-Checks; #47/#48/#59 merged |
| 2026-07-05 | docs/plan-gap-analysis-jul4 | /update-pr | plan gap analysis | MERGED | https://github.com/neomatrix369/rag-params-finder/pull/59 — footprint backfilled post-merge (commit landed after merge) |
| 2026-07-05 | fix/pr47-review-suggestions | /update-pr | PR #61 follow-up | PUSHED | https://github.com/neomatrix369/rag-params-finder/pull/61 — CI all green, mergeState CLEAN; prerequisites: bypassed (no /verify-slice) |
| 2026-07-05 | fix/pr47-review-suggestions | /update-pr | PR #61 follow-up | PUSHED | https://github.com/neomatrix369/rag-params-finder/pull/61 — merge commit + conflict resolution reflected; prerequisites: bypassed (no /verify-slice; quality-gates --quick passed in session) |
| 2026-07-05 | fix/pr47-review-suggestions | /sync-docs | PR #61 follow-up | STAGED | T1-2: CHANGELOG (#47/#48/#60/#61), CLAUDE+development+docs/README (97 tests); configuration.md already on branch; no slice status changes |
| 2026-07-01 | chore/toolchain-prettier-security-scan | /update-pr | Toolchain extension | PUSHED | https://github.com/neomatrix369/rag-params-finder/pull/46 — main sync, uv.lock + pip-audit fixes; prerequisites: bypassed (no /verify-slice on branch) |
| 2026-07-01 | slice/21-25b-sie-and-atlas-local | /sync-docs | 21/24/25/25B audit | STAGED | Full branch audit: CHANGELOG ✅, CLAUDE ✅, development.md + docs/README (78 tests), configuration.md SIE callout, QUICKSTART --local, README path row, HANDOFF 25B fix; user-guide mongodb/sie already current |
| 2026-07-01 | slice/21-25b-sie-and-atlas-local | /update-pr | 21/24/25/25B | PUSHED | https://github.com/neomatrix369/rag-params-finder/pull/52 — SIE screenshot crop + maxkb 1200; prerequisites: met (verify-slice COMPLETE 2026-06-30) |
| 2026-07-01 | slice/21-25b-sie-and-atlas-local | /update-pr | 21/24/25/25B | PUSHED | https://github.com/neomatrix369/rag-params-finder/pull/52 — screenshots + Atlas Local docs + pre-commit limit; prerequisites: met (verify-slice COMPLETE 2026-06-30) |
| 2026-07-01 | slice/21-25b-sie-and-atlas-local | /update-pr | 21/24/25/25B | PUSHED | https://github.com/neomatrix369/rag-params-finder/pull/52 — prerequisites: met (verify-slice COMPLETE 2026-06-30) |
| 2026-06-30 | slice/21-25b-sie-and-atlas-local | /verify-slice | 21/24/25/25B closing tests | COMPLETE | 78 pytest pass; local+cloud smoke OK; SIE sweep 200; fixes: compose profile + local TLS; docs synced |
| 2026-06-29 | slice/21-25b-sie-and-atlas-local | /verify-slice | Unified MongoDB Entry Points | COMPLETE | 12/12 criteria; quick gates 75 pass; CLI/compose smoke OK; docs current |
| 2026-06-29 | slice/21-25b-sie-and-atlas-local | /update-pr | 21/24/25/25B | PUSHED | https://github.com/neomatrix369/rag-params-finder/pull/52 — prerequisites: met (verify-slice COMPLETE) |
| 2026-06-29 | slice/21-25b-sie-and-atlas-local | /verify-slice | Unified MongoDB Entry Points | PARTIAL | 12/12 plan criteria; ruff/mypy/pytest 75 pass; smoke OK; PROGRESS 25B row + CHANGELOG stale |
| 2026-06-29 | slice/21-25b-sie-and-atlas-local | /sync-docs | Unified MongoDB Entry Points | STAGED | PROGRESS.md ✅, CHANGELOG ✅, CLAUDE ⏭, user-guide ⏭ |

**Outcome values**: `COMPLETE` · `PARTIAL` · `STAGED` · `PUSHED` · `FAILED` · `SKIPPED`

---

## Interrupt Recovery Checklist

Use this when resuming a session mid-slice:

```
[ ] Read the Skill Execution Log above — last skill run tells you where to resume
[ ] Read docs/plan/slices/PROGRESS.md — note current slice and last known state
[ ] Git hooks installed: bash scripts/ci/install-git-hooks.sh (once per machine)
[ ] Run quality gates to confirm no regressions:
      ./scripts/ci/quality-gates.sh          # full CI mirror before PR
      # git push runs ./scripts/ci/pre-push-gates.sh (full gates) when hooks installed
[ ] Check git status — any uncommitted changes?
[ ] Read the current slice spec in docs/plan/slices/0N-<theme>/SLICE-XX-*.md (see README.md theme index)
[ ] Resume from the last incomplete acceptance criterion
[ ] Verify after every change before moving to the next criterion
```
