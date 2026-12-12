# Troubleshooting

![MongoDB](https://img.shields.io/badge/MongoDB_Atlas-47A248?logo=mongodb&logoColor=white)
![Postgres](https://img.shields.io/badge/Postgres_pgvector-4169E1?logo=postgresql&logoColor=white)
![Elasticsearch](https://img.shields.io/badge/Elasticsearch-005571?logo=elasticsearch&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?logo=redis&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![Voyage AI](https://img.shields.io/badge/Voyage_AI-FF6B6B)
![SIE](https://img.shields.io/badge/SIE-Superlinked_Inference_Engine-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)

Common errors and how to fix them.

---

## 🔍 Vector index not found

**Symptom**: server logs show `Search index 'vector_index' not found` or queries return no results.

**Cause**: Search indexes are missing or not yet **ACTIVE**. On M0 free tier they must be created manually; on M10+ check server logs for auto-creation failures.

**Fix**: Full steps → [MongoDB Setup → step 6](mongodb-setup.md#6-create-search-indexes-m0--required-before-sweep). Quick reference — **Voyage models** (1024-dim), name: `vector_index_1024`:
```json
{
  "fields": [
    { "type": "vector", "path": "embedding", "numDimensions": 1024, "similarity": "cosine" },
    { "type": "filter", "path": "experiment_id" },
    { "type": "filter", "path": "embedding_model" },
    { "type": "filter", "path": "chunking_method" },
    { "type": "filter", "path": "chunk_size" },
    { "type": "filter", "path": "overlap" }
  ]
}
```

**Local models** (384-dim) — name: `vector_index_384`:
```json
{
  "fields": [
    { "type": "vector", "path": "embedding", "numDimensions": 384, "similarity": "cosine" },
    { "type": "filter", "path": "experiment_id" },
    { "type": "filter", "path": "embedding_model" },
    { "type": "filter", "path": "chunking_method" },
    { "type": "filter", "path": "chunk_size" },
    { "type": "filter", "path": "overlap" }
  ]
}
```

Both indexes can coexist on the same `chunks` collection — the server selects the correct one automatically based on the model. Wait **~1–2 minutes** for the index to build before running queries.

---

## 🚫 Search index preflight failed

**Symptom**: CLI or API returns **422** on submit, or experiment status is `failed` immediately with `error_message` mentioning search indexes. Server logs show `search index preflight failed`.

Preflight is backend-aware — jump to the section for your `STORAGE_BACKEND`:

| Backend | What preflight checks | Section |
|---|---|---|
| `mongodb` | Atlas Search indexes on `chunks` + cluster quota | below |
| `postgres` | `vector` extension + HNSW/GIN indexes from `schema.sql` | [Postgres index preflight](#-postgres-index-preflight-failed) |

### MongoDB / Atlas

**Cause**: Before any run starts, the server checks that your YAML's required Atlas Search indexes exist on `chunks` and that the cluster has free quota to create any missing ones. Failure happens when:

- Required indexes are **missing** on `chunks` (common on M0 — manual creation required)
- Required indexes are still **building** (not yet READY)
- Cluster search-index **quota is exhausted** (M0 allows **3 indexes cluster-wide** across all databases/collections)
- **Unknown indexes** from other projects consume all slots

**Required indexes per config** (derived automatically):

| Config pattern | Required on `chunks` |
|---|---|
| Local + dense only | `vector_index_384` |
| Local + sparse/hybrid | `vector_index_384` + `text_search_index` |
| Voyage + dense only | `vector_index_1024` |
| Voyage + sparse/hybrid | `vector_index_1024` + `text_search_index` |

**Fix**:

On **experiment submit**, the server now **automatically reconciles** Atlas Search indexes before failing:

1. Drops **failed** indexes on `chunks` (e.g. a dimension-mismatch build).
2. Drops **surplus** project indexes on `chunks` not required by your YAML (e.g. `vector_index_384` when running an SIE/Voyage sweep).
3. Prunes **unknown** indexes cluster-wide if quota is still exhausted.
4. Creates any **missing required** indexes.

At **server boot**, only standard MongoDB indexes are ensured and unknown Atlas Search indexes are pruned — vector/text indexes are provisioned per config at submit time (not all four at once).

Configs that require vector dimensions above Atlas's **4096** limit (e.g. SPLADE-v3 / `vector_index_30522`) are rejected immediately with a clear error — no manual index swap will fix those.

Manual commands remain for inspection and full reset:

```bash
# 1. Inspect cluster-wide index usage
rag-params-finder indexes list

# 2. Free quota — drop unknown indexes and ensure required ones exist
rag-params-finder indexes reset

# 3. On M0, create any still-missing indexes manually in Atlas UI
#    → MongoDB Setup step 6
```

If `indexes list` shows 3/3 with unknown indexes, run `indexes reset` before submitting again.

On **M10+**, the server attempts programmatic creation when slots are available; restart uvicorn and check logs if creation fails.

---

## 🚫 Config engine mismatch (database_provider ≠ STORAGE_BACKEND)

**Symptom**: submit returns **422** starting with `Config engine mismatch: database_provider=... but server storage_backend=...`.

**Cause**: YAML `database_provider` does not match the active vector store (`VECTOR_STORE_BACKEND`, which defaults to `STORAGE_BACKEND`). The 422 text says `server storage_backend=`; that value is the vector store. This check runs **before** search-index / SIE preflight and before any experiment row is written. It is **not** the same as catalog/index missing-object 422s.

**Fix** (pick one):

1. Restart with the flag named in the error (`./start-services.sh --mongodb-local|cloud` or `--postgres-local|cloud`).
2. Or submit a matching example config (`configs/mongodb/example-*.yaml` vs `configs/supabase/example-*.yaml`).

`database_provider: supabase` is accepted but normalizes to `postgres` — it will not fix a Mongo server.

---

## 🚫 Postgres index preflight failed

**Symptom**: with `STORAGE_BACKEND=postgres`, submit returns **422** naming missing `chunks_*` indexes or the `vector` extension.

**Cause**: Postgres has no Atlas-style quota or Admin API — indexes are declared in [`server/db/postgres/schema.sql`](../../server/db/postgres/schema.sql) and applied when the connection pool first opens. Preflight only **introspects** the catalog, so a 422 here means bootstrap did not complete (wrong database, insufficient privileges, or a partially applied schema).

**Required catalog objects**:

| Object | Kind |
|---|---|
| `vector` | extension |
| `chunks_embedding_384_hnsw` | HNSW index (local / 384-dim models) |
| `chunks_embedding_1024_hnsw` | HNSW index (Voyage / SIE 1024-dim models) |
| `chunks_text_search_gin` | GIN index on generated `text_search` column (sparse / hybrid) |

**Fix**:

```bash
# 1. See which objects are PRESENT vs MISSING
rag-params-finder indexes list

# 2. Re-run schema bootstrap by restarting the server (idempotent DDL)
#    Docker:  ./start-services.sh --postgres-local
#    Host:    uvicorn server.main:app --reload --port 8001

# 3. Confirm the backend and mode the server actually resolved
curl -sS http://127.0.0.1:8001/healthz | python3 -m json.tool
```

`indexes reset` is **Atlas-only** — it does not apply to Postgres. If objects are still missing after a restart, check that `POSTGRES_CLOUD_URL` / `POSTGRES_LOCAL_URL` points at the database you expect and that the role may `CREATE EXTENSION` (see [Postgres Setup](postgres-setup.md)).

---

## 🔍 Full Text Search index not found (sparse/hybrid)

**Symptom**: server logs show `Search index 'text_search_index' not found` or sparse/hybrid runs fail immediately.

**Cause**: The server attempts to create this index automatically on startup, but programmatic creation is not supported on **free-tier clusters (M0/M2/M5)**.

**Fix**:

If you're on a free-tier cluster and see this error:

1. Atlas UI → your cluster → **Browse Collections** → `chunks` collection → **Search Indexes** tab
2. **Create Search Index** → JSON Editor → name: `text_search_index`
3. Paste:

```json
{
  "mappings": {
    "dynamic": false,
    "fields": {
      "text": [{ "type": "string" }],
      "experiment_id": [{ "type": "token" }],
      "embedding_model": [{ "type": "token" }]
    }
  }
}
```

Wait ~1–2 minutes. The `text_search_index` and your vector indexes coexist on the same `chunks` collection.

**On paid clusters (M10+)**: If this error occurs, check server logs for creation failures and restart the server.

**Note**: If you only use `dense` retrieval, you do not need this index.

---

## ⚠️ Dimension mismatch (local vs Voyage models)

**Symptom**: vector search fails with a dimension error, or results are nonsensical.

**Cause**: local models produce 384-dim embeddings; Voyage models produce 1024-dim. Vectors from different models cannot be compared in the same search index.

**Fix**:
- Each embedding model needs its own Atlas vector index (`vector_index_384` or `vector_index_1024`)
- Never mix providers within the same experiment config (the system validates this at config load time)
- The server automatically routes to the correct index via `get_index_name(model)` in `server/core/retriever_mongo.py`

---

## ⚠️ Provider/model mismatch

**Symptom**: `ValidationError` when running the CLI — error message mentions provider and model name mismatch.

**Cause**: Config has `provider: local` but lists a Voyage model name (or vice versa).

**Fix**: Make sure `provider` matches the model:
```yaml
# Correct — local provider with local model
embedding:
  provider: local
  models:
    - all-MiniLM-L6-v2

# Correct — voyage provider with Voyage model
embedding:
  provider: voyage
  models:
    - voyage-3.5-lite

# Wrong — will fail validation immediately
embedding:
  provider: local
  models:
    - voyage-3.5-lite   # ERROR: voyage model with local provider
```

---

## ⏱️ Voyage API rate limit hit

**Symptom**: `voyageai.error.RateLimitError: Rate limit exceeded` in server logs; run status shows `failed`.

**Fix**:
- Complete [MongoDB Setup → Voyage step 3](mongodb-setup.md#3-unlock-tier-1-rate-limits-required-for-40-run-voyage-sweep) (payment method + ≥$5 credits + `.env` limits)
- Check usage and org limits at [dash.voyageai.com/usage](https://dash.voyageai.com/usage) and [organization rate limits](https://dashboard.voyageai.com/organization/rate-limits)
- **Free tier** (no payment method): 3 RPM / 10,000 TPM — server defaults match this
- **Tier 1** (payment method + credits): 2,000 RPM; TPM per model (e.g. `voyage-4-lite` / `voyage-3.5-lite` → 16M, `voyage-4` / `voyage-3.5` → 8M, `rerank-2.5-lite` → 4M). See [Voyage rate limits](https://docs.voyageai.com/docs/rate-limits) and `.env.example`
- Set `VOYAGE_RPM_LIMIT` and `VOYAGE_TPM_LIMIT` in `.env` to **match or stay slightly below** your tier (restart uvicorn after changing)
- If limits are too **low**, sweeps are slow but safe; if too **high**, you get 429s (retry/backoff applies)
- Switch to `provider: local` for testing (no API key, no rate limits)

---

## 📄 voyage-context-3 token limit exceeded

**Symptom**: server logs or Voyage API error:

```
Request to model 'voyage-context-3' failed. The example at index 0 in your batch has too many tokens
and does not fit into the model's context window of 32000 tokens.
```

**Cause**: `voyage-context-3` embeds document chunks via the **contextualized** API, which shares context across chunks in each segment. Voyage does **not** truncate contextualized inputs. Either:

1. The **combined tokens** of all chunks in one segment exceeded 32K (common on long PDFs), or
2. A **single chunk** exceeded 32K tokens (oversized `chunk_size`).

**Fix**:

- **Server ≥ 2026-05-19**: the embedder automatically splits long documents into ~30K-token segments. Restart uvicorn and re-run. Check logs for `Split N chunks into M contextualized segments`.
- If a **single chunk** is too large, reduce `chunk_sizes` in your YAML (e.g. `[256, 512]` not `[8192, 16384]`).
- For documents that still fail, temporarily disable `voyage-context-3` and use `voyage-3.5-lite` or `voyage-4-lite` (standard per-chunk embedding, no shared context).

**Note**: only `voyage-context-3` uses this API. All other registered Voyage models route through `client.embed()` and are not subject to the 32K per-segment limit.

---

## ⏱️ Elapsed time or ETA looks wrong (hours instead of minutes)

**Symptom**: Progress card shows elapsed time in hours when the sweep has only been running a few minutes, or Duration on a completed experiment is inflated.

**Cause** (fixed in server ≥ 2026-05-23):

1. **Timezone-naive timestamps** — older experiments stored `datetime.utcnow()` without UTC timezone info. JSON responses lacked the `Z` suffix, so browsers interpreted timestamps as local time.
2. **`started_at` set at submission** — duration included queue/wait time before the first pipeline run began.

**Fix**:

- **New experiments**: server writes timezone-aware UTC datetimes (`datetime.now(timezone.utc)`) and PyMongo is configured with `tz_aware=True`. `started_at` is set when the **first run** actually starts.
- **Existing experiments** with wrong elapsed/duration: timestamps in MongoDB may still be naive. Re-run sweeps or manually update `started_at` / `completed_at` fields in Atlas if historical duration matters.

---

## 🔁 Experiment stuck `running` or shows `partial` after server restart

**Symptom**: Dashboard shows an experiment as `running` for hours/days, or `partial` with many “Not Started” runs after you restarted uvicorn (`--reload`) or the server crashed mid-sweep.

**Cause**: Sweep execution runs in FastAPI `BackgroundTasks` (in-memory only). When the process dies, MongoDB may still show `status: running` and in-flight runs mid-phase — even though nothing is executing.

**Automatic fix (server ≥ 2026-05-19)**: On every server start, `reconcile_orphaned_experiments()` in `server/core/startup_reconciliation.py`:

1. Finds experiments still marked `running`
2. Marks in-flight runs as `interrupted` with error *“Interrupted — server restarted while run was in progress”*
3. Recomputes experiment status → usually `partial` when some runs completed and others never started

**What to do**:

1. Restart the server once — reconciliation runs at startup (check logs for `Reconciled N orphaned experiment(s)`)
2. On the detail screen, verify outcome metrics: **Successful + Failed + Interrupted + Not Started = Total**
3. To finish remaining parameter combos: **`rag-params-finder resume <experiment-id>`** if status is `paused`, or pause a running sweep first then resume later. Alternatively submit a trimmed YAML for missing combos, or wait for Slice 10 `recover` (retry failed/interrupted runs in-place)
4. For Bayesian experiments, if the experiment is `partial`, this can be a graceful sampler stop when duplicate or low-value candidates are pruned before execution. The detail page may show `discarded_trials`; compare with `attempted_trials` and `planned_trials` in `bayesian_summary` to confirm intent.

**Prevention during long sweeps**:

- Avoid editing server code (triggers `--reload`) while a large sweep is running
- Run uvicorn **without** `--reload` for production-length sweeps: `uvicorn server.main:app --port 8001`

**Note**: `RECOVER_ON_BOOT=true` does **not** yet retry interrupted runs — it only logs a reminder. Status reconciliation always runs regardless of that flag.

---

## 🌀 Dashboard stuck on "Loading…" or "Checking for experiments"

**Symptom**: browser shows a loading spinner indefinitely, "Waiting for the server to finish this refresh cycle", or a "Failed to fetch" error — often while a CLI sweep is embedding/chunking on the server.

| Cause | Fix |
|---|---|
| Server not running | Start with `uvicorn server.main:app --reload --port 8001`; verify at `http://localhost:8001/healthz` |
| API starved during heavy sweep *(older builds)* | Restart uvicorn after upgrading — sweeps now run on a dedicated thread pool so `GET /experiments` stays responsive |
| Vector DB stats still loading | Stats load separately and may lag; the experiment **list** should appear within a few seconds even during a sweep |
| Request timed out (30s) | Normal under extreme Atlas load; wait for the next 2s poll or open `http://127.0.0.1:8001/healthz` to confirm the process is alive |
| Wrong server port | Check `SERVER_URL` in `.env` matches the port uvicorn is using |
| CORS error | Hard-refresh the browser (`Cmd+Shift+R`); restart server |
| Frontend pointing at wrong URL | Check `frontend/src/services/apiClient.ts` base URL matches server port |

---

## 🗄️ Chunks not appearing in Atlas

**Symptom**: experiment completes but the `chunks` collection in Atlas is empty or the run count is zero.

**Possible causes**:
- MongoDB connection lost during the STORING phase — check server logs for `pymongo` errors
- Atlas free-tier storage quota exceeded (512 MB limit on M0) — check **Metrics → Storage** in the Atlas UI
- Vector index not yet built — chunks are stored but queries fail silently

**Debug steps**:
```bash
# Tail server logs for MongoDB or storage errors
tail -f server.log | grep -i "mongo\|store\|chunk"
```

Then check Atlas UI → **Metrics → Operations** for write failures.

---

## 🗑️ Deleting Experiments

**Use the CLI or dashboard** for safe deletion with cascade cleanup:

**CLI**:
```bash
# Delete with confirmation prompt
rag-params-finder delete <experiment-id>

# Delete without confirmation (use with caution)
rag-params-finder delete <experiment-id> --force
```

**Dashboard**:
- **Experiments list**: Select one or more experiment cards, then click **Delete N** in the selection bar
- **Experiment detail**: Click **Delete** in the experiment overview

Both methods:
- Show a confirmation modal with experiment details
- Prevent deletion of **running** experiments (pause or cancel first; **paused** experiments can be deleted)
- Cascade delete across all collections (experiments, run_status, chunks, results)
- Display deletion statistics after completion

**Manual cleanup** (if needed):
```javascript
// Only use if CLI/dashboard unavailable — otherwise use the delete command
const exp_id = "your-experiment-id"
db.experiments.deleteOne({experiment_id: exp_id})
db.run_status.deleteMany({experiment_id: exp_id})
db.chunks.deleteMany({experiment_id: exp_id})
db.results.deleteMany({experiment_id: exp_id})
```

⚠️ **Warning:** Manual deletion bypasses validation (can delete running experiments) and provides no statistics.

---

## Docker

**Symptom**: `./start-services.sh` fails, health check reports MongoDB error, or dashboard cannot reach the API.

| Cause | Fix |
|---|---|
| Docker not running | Start Docker Desktop; verify with `docker info` |
| `rag-params-finder: command not found` after setup | Activate the project virtual environment and run `uv pip install -e .` from the repository root. Verify with `rag-params-finder version`; see [Getting Started](getting-started.md#-install). |
| `uv` says hardlinks failed and it is falling back to copies | This is a performance warning; let installation finish. Set `UV_LINK_MODE=copy` to suppress it. If installation exits unsuccessfully, inspect the final error lines. |
| Docker on Windows says a mounted folder is unavailable, mount denied, or service cannot start | Allow Docker Desktop to access the repository folder under its file-sharing settings (label varies by backend/version), then retry. With WSL 2, enable Docker integration for the distribution and keep the repository in the WSL Linux filesystem. See [QUICKSTART](../../QUICKSTART.md) and [Docker's mount troubleshooting guide](https://docs.docker.com/desktop/troubleshoot-and-support/troubleshoot/topics/#using-mounted-volumes-and-getting-runtime-errors-indicating-an-application-file-is-not-found-access-to-a-volume-mount-is-denied-or-a-service-cannot-start). |
| Placeholder `.env` | Set real `MONGODB_ATLAS_CLOUD_URI` / `MONGODB_ATLAS_LOCAL_URI` (not `your_mongodb_atlas_uri_here`); use `NONINTERACTIVE=1` for fail-fast without prompts |
| Port 8001 or 5374 in use | Stop local `uvicorn` / `npm run dev`, or use `./start-services.sh` port-conflict menu |
| Atlas unreachable from container | Atlas **Network Access** must allow your IP (or `0.0.0.0/0` for dev); check `curl http://localhost:8001/healthz` → `"mongodb": "ok"` |
| Missing `input_data/` | Create `input_data/pdfs/` and add PDFs referenced in your config YAML |
| Prod dashboard API errors | Browser must use `http://localhost:8001` — set via `VITE_API_URL` at image build time (default in Compose) |
| Dev profile proxy errors | Ensure `vite.config.ts` proxy targets `http://server:8001` (Compose service name, not `127.0.0.1`) |
| Build fails with ``No such file or directory: 'g++'`` while building `aim` (Apple Silicon / linux-arm64) | `aim` has no arm64 wheel and compiles from source. The server image's builder stage installs `g++` for this; if you see the error, rebuild with `./start-services.sh --force-build` and make sure `docker/server.Dockerfile` still has the `g++` install in `base-builder` |
| Server shows `unhealthy` and the dashboard never starts, though `curl localhost:8001/healthz` works | The server image has no `curl`; Compose healthchecks must use Python (`python -c "import urllib.request; ..."`). A healthcheck calling `curl` fails with `executable file not found` — check `docker inspect rag-params-finder-server --format '{{json .State.Health}}'` |

**Logs**:

```bash
docker compose logs server --tail 50
docker compose logs frontend --tail 50
```

**Stop / reset**:

```bash
./stop-services.sh    # option 1: standard stop (keeps hf_cache volume)
```

Spec: [SLICE-14-DOCKER-COMPOSE.md](../plan/slices/03-platform/SLICE-14-DOCKER-COMPOSE.md).

---

## 🔧 Environment Variables Reference

| Variable | Required | Default | Description |
|---|---|---|---|
| `STORAGE_BACKEND` | No | `sqlite` | Run-state adapter: `sqlite` (default, automatic, ADR-008) or `mongodb` (legacy alias `mongo`) or `postgres` (local Docker or Supabase-hosted Postgres) — both remain fully supported alternatives |
| `VECTOR_STORE_BACKEND` | No | `STORAGE_BACKEND` | Chunk store. Pairing rule (ii): a store that can host run state must equal `STORAGE_BACKEND`. `elasticsearch` is a vector-only store (optional `[elasticsearch]` extra). Docker profiles and the setup guide land in Slice 51. See [configuration.md](configuration.md) |
| `ELASTICSEARCH_CLOUD_URL` / `ELASTICSEARCH_LOCAL_URL` | When `VECTOR_STORE_BACKEND=elasticsearch` | — | Elasticsearch URL. Required at boot when that backend is selected |
| `ELASTICSEARCH_API_KEY` | No | — | Optional Elasticsearch API key for cloud. Server-side only; never logged |
| `ELASTICSEARCH_INDEX_PREFIX` | No | `rpf` | Chunks index name prefix (`rpf` → `rpf-chunks`) |
| `MONGODB_ATLAS_CLOUD_URI` / `MONGODB_ATLAS_LOCAL_URI` | When `STORAGE_BACKEND=mongodb` | — | MongoDB Atlas / Atlas Local connection string |
| `POSTGRES_CLOUD_URL` | When `STORAGE_BACKEND=postgres` (cloud) | — | Hosted Postgres / Supabase connection string. Cloud wins when both URL vars are set |
| `POSTGRES_LOCAL_URL` | When `STORAGE_BACKEND=postgres` (local) | — | Local pgvector Docker connection string |
| `VOYAGE_API_KEY` | No | — | Voyage AI API key (only if using Voyage models) |
| `SERVER_URL` | No | `http://localhost:8001` | FastAPI server URL (used by CLI) |
| `VOYAGE_RPM_LIMIT` | No | `3` | Voyage requests-per-minute limit (throttle guard; free-tier default) |
| `VOYAGE_TPM_LIMIT` | No | `10000` | Voyage tokens-per-minute limit (free-tier default) |
| `ATLAS_PUBLIC_KEY` | No | — | Atlas Admin API public key — enables cluster tier + storage quota in dashboard |
| `ATLAS_PRIVATE_KEY` | No | — | Atlas Admin API private key |
| `ATLAS_GROUP_ID` | No | — | 24-char Atlas **project** ID (from cloud.mongodb.com URL) |
| `ATLAS_CLUSTER_NAME` | No | *(from URI)* | Cluster name for tier/quota lookup; parsed from `MONGODB_ATLAS_CLOUD_URI` / `MONGODB_ATLAS_LOCAL_URI` host if omitted |
| `MONGODB_STORAGE_LIMIT_MB` | No | `0` | Manual cluster quota override (MB). `0` = try Atlas API; omit quota/tier UI if unavailable |
| `RECOVER_ON_BOOT` | No | `false` | Stored in experiment metadata for the dashboard. **Status reconciliation on boot always runs.** Automatic **retry** of interrupted runs is not implemented yet ([Slice 10](../plan/slices/01-core-pipeline/SLICE-10-RUN-RECOVERY.md)). |
| `LOG_LEVEL` | No | `INFO` | Logging verbosity (`DEBUG` for verbose output) |

---

## 🗄️ MongoDB Atlas Collections Reference

| Collection | Purpose | Key Indexes |
|---|---|---|
| `chunks` | Text chunks + embeddings | Vector index on `embedding` (cosine, 384 or 1024-dim) + filter fields |
| `experiments` | Experiment metadata + sweep config | `created_at`, `status` |
| `run_status` | Per-run phase tracking | `experiment_id`, `phase` |
| `results` | Per-query top-K results | `experiment_id`, `query_id` |

---

## SIE (Superlinked Inference Engine)

**Remote gateway (preferred):** `SIE_ENABLED=true` (on/off), `SIE_ENDPOINT`, and `SIE_API_KEY` when auth is required — no local Docker.

**Self-hosted Docker (fallback):** same `SIE_ENABLED=true`; set `SIE_ENDPOINT` to local URL — see **[SIE Provider Setup](sie-setup.md)**.

Quick reference for the most common SIE problems:

| Symptom | Cause | Fix |
|---|---|---|
| `SIE unreachable at https://...` | Bad `SIE_ENDPOINT` or `SIE_API_KEY` | Verify gateway URL and Bearer token — [Path A](sie-setup.md#path-a--remote-gateway-no-docker) |
| `curl /health` → 404 *(Docker path)* | SIE uses `/healthz`, not `/health` | Use `curl http://localhost:8720/healthz` |
| 503 from `/v1/encode` *(Docker path)* | Model still downloading/loading | Poll encode until HTTP 200 — see [warm-up §3](sie-setup.md#3-wait-for-the-model-to-warm-up) |
| **502 from `/v1/encode`** | **Terminal model load failure** | Restart container; see [502 Bad Gateway](sie-setup.md#encode-returns-502-bad-gateway) |
| App `/health` → `sie: disabled` | Default — SIE not enabled | Set `SIE_ENABLED=true` when gateway or Docker is ready |
| App `/health` → `sie: unreachable` | Gateway down or wrong endpoint | Check `SIE_ENDPOINT` / `SIE_API_KEY`; for Docker see connection refused below |
| Connection refused on 8720 *(Docker path)* | Container not running or wrong port mapping | `docker ps`; restart with `-p 8720:8080` |

---

## Postgres / pgvector

Use this section when `STORAGE_BACKEND=postgres` (local `./start-services.sh --postgres-local` or hosted `./start-services.sh --postgres-cloud`). Full setup → [Postgres Setup](postgres-setup.md).

### Connection refused / pool fails on boot

**Symptom**: server logs `POSTGRES_CLOUD_URL not set` or `connection refused` on port 5433.

**Cause**: Postgres container not running, wrong port, or `STORAGE_BACKEND=postgres` without `POSTGRES_CLOUD_URL` / `POSTGRES_LOCAL_URL`.

**Fix**:
1. Start local pgvector: `./start-services.sh --postgres-local` (or container-only: `./start-services.sh postgres start`)
2. Confirm health: `./start-services.sh postgres status` (or `./scripts/docker/health-check.sh`)
3. Host CLI / native server: `export STORAGE_BACKEND=postgres` and `export POSTGRES_LOCAL_URL=postgresql://rag:rag@localhost:5433/rag_params_finder`
4. Confirm `GET http://localhost:8001/healthz` reports `"storage_backend": "postgres"` and postgres status `ok`

### Missing pgvector extension

**Symptom**: schema bootstrap fails with `type "vector" does not exist` or similar.

**Cause**: The image is plain Postgres without the `vector` extension, or `schema.sql` was applied before the extension install.

**Fix**: Use `pgvector/pgvector:0.8.5-pg16` (compose default). Recreate the volume:
`./start-services.sh postgres reset && ./start-services.sh --postgres-local`
so `schema.sql` re-runs on first pool open.

### Dimension mismatch (`embedding_384` vs `embedding_1024`)

**Symptom**: insert/query fails because the embedding width does not match a vector column, or dense search returns empty for the wrong model.

**Cause**: Local models use 384-dim (`embedding_384`); Voyage / SIE dense models use 1024-dim (`embedding_1024`). Mixing widths into one column is rejected.

**Fix**: Keep `embedding.provider` / model consistent with the run. Check `docs/user-guide/postgres-setup.md` for the dual-column layout. Dense retrieval always filters by `embedding_model` so incompatible vectors are not mixed at query time.

### Schema not applied / empty tables

**Symptom**: CRUD fails with `relation "experiments" does not exist`.

**Cause**: Schema is applied when the Postgres pool opens (first storage I/O), not during Mongo-style Atlas index bootstrap. If the server never opened a pool against this database, tables are missing.

**Fix**: Hit any storage endpoint (or submit a sweep) after setting `POSTGRES_CLOUD_URL` / `POSTGRES_LOCAL_URL`. Or run the live integration tests: `RAG_REQUIRE_POSTGRES=1 pytest tests/server/db/test_postgres_store_integration.py -q`.

---

## Elasticsearch

Full steps: [elasticsearch-setup.md](elasticsearch-setup.md).

| Symptom | Fix |
|---|---|
| Container stays unhealthy | Set `vm.max_map_count` to at least 262144 on Linux, then `./start-services.sh elasticsearch reset` |
| 401 | Set `ELASTICSEARCH_API_KEY` for a secured cluster. Local Docker leaves security off |
| TLS error | Use `https://` for cloud and `http://127.0.0.1:9200` for the local node |
| 403 licence non-compliant | Keep `xpack.license.self_generated.type=basic` |
| Zero hits just after insert | The adapter refreshes before search; a custom index that disables refresh will look empty until refresh |
| Quantized preflight | Recreate `rpf-chunks` with unquantized `hnsw` from `index_mapping.json` |
| Dimension mismatch | Only 384 and 1024 dimensions are accepted |
| HTTP 422 | `database_provider` must match `VECTOR_STORE_BACKEND` (`configs/elasticsearch/example-local.yaml`) |

## Redis

Full steps: [redis-setup.md](redis-setup.md).

| Symptom | Fix |
|---|---|
| `FT._LIST` unknown command | Redis is running without the Query Engine. Use Redis 8+ or Valkey with valkey-search |
| HTTP 422 — allkeys-lru policy | Change `maxmemory-policy` to `volatile-lru` (or `noeviction`) and restart Redis |
| HTTP 422 — insufficient memory | Increase `--maxmemory`, reduce sweep size, or delete old experiments |
| Dimension mismatch | Only 384-dim and 1024-dim are accepted (SPLADE 30522-dim is not supported) |
| HTTP 422 on submit | `database_provider` must be `redis` while `VECTOR_STORE_BACKEND=redis` |
| Vectors lost after restart | Enable AOF (`--appendonly yes`) before starting the sweep |
| TLS errors | Use `rediss://` for managed endpoints and `redis://` for local |
| `STORAGE_BACKEND=redis` rejected | Redis is vector-only; use `mongodb`, `postgres`, or `sqlite` for run state |

## 👉 See Also

- [SIE Provider Setup](sie-setup.md) — remote gateway (preferred) or optional self-hosted Docker
- [MongoDB Setup](mongodb-setup.md) — Atlas account, Voyage billing, search indexes
- [Postgres Setup](postgres-setup.md) — local pgvector and hosted Supabase
- [Redis Setup](redis-setup.md) — Redis 8 local or managed cloud
- [Getting Started](getting-started.md) — install, configure, first run
- [Configuration Reference](configuration.md) — fix provider/model mismatch errors
- [Dashboard Guide](dashboard-guide.md) — understand what the UI is showing
- [Local Environment](../contributor-guide/local-environment.md) — deeper debugging and MongoDB shell patterns
