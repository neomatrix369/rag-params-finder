# Configuration Reference

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?logo=python&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB_Atlas-47A248?logo=mongodb&logoColor=white)
![Postgres](https://img.shields.io/badge/Postgres_pgvector-4169E1?logo=postgresql&logoColor=white)
![Elasticsearch](https://img.shields.io/badge/Elasticsearch-005571?logo=elasticsearch&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?logo=redis&logoColor=white)
![Voyage AI](https://img.shields.io/badge/Voyage_AI-FF6B6B)
![sentence-transformers](https://img.shields.io/badge/sentence--transformers-FF9D00?logo=huggingface&logoColor=white)
![SIE](https://img.shields.io/badge/SIE-Superlinked_Inference_Engine-blue)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)

All YAML fields, sweep expansion rules, and queries file format.

---

## ⚙️ Experiment Config (YAML)

Place config files under `configs/mongodb/` or `configs/supabase/` (mirrored stems). Shared queries live at `configs/questions.example.json`.

| Config file | Vector DB | Embedding provider | Chunking | Retrievers | Runs | API key? |
|---|---|---|---|---|---|---|
| `mongodb/example-local.yaml` | MongoDB Atlas | local (all-MiniLM-L6-v2) | all 5 methods | dense · sparse · hybrid · cross-encoder | 120 | No |
| `mongodb/example-voyage.yaml` | MongoDB Atlas | Voyage AI (voyage-3.5-lite) | all 5 methods | hybrid · dense · sparse · reranker | 40 | Yes |
| `mongodb/example-sie.yaml` | MongoDB Atlas | SIE (bge-m3, stella-v5) | all 5 methods | dense · sparse · hybrid · cross-encoder | 80 | No (remote SIE gateway or optional Docker) |
| `mongodb/example-unified-retrievers.yaml` | MongoDB Atlas | local (all-MiniLM-L6-v2) | 2 methods | dense · sparse · hybrid · cross-encoder | 16 | No |
| `supabase/example-local.yaml` | Postgres (local or Supabase-hosted) | local (all-MiniLM-L6-v2) | all 5 methods | dense · sparse · hybrid · cross-encoder | 120 | No |
| `supabase/example-voyage.yaml` | Postgres (local or Supabase-hosted) | Voyage AI (voyage-3.5-lite) | all 5 methods | hybrid · dense · sparse · reranker | 40 | Yes |
| `supabase/example-sie.yaml` | Postgres (local or Supabase-hosted) | SIE (bge-m3, stella-v5) | all 5 methods | dense · sparse · hybrid · cross-encoder | 80 | No (remote SIE gateway or optional Docker) |
| `supabase/example-unified-retrievers.yaml` | Postgres (local or Supabase-hosted) | local (all-MiniLM-L6-v2) | 2 methods | dense · sparse · hybrid · cross-encoder | 16 | No |

> **Postgres note:** One backend — Postgres + pgvector (`STORAGE_BACKEND=postgres`).
> **Supabase** is a hosted Postgres deployment (cloud URI / `storage_mode=postgres-cloud`), not a second adapter.
> `configs/supabase/` holds example YAMLs for that path; YAML `database_provider: supabase`
> normalizes to `postgres`. Dense, sparse, and hybrid (+ rerankers) all run. Sparse uses
> `tsvector`/`ts_rank`; hybrid uses RRF (`rrf_k=60`). Connection URI is `POSTGRES_CLOUD_URL`
> (Supabase / hosted) or `POSTGRES_LOCAL_URL` (local Docker) — cloud wins when both are set.
> Engine mismatch vs the running server → HTTP 422 before index preflight
> ([troubleshooting](troubleshooting.md#-config-engine-mismatch-database_provider--storage_backend)).
> See [postgres-setup.md](postgres-setup.md) and [Engine × Location](#-environment-variables-env).

Each config is a **full Cartesian sweep**: every combination of embedding model, chunking method, chunk size, overlap, and retriever runs as an independent experiment. Each entry in `retrieval.retrievers` creates a separate run — retrievers are never combined in a single run.

### Full annotated config

```yaml
experiment_name: my-sweep           # timestamp suffix added automatically on each submit

data_paths:                          # one or more files and/or directories
  - ./input_data/pdfs/sample.pdf     # individual file
  # - ./input_data/pdfs/             # directory — scanned recursively for .pdf/.txt/.md/.csv

queries_file: ./configs/questions.example.json  # local path or URL
                                                 # URL downloads to ./configs/ on first use and caches

embedding:
  provider: local                    # "local" | "voyage" | "sie" (supported on main); "kimchi" reserved — see extending guide
  models:
    - all-MiniLM-L6-v2               # must match provider: local; sie models need provider: sie (e.g. bge-m3)

> **Using `provider: sie`?** Set `SIE_ENABLED=true` and point `SIE_ENDPOINT` at a remote gateway (preferred) or optional self-hosted Docker on `:8720`. `/healthz` returning `ok` does **not** mean encode is ready on the Docker path — first warm-up may take many minutes. See **[SIE Provider Setup](sie-setup.md)** before your first sweep.

chunking:
  methods:
    - recursive                      # one or more: recursive | fixed | token | sentence | semantic
    # - fixed
    # - token
  params:
    chunk_sizes: [256, 512, 1024]    # all sizes × all overlaps = cartesian product of runs
    overlaps: [0, 50]                # avoid overlap >= chunk_size (degenerate chunks)

retrieval:
  top_k_initial: 20                  # candidates for reranker runs (dense fetch is internal)
  top_k_final: 5                     # final results returned per query
  retrievers:
    # Each entry is one sweep dimension — one retriever per run (never combined).
    - type: dense                    # Atlas Vector Search
    - type: sparse                   # Atlas BM25 full-text
    - type: hybrid                   # Reciprocal Rank Fusion of dense + sparse
    - type: cross_encoder            # Local cross-encoder (no API key)
      provider: local
      model: cross-encoder/ms-marco-MiniLM-L-6-v2
    # - type: reranker               # Voyage reranker (requires API key)
    #   provider: voyage
    #   model: rerank-2.5-lite

execution:
  parallelism: 1                     # 1 runs sequentially (safe default); increase for local-provider throughput demos
  on_error: continue                 # "continue" (partial results) or "stop" (halt experiment)
  search_strategy: grid              # "grid" (default cartesian) or "bayesian"
  bayesian:
    n_trials: 12                     # ignored unless search_strategy: bayesian
```

### Parallelism (`execution.parallelism`)

- **Behavior today**: `execution.parallelism` is applied as in-process concurrency in the sweep runner with a hard cap of `16`.
- **Parallelism bounds**: must be `>= 1` and `<= 16` in config validation (`server/models/config.py`).
- **Local-provider guidance**: local `sentence-transformers` runs are CPU-bound; when `parallelism > 1`, in-process worker threads should each use a reduced thread budget so they don’t each consume all CPU cores.
- **Local runtime note**: set `parallelism` based on available cores and desired utilization (for example, with 8 cores and `parallelism=4`, each local embedding worker runs with ~2 intra-op threads).
- **Voyage / remote providers**: larger parallelism can hit external RPM/TPM quotas; for that path, use cautious values and dedicated throttling (not part of this slice).
- **SIE**: transient retry protection is in-process in this demo path (e.g., `503`, `429`, and `rate-limit` style failures), with `Retry-After` honored where available. SIE requests remain capped in-process to avoid runaway fan-out.
- **Slice 16 implemented**: **[Slice 16 — Parallel Sweep Runs](../plan/slices/01-core-pipeline/SLICE-16-PARALLEL-SWEEP-RUNS.md)** adds bounded concurrent `_run_single` scheduling with current `on_error` and cancellation semantics; optional queue-based rollout remains out of scope.

### Bayesian sweep strategy (`execution.search_strategy`)

Set `search_strategy: bayesian` to use Optuna TPE for chunk tuning:

```yaml
execution:
  search_strategy: bayesian
  bayesian:
    n_trials: 12
```

Bayesian mode tunes **only** chunk-size and overlap while keeping all other axes fixed and still runs the same `_run_single()` pipeline for each trial:

- `embedding.models` must contain exactly one model
- `chunking.methods` must contain exactly one method
- `chunking.params.paddings` must contain one value
- `retrieval.retrievers` must contain one retriever entry

Expected run count is:
- `execution.bayesian.n_trials` when it is set
- otherwise, the grid-equivalent default `len(chunk_sizes) × len(overlaps)` when omitted

If `n_trials` is higher than the grid-equivalent count, runtime caps it to the grid size.
UI and API planned counts also expose `grid_equivalent_count` for Bayesian runs.

On completion, `bayesian_summary` in the experiment document includes `trial_log` — a per-trial record of `{chunk_size, overlap, state, score}` for every trial Optuna proposed. The CLI prints this as a coloured Trial History table; the API exposes it at `GET /experiments/{id}`.

Example canonical configs (mirrored under `mongodb/` and `supabase/`):

- [mongodb/example-unified-retrievers-bayesian.yaml](../../configs/mongodb/example-unified-retrievers-bayesian.yaml) · [supabase twin](../../configs/supabase/example-unified-retrievers-bayesian.yaml)
- [mongodb/example-local-bayesian.yaml](../../configs/mongodb/example-local-bayesian.yaml) · [supabase twin](../../configs/supabase/example-local-bayesian.yaml)

### Example config files

- Sequential (`parallelism: 1`):
  - [mongodb/example-local.yaml](../../configs/mongodb/example-local.yaml) · [supabase](../../configs/supabase/example-local.yaml)
  - [mongodb/example-voyage.yaml](../../configs/mongodb/example-voyage.yaml) · [supabase](../../configs/supabase/example-voyage.yaml)
  - [mongodb/example-sie.yaml](../../configs/mongodb/example-sie.yaml) · [supabase](../../configs/supabase/example-sie.yaml)
- Parallel (`parallelism: 4`):
  - [mongodb/example-local-parallel.yaml](../../configs/mongodb/example-local-parallel.yaml) · [supabase](../../configs/supabase/example-local-parallel.yaml)
  - [mongodb/example-voyage-parallel.yaml](../../configs/mongodb/example-voyage-parallel.yaml) · [supabase](../../configs/supabase/example-voyage-parallel.yaml)
  - [mongodb/example-sie-parallel.yaml](../../configs/mongodb/example-sie-parallel.yaml) · [supabase](../../configs/supabase/example-sie-parallel.yaml)

---

## 🔁 Sweep Expansion

One config YAML expands into a **Cartesian product** of runs:

```
runs = embedding.models × chunking.methods × chunk_sizes × overlaps × retrievers
```

Each `retriever` entry creates a separate run. Retrievers are **never chained** — a run uses exactly one retriever type.

Reranker runs (`cross_encoder`, `reranker`) fetch dense candidates internally (using `top_k_initial`), then rerank to `top_k_final`. This dense fetch is an implementation detail and does not appear as a second retriever on the run.

**Example**:
```yaml
embedding:
  models: [all-MiniLM-L6-v2]           # 1 model
chunking:
  methods: [recursive, fixed]           # 2 methods
  params:
    chunk_sizes: [512, 1024]            # 2 sizes
    overlaps: [0, 50]                   # 2 overlaps
retrieval:
  retrievers:
    - type: dense
    - type: sparse
    - type: hybrid
    - type: cross_encoder
      provider: local
      model: cross-encoder/ms-marco-MiniLM-L-6-v2
```

→ 1 × 2 × 2 × 2 × 4 = **32 runs** (one run per retriever type per chunking combo)

Each run is tracked independently through the pipeline phases and has its own results.

---

## 🤖 Models

Canonical list: `server/core/model_registry.py` (`EMBEDDING_MODELS`, `RERANKER_MODELS`).

### Embedding models

| Model | Dimensions | Provider | Notes |
|---|---|---|---|
| `all-MiniLM-L6-v2` | 384 | `local` | ~23 MB, no API key |
| **Voyage 4** | | | |
| `voyage-4-large` | 1024 | `voyage` | Flagship; shared 4-series embedding space |
| `voyage-4` | 1024 | `voyage` | General-purpose |
| `voyage-4-lite` | 1024 | `voyage` | Latency/cost optimized |
| **Domain** | | | |
| `voyage-code-3` | 1024 | `voyage` | Code retrieval |
| `voyage-finance-2` | 1024 | `voyage` | Finance domain |
| `voyage-law-2` | 1024 | `voyage` | Legal domain |
| `voyage-context-3` | 1024 | `voyage` | Contextualized chunk API |
| **Voyage 3 (legacy API)** | | | |
| `voyage-3-large` | 1024 | `voyage` | Previous-gen large |
| `voyage-3.5-lite` | 1024 | `voyage` | Previous-gen lite |
| `voyage-3.5` | 1024 | `voyage` | Previous-gen standard |
| `voyage-3` | 1024 | `voyage` | Voyage 3 general |
| `voyage-multilingual-2` | 1024 | `voyage` | Multilingual |

### Reranker models

| Model | Provider | Notes |
|---|---|---|
| `cross-encoder/ms-marco-MiniLM-L-6-v2` | `local` | ~23 MB, no API key |
| `bge-reranker` | `sie` | SIE `score` primitive (`BAAI/bge-reranker-v2-m3`); needs `SIE_ENABLED` + reachable `SIE_ENDPOINT` — see [sie-setup.md](sie-setup.md) |
| `rerank-2.5-lite` | `voyage` | Recommended — fastest |
| `rerank-2.5` | `voyage` | Recommended — higher quality |
| `rerank-2-lite` | `voyage` | Legacy |
| `rerank-2` | `voyage` | Legacy |
| `rerank-lite-1` | `voyage` | Legacy |
| `rerank-1` | `voyage` | Legacy |

**Provider/model must match.** The system validates at config load time — a `provider: local` config with a Voyage model name will fail immediately with a clear error.

**Atlas vector index** selection is automatic: local models (384-dim) use `vector_index_384`; Voyage and dense SIE models (1024-dim) use `vector_index_1024`; SPLADE-v3 (30522-dim) uses `vector_index_30522`. Indexes can coexist on the same `chunks` collection — always filter by `embedding_model`.

**Search index preflight:** on submit, the server derives required index names from your config and validates cluster capacity before any run starts:

| `retrieval.methods` | `embedding` provider | Required Atlas Search indexes |
|---|---|---|
| `dense` only | `local` | `vector_index_384` |
| `dense` only | `voyage` | `vector_index_1024` |
| includes `sparse` or `hybrid` | `local` | `vector_index_384` + `text_search_index` |
| includes `sparse` or `hybrid` | `voyage` | `vector_index_1024` + `text_search_index` |

If indexes are missing or M0 quota (3 cluster-wide) is exhausted, submission fails with **HTTP 422**. Use `rag-params-finder indexes list` and `indexes reset` — see [Troubleshooting](troubleshooting.md#-search-index-preflight-failed).

### `voyage-context-3` (contextualized API)

Unlike other Voyage models, `voyage-context-3` uses Voyage's **`contextualized_embed`** API — all chunks from a document segment share embedding context for better retrieval quality.

| Limit | Value | Server behavior |
|---|---|---|
| Per-segment context window | 32,000 tokens | Long documents are split into multiple segments automatically (`server/core/embedder.py`) |
| Per-request total tokens | 120,000 tokens | Multiple segments batched into one API call when under cap |
| Single chunk max | 32,000 tokens | Validated before embed; fails with clear error if `chunk_size` is too large |

**Implications for sweeps**:

- **Other Voyage models are unaffected** — they use standard `client.embed()` with per-chunk batching.
- **Segment boundaries**: chunks in different segments lose cross-segment document context (within-segment context is preserved).
- **Chunk size**: keep `chunk_sizes` well below 32K tokens (the example configs use `[256, 512]` characters/tokens). A single oversized chunk cannot be truncated by Voyage.

See [Troubleshooting — voyage-context-3 token limit](troubleshooting.md#-voyage-context-3-token-limit-exceeded) if embedding fails with a 32K window error.

---

## ✂️ Chunking Methods

> See [architecture.md § Sweep-config axes](../contributor-guide/architecture.md#sweep-config-axes--chunking-embedding-retrieval) for how this axis relates to embedding provider and retrieval method — including the `semantic` chunker's hidden local-model dependency.

| Method | Algorithm | Best For |
|---|---|---|
| `recursive` | LangChain `RecursiveCharacterTextSplitter` — splits on `\n\n` → `\n` → space | General prose (default) |
| `fixed` | Fixed-size character windows with configurable overlap | Baseline comparisons |
| `token` | tiktoken-based splits at token boundaries | Token-budget-sensitive pipelines |
| `sentence` | NLTK sentence tokenizer | Narrative text, Q&A pairs |
| `semantic` | Groups sentences by cosine similarity of `all-MiniLM-L6-v2` embeddings; sentence-granular overlap (whole trailing sentences carried into the next chunk, mirroring the sentence chunker) | Topic-coherent chunks |

> **Semantic overlap note:** Overlap seeds count toward each chunk's `chunk_size` budget, so effective new content per chunk is `chunk_size − carried_overlap`. When comparing overlap values in a semantic sweep, results reflect both shared boundary context and reduced effective chunk capacity. Avoid `overlap >= chunk_size` — the config loader emits a warning and chunkers may produce degenerate near-identical chunks.

---

## 🔍 Retrieval Configuration

> See [architecture.md § Sweep-config axes](../contributor-guide/architecture.md#sweep-config-axes--chunking-embedding-retrieval) for how this axis relates to chunking and embedding provider — including why `sparse` does **not** require SIE or SPLADE.

**Unified retriever format** (recommended):
```yaml
retrieval:
  top_k_initial: 20  # Candidate pool for reranker runs
  top_k_final: 5     # Final results per query
  retrievers:
    - type: dense
    - type: sparse
    - type: hybrid
    - type: cross_encoder
      provider: local
      model: cross-encoder/ms-marco-MiniLM-L-6-v2
```

Each list entry is one sweep dimension. To compare dense vs sparse vs hybrid, list all three — the sweep runs each independently.

**Retriever types**:

| Type | Mongo / Atlas | Postgres | Strengths | Requires provider/model? |
|---|---|---|---|---|
| `dense` | Atlas Vector Search (cosine) | **pgvector** HNSW cosine on `embedding_384` / `embedding_1024` | Semantic meaning, paraphrasing | No |
| `sparse` | Atlas Search BM25 | **Not pgvector** — `tsvector` / `ts_rank` FTS | Keyword precision, rare terms | No |
| `hybrid` | RRF of dense + sparse | RRF of dense (**pgvector**) + sparse (FTS) | Balanced recall and precision | No |
| `reranker` | Voyage reranking API | Same | High-quality reranking, API-based | Yes |
| `cross_encoder` | Local cross-encoder | Same (dense candidates then rerank) | Fast reranking, no API key | Yes |

Same YAML `type` values on both backends; only the engine behind them changes. On Postgres, **only `dense` (and the dense half of `hybrid`) use pgvector** — `sparse` is full-text search.

**One retriever per run.** Do not list multiple retrievers expecting them to chain — each entry becomes its own run in the Cartesian sweep.

**Time vs storage:** Adding `sparse` or `hybrid` increases run count and wall-clock time (extra query passes over the same stored chunks). They reuse stored chunk text (Mongo `text_search_index` / Postgres `text_search` GIN) and do not add embedding dimensions. Disk growth on Atlas M0 comes mainly from the chunking grid (methods × sizes × overlaps), not from listing more traditional retriever types.

**Old format** (deprecated, auto-migrated):
```yaml
retrieval:
  methods: [dense, sparse]
  retrieval_provider: local        # DEPRECATED: use retrievers instead
  retrieval_model: cross-encoder/ms-marco-MiniLM-L-6-v2
```
Old configs still work—they're automatically converted to the new `retrievers` format. The deprecated `methods`, `retrieval_provider`, and `retrieval_model` fields are synthesized from `retrievers` for backward compatibility.

---

## 📋 Queries File Format

The `queries_file` field accepts a local path or a URL (downloaded and cached on first use).

**Persona-based format** (matches `configs/questions.example.json`):
```json
{
  "personas": [
    {
      "id": "current-student",
      "questions": [
        {
          "text": "How much can I borrow in student loans?",
          "focus": "loan_limits"
        },
        {
          "text": "What are the Pell Grant eligibility requirements?",
          "focus": "grants"
        }
      ]
    },
    {
      "id": "prospective-student",
      "questions": [
        {
          "text": "What financial aid is available for first-year students?",
          "focus": "overview"
        }
      ]
    }
  ]
}
```

Each query is executed independently per run. Results are stored with `persona_id` (from `id`) and `focus` for filtering in the Search Explorer.

---

## 🏠 Quick Start (No API Key)

Use `configs/mongodb/example-local.yaml` — it covers all 5 chunking methods and all traditional retrieval methods (dense, sparse, hybrid) plus local cross-encoder reranking. No Voyage API key needed. **120 runs** — mostly wall-clock time; sparse/hybrid query existing chunk text (BM25/RRF) and do not add embedding storage beyond each run’s chunks. For a shorter sweep, use `configs/mongodb/example-unified-retrievers.yaml` (16 runs). Supabase/pgvector twin: `configs/supabase/example-local.yaml` (same retriever grid; sparse uses `tsvector`).

```bash
rag-params-finder run --config configs/mongodb/example-local.yaml
```

For a targeted subset, copy the file and trim the `methods` or `chunk_sizes` lists before running.

## SIE Quick Start (Open-Source Embeddings)

Use `configs/mongodb/example-sie.yaml` — same chunking/retriever coverage as the local example, with **2 SIE models** (bge-m3, stella-v5). **80 runs** — SIE encode is slower than Voyage API; use `--detach` and monitor the dashboard.

### SIE environment variables

| Variable | Purpose |
|---|---|
| `SIE_ENABLED` | **On/off** — `true` enables the SIE provider; same flag for remote and local Docker |
| `SIE_ENDPOINT` | **Where** — remote gateway URL or `http://localhost:8720` for self-hosted Docker |
| `SIE_API_KEY` | **Auth** — Bearer token when the gateway requires it; usually omitted for local Docker |

**If you have a remote SIE gateway** (recommended): set all three in `.env` (API key as required) — **no Docker**.

**Otherwise:** run optional self-hosted Docker, then set `SIE_ENABLED=true` and `SIE_ENDPOINT=http://localhost:8720` — see **[SIE Provider Setup](sie-setup.md)**.

Also requires `vector_index_1024` + `text_search_index` on Atlas. Full checklist: **[MongoDB Setup → SIE sweep](mongodb-setup.md#sie-sweep--example-sieyaml)**.

```bash
rag-params-finder run --config configs/mongodb/example-sie.yaml
```

To **continue an incomplete sweep** without re-submitting YAML, pause and resume the same experiment (CLI or dashboard) — completed parameter combinations are skipped automatically.

To **re-run only failed combinations inside an existing experiment** *(same `experiment_id`, keep successful runs)*, see the planned workflow in [`SLICE-10-RUN-RECOVERY.md`](../plan/slices/01-core-pipeline/SLICE-10-RUN-RECOVERY.md) — today this requires manual YAML reshaping, pause/resume for not-yet-started combos, or a new submit.

---

## 💰 Voyage AI Cost Estimates



| Model | Cost | Notes |
|---|---|---|
| `voyage-4-lite` | $0.02 / 1M tokens | Cheapest current-gen embedding |
| `voyage-4` | $0.06 / 1M tokens | Balanced |
| `voyage-4-large` | $0.12 / 1M tokens | Highest quality |
| `voyage-context-3` | $0.18 / 1M tokens | Contextualized chunks |
| `voyage-3.5-lite` | $0.02 / 1M tokens | Legacy lite |
| `rerank-2.5-lite` | $0.02 / 1M tokens | Cheapest reranker |

**Rate limits**: Required for Voyage sweep — add payment method + ≥$5 credits, then set Tier 1 limits in `.env`. See [MongoDB Setup → Voyage step 3](mongodb-setup.md#3-unlock-tier-1-rate-limits-required-for-40-run-voyage-sweep).

**Example cost** for a 36-run sweep (3 models × 2 methods × 3 chunk sizes × 2 overlaps):
- 1 PDF × ~200 pages × 5 chunks/page = 1,000 chunks/run
- 36 runs × 1,000 chunks × ~100 tokens = 3.6M tokens
- Cost: ~$0.22 at `voyage-3.5-lite` pricing

---

## ⚙️ Environment Variables (`.env`)

### Engine × Location (canonical axes)

Two independent axes select storage. Product names are **shorthand for the usual cloud host**, not a third axis:

| Axis | Values | Meaning |
|------|--------|---------|
| **Engine** (`STORAGE_BACKEND`) | `mongodb` \| `postgres` | Run-state adapter (`mongodb` is the permanent code default — #130). Elasticsearch cannot be this value |
| **Location** (`storage_mode`) | `{engine}-local` \| `{engine}-cloud` | Where that engine lives |

| `storage_mode` | Product wording |
|----------------|-----------------|
| `mongodb-cloud` | **Atlas cloud** |
| `mongodb-local` | **Atlas Local** |
| `postgres-cloud` | **Supabase-hosted Postgres** |
| `postgres-local` | **local pgvector / Postgres** |
| `elasticsearch-local` | **local Elasticsearch** (vector store only; run state defaults to SQLite (ADR-008) unless `STORAGE_BACKEND=mongodb` or `postgres`) |
| `elasticsearch-cloud` | **hosted Elasticsearch** (vector store only) |

- YAML `database_provider` declares **engine intent** (`mongodb` \| `postgres` \| `elasticsearch`). Deprecated input `supabase` normalizes to `postgres` with a warning.
- `configs/supabase/` is a **compatibility path** for Postgres examples — the folder name is not `STORAGE_BACKEND`.
- Compose profiles match mode tokens (`mongodb-local`, `postgres-local`); legacy `local-atlas` / `local-postgres` remain aliases.
- Config↔server **engine** mismatch returns HTTP 422 **before** catalog/index preflight — that 422 text is distinct from missing-extension / missing-index 422s.

Someone says “I’m on Atlas” → ask: **cloud or Local?**
Someone says “I’m on Supabase” → engine is Postgres cloud; local Postgres is `postgres-local`, not Supabase.

Start flags: `./start-services.sh --mongodb-local|cloud` / `--postgres-local|cloud` / `--elasticsearch-local|cloud` / `--redis-local`. `--supabase-local` is an alias for `--postgres-local`; both start the same local pgvector service and use `storage_mode=postgres-local`. It does not start the Supabase CLI/local Supabase stack. `--elasticsearch-local` also starts the run-state store (default `sqlite`, ADR-008; set `STORAGE_BACKEND=mongodb` or `STORAGE_BACKEND=postgres` to override). The old `--local` / `--postgres` flag aliases were removed. Env asymmetry: Elasticsearch needs `ELASTICSEARCH_CLOUD_URL` / `ELASTICSEARCH_LOCAL_URL` (and `ELASTICSEARCH_API_KEY` on a secured cloud). It never uses `MONGODB_ATLAS_CLOUD_URI` / `MONGODB_ATLAS_LOCAL_URI` or `POSTGRES_CLOUD_URL` / `POSTGRES_LOCAL_URL` for the vector lane.

### Split-store: `VECTOR_STORE_BACKEND` (Slice 49B)

`VECTOR_STORE_BACKEND` selects the store used for chunk write/delete/stats/search,
independently of `STORAGE_BACKEND` (which always holds run state — experiments,
runs, results). It defaults to `STORAGE_BACKEND` when unset, so single-store
Mongo/Postgres setups need no change.

**Pairing rule (ii):** a store that can hold run state must equal
`STORAGE_BACKEND` — you cannot point the vector data at a *different*
run-state-capable store (e.g. `STORAGE_BACKEND=mongodb` +
`VECTOR_STORE_BACKEND=postgres` is rejected). A **vector-only** store (one that
cannot host run state) may pair with *either* run-state store. The registered
vector-only store is Elasticsearch; Redis is Slice 53. Local start is
`./start-services.sh --elasticsearch-local` ([elasticsearch-setup.md](elasticsearch-setup.md)).

Settings validation rejects an invalid pairing with:

```text
STORAGE_BACKEND=mongodb with VECTOR_STORE_BACKEND=postgres is not supported:
postgres can hold run state, so it must hold both. Set VECTOR_STORE_BACKEND=mongodb,
or STORAGE_BACKEND=postgres.
```

**Split store (Elasticsearch vectors, Postgres or Mongo run state):**

```bash
STORAGE_BACKEND=postgres
POSTGRES_LOCAL_URL=postgresql://rag:rag@localhost:5433/rag_params_finder
VECTOR_STORE_BACKEND=elasticsearch
ELASTICSEARCH_CLOUD_URL=http://localhost:9200
# ELASTICSEARCH_API_KEY=   # optional, cloud only
# ELASTICSEARCH_INDEX_PREFIX=rpf   # index name rpf-chunks
```

Install the client with `pip install -e ".[elasticsearch]"`. The Docker server
image does that when started with `--elasticsearch-local` or `--elasticsearch-cloud`
(`EXTRAS=elasticsearch`). Without a reachable cluster, `/healthz` is 503 and
sweep preflight is 422.

**Invalid split-store example** (both engines can host run state — rejected at boot):

```bash
STORAGE_BACKEND=mongodb
VECTOR_STORE_BACKEND=postgres   # ✗ rejected: postgres can host run state
```

A missing or placeholder connection URI for **either** store fails server boot
with a `ValueError` naming the setting (e.g. `VECTOR_STORE_BACKEND=elasticsearch
requires ELASTICSEARCH_CLOUD_URL`). An unreachable-but-configured store does **not**
fail boot — it is reported by `GET /healthz` (HTTP 503) and by sweep-submit
preflight (HTTP 422) instead. See
[CLI Reference → `/healthz`](cli-reference.md#-api-endpoints) for the two-store
response shape.

Create a `.env` file in the project root to configure server behavior:

```bash
# Storage backend: "sqlite" (default, automatic, ADR-008) — or "mongodb"/"postgres" as fully
# supported alternatives. Legacy alias: mongo → mongodb
# YAML database_provider (mongodb|postgres|elasticsearch; supabase→postgres) is engine metadata —
# this env selects the adapter.
STORAGE_BACKEND=sqlite

# Vector store backend (OPTIONAL — split-store, Slice 49B). Defaults to
# STORAGE_BACKEND when unset. Pairing rule (ii): a store that can host run
# state must equal STORAGE_BACKEND; a vector-only store (e.g. "elasticsearch")
# may pair with either run-state store. See configuration.md → split-store.
# VECTOR_STORE_BACKEND=elasticsearch
# ELASTICSEARCH_CLOUD_URL=http://localhost:9200   # required when VECTOR_STORE_BACKEND=elasticsearch

# /healthz and db-stats expose storage_mode (four compounds — matches start-services flags):
#   mongodb-local | mongodb-cloud | postgres-local | postgres-cloud
#   elasticsearch-local | elasticsearch-cloud  (vector store only)
# Derived from STORAGE_BACKEND + URI host (Atlas *.mongodb.net vs local;
# Supabase *.supabase.* vs local Docker). Not the same as YAML database_provider.

# MongoDB Atlas (REQUIRED when STORAGE_BACKEND=mongodb)
MONGODB_ATLAS_CLOUD_URI=mongodb+srv://<user>:<pass>@<cluster>.mongodb.net/rag_params_finder

# Postgres/pgvector (REQUIRED when STORAGE_BACKEND=postgres)
# One backend for local Docker and Supabase-hosted Postgres.
# Set POSTGRES_CLOUD_URL (Supabase) or POSTGRES_LOCAL_URL (Docker). Cloud wins when both are set.
# Local container:  ./start-services.sh --postgres-local
# POSTGRES_LOCAL_URL=postgresql://rag:rag@localhost:5433/rag_params_finder
# Supabase-hosted (TLS applied automatically for hosted hosts):
# POSTGRES_CLOUD_URL=postgresql://postgres.<ref>:<password>@aws-0-<region>.pooler.supabase.com:5432/postgres
# POSTGRES_CLOUD_URL=...   # same URI; used only if POSTGRES_CLOUD_URL is empty
# POSTGRES_POOL_MAX_SIZE=10
# POSTGRES_POOL_TIMEOUT_S=30
# Full checklist: docs/user-guide/postgres-setup.md

# Voyage AI (OPTIONAL — only if using Voyage models)
VOYAGE_API_KEY=vo-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# Voyage rate limits — free tier defaults (override for Tier 1 Voyage sweep)
VOYAGE_RPM_LIMIT=3        # Requests per minute (free tier)
VOYAGE_TPM_LIMIT=10000    # Tokens per minute (free tier)
# Tier 1 (configs/mongodb/example-voyage.yaml): VOYAGE_RPM_LIMIT=2000 VOYAGE_TPM_LIMIT=16000000

# SIE (OPTIONAL — only if using provider: sie or POST /api/v1/sweep)
# SIE_ENABLED = on/off (same for remote and local Docker)
# SIE_ENDPOINT = where to connect | SIE_API_KEY = auth when required
# Path A — remote gateway (no local Docker):
SIE_ENABLED=false
# SIE_ENDPOINT=https://your-sie-gateway.example.com
# SIE_API_KEY=your_gateway_token
# Path B — self-hosted Docker on :8720 (only when no remote gateway):
# SIE_ENDPOINT=http://localhost:8720
# SIE_ENDPOINT=http://host.docker.internal:8720   # server in Docker, SIE on host
# HF_TOKEN=hf_...   # Docker path only — optional for ungated models (BGE-M3, Stella-v5); required for gated models (e.g. naver/splade-v3)

# Aim experiment tracking (OPTIONAL — UI via ./scripts/docker/aim-ui.sh)
# AIM_REPO=.aim      # Docker sets /app/.aim automatically

# MongoDB /healthz ping timeout (ms) — keep below Docker healthcheck (10s)
# HEALTH_CHECK_MONGODB_TIMEOUT_MS=5000

# Search result ranking tiebreaker (NEW in v0.11.0)
# When multiple configs achieve the same max score, this setting determines
# which average metric is used for ranking.
#
# Options:
#   - "query_avg" (default, RECOMMENDED): Weighted per-query average
#     Each query contributes equally, preventing queries with many results
#     from dominating the average. Fairer representation of config performance.
#
#   - "chunk_avg" (legacy): Unweighted chunk-level average
#     Each chunk contributes equally. Queries that return more chunks have
#     more weight. Use only if you need backward compatibility.
#
TIEBREAKER_METRIC=query_avg

# Server URL (used by CLI)
SERVER_URL=http://localhost:8001

# Recovery on boot (auto-retry interrupted runs)
RECOVER_ON_BOOT=false

# Logging
LOG_LEVEL=INFO  # DEBUG for verbose output

# Atlas Admin API (OPTIONAL — for cluster quota display in dashboard)
ATLAS_PUBLIC_KEY=your-atlas-public-key
ATLAS_PRIVATE_KEY=your-atlas-private-key
ATLAS_GROUP_ID=24-char-project-id
ATLAS_CLUSTER_NAME=YourClusterName  # leave blank to auto-detect from MONGODB_ATLAS_CLOUD_URI

# Manual storage limit override (MB)
# When > 0, skips Atlas API auto-detect
MONGODB_STORAGE_LIMIT_MB=0

# CORS Configuration (ADVANCED — for production deployment)
# Comma-separated list of allowed origins. Defaults work for local development.
# CORS_ORIGINS=http://localhost:5374,http://127.0.0.1:5374,http://localhost:3000
# CORS_ALLOW_LOCALHOST_ORIGIN_REGEX=true  # Auto-allow localhost/127.0.0.1/[::1] on any port
```

**DO NOT commit `.env` to git** — it's already in `.gitignore`.

### Query Avg vs Chunk Avg: Which to Use?

**Use `query_avg` (default)** unless you have a specific reason not to. It's fairer because:

| Scenario | Chunk Avg (unweighted) | Query Avg (weighted) |
|---|---|---|
| Query 1 returns 5 chunks (scores: 100, 100, 95, 90, 85) | Avg = 94% | Avg = 94% |
| Query 2 returns 3 chunks (scores: 80, 75, 70) | Avg = 75% | Avg = 75% |
| **Combined config avg** | **(100+100+95+90+85+80+75+70)/8 = 87%** ← Query 1 dominates (5/8 = 62.5% weight) | **(94 + 75)/2 = 84.5%** ← Each query weighted equally (50% each) |

Query avg prevents high-scoring queries with many results from hiding poorly-performing queries with few results.

**When to use `chunk_avg`**: You have existing experiments ranked with the old method and want consistency for comparison. New experiments should use `query_avg`.

### Embedding Cache Backend (Advanced)

Controls where pre-computed DoubleWord embedding vectors are cached between
runs (Slice 54). SQLite is the default and requires no extra service.

| Variable | Default | Description |
|---|---|---|
| `EMBEDDING_CACHE_BACKEND` | `sqlite` | `sqlite` or `redis` — where to persist embedding vectors |
| `EMBEDDING_CACHE_PATH` | `.rpf_cache/embeddings.sqlite` | SQLite file path (ignored when backend is `redis`) |
| `EMBEDDING_CACHE_REDIS_TTL_S` | `604800` | Redis key TTL in seconds (default 7 days). Keys expire and re-embed on the next run. `0` disables TTL (keys never expire). |

**When to use Redis:** your experiments run on multiple hosts that share a
single Redis instance, and you want them to reuse each other's embedding cache.
Single-host setups do not need Redis — SQLite WAL is sufficient.

**Redis instance layout (option a — one instance, DECISIONS #273):**

The same Redis instance can serve both the vector store (`VECTOR_STORE_BACKEND=redis`)
and the embedding cache. Use `--maxmemory-policy volatile-lru` so only cache
keys (which carry a TTL) are evictable; vector keys are written without a TTL
and are never evicted.

```bash
EMBEDDING_CACHE_BACKEND=redis
REDIS_URL=redis://localhost:6379
EMBEDDING_CACHE_REDIS_TTL_S=604800  # 7 days
```

Install the client: `pip install -e ".[redis]"`. The `redis-local` Docker
profile already includes `--maxmemory-policy volatile-lru` — see
[redis-setup.md](redis-setup.md#embedding-cache).

### CORS Configuration (Advanced)

**For production deployment only.** Local development defaults work out of the box.

| Variable | Default | Description |
|----------|---------|-------------|
| `CORS_ORIGINS` | `http://localhost:5374,http://127.0.0.1:5374,http://localhost:3000,http://127.0.0.1:3000` | Comma-separated list of allowed origins for CORS |
| `CORS_ALLOW_LOCALHOST_ORIGIN_REGEX` | `true` | When true, automatically allow localhost/127.0.0.1/[::1] on any port via regex |
| `SIE_ENABLED` | `false` | **Master on/off** for SIE — not local-vs-remote; set `true` when you want the server to use SIE (either path) |
| `SIE_ENDPOINT` | `http://localhost:8720` | **Where** to connect — remote gateway URL or local Docker (`host.docker.internal:8720` when server is in Docker) |
| `SIE_API_KEY` | — | **Auth** — Bearer token when gateway requires it; usually empty for local Docker |
| `HF_TOKEN` | — | HuggingFace token for **self-hosted Docker only** — **optional** for ungated models (BGE-M3, Stella-v5); **required** for gated models such as `naver/splade-v3` |
| `AIM_REPO` | `.aim` | Path to Aim experiment repo (Docker: `/app/.aim`; UI: `./scripts/docker/aim-ui.sh`) |
| `HEALTH_CHECK_MONGODB_TIMEOUT_MS` | `5000` | MongoDB ping timeout for `/healthz` (ms) |

**When to customize**:
- Deploying the dashboard on a custom domain (e.g., `https://rag-finder.example.com`)
- Running the frontend on a non-standard port in production
- Tightening security by disabling the localhost regex in production

**Example for production**:
```bash
CORS_ORIGINS=https://rag-finder.example.com,https://api.example.com
CORS_ALLOW_LOCALHOST_ORIGIN_REGEX=false  # Disable regex, use explicit list only
```

**Security note**: The regex pattern `^https?://(localhost|127\.0\.0\.1|\[::1\])(:\d+)?$` only matches localhost addresses — it does **not** open CORS to arbitrary hosts. Safe for local development; disable for production if using `CORS_ORIGINS` explicitly.

---

## 👉 See Also

- [Getting Started](getting-started.md) — environment setup and first experiment
- [MongoDB Setup](mongodb-setup.md) — Atlas and Voyage account setup
- [CLI Reference](cli-reference.md) — how to submit a config and monitor runs
- [Dashboard Guide](dashboard-guide.md) — interpreting results and scores (including tiebreaker logic)
- [Extending the System](../contributor-guide/extending.md) — adding new models or chunking methods
