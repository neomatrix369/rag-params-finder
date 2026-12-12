# Quickstart

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB_Atlas-47A248?logo=mongodb&logoColor=white)
![Postgres](https://img.shields.io/badge/Postgres_pgvector-4169E1?logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![SIE](https://img.shields.io/badge/SIE-Superlinked_Inference_Engine-blue)

> Once setup is done, head to the [README](README.md) for features, documentation paths, and contributing.

---

## Contents

- [Choose your path](#choose-your-path)
  - [Visitor / judge](#visitor--judge)
  - [User running experiments](#user-running-experiments)
  - [Researcher comparing configurations](#researcher-comparing-configurations)
  - [Developer extending or debugging the project](#developer-extending-or-debugging-the-project)
  - [Operator or troubleshooter](#operator-or-troubleshooter)
- [Install](#install)
- [Local stack at a glance](#local-stack-at-a-glance)
- [Choose how to start](#choose-how-to-start)
  - [Path A — Docker + zero cloud](#path-a--docker--zero-cloud-recommended-offline)
  - [Path B — Docker + Atlas cloud](#path-b--docker--atlas-cloud-one-command)
  - [Path C — Manual](#path-c--manual-two-terminals-any-mongodb-backend)
  - [Path D — Docker + Postgres/pgvector](#path-d--docker--postgrespgvector-dense-retrieval)
  - [Path E — Docker + Elasticsearch](#path-e--docker--elasticsearch-vector-only)
  - [Path F — Docker + Redis](#path-f--docker--redis-vector-only)
- [Verify the stack](#verify-the-stack)
- [Run a sweep](#run-a-sweep)
- [Next steps](#next-steps)

## Choose your path

### Visitor / judge

Use this path to see the project working with the least setup.

**Prerequisites:**

- Git
- Docker Desktop installed and running

No Atlas account, Voyage AI key, Node.js installation, or local MongoDB
installation is required for this path.

```bash
git clone https://github.com/neomatrix369/rag-params-finder.git
cd rag-params-finder
cp .env.example .env
./start-services.sh --mongodb-local
```

**Windows + Docker Desktop:** If Docker reports a mount or shared-folder
permission error, allow Docker Desktop to access the project folder. Depending
on your Docker Desktop backend and version, find this under **Settings →
Resources → File sharing** or **Settings → Shared Folders**. Add the folder
containing this repository (and any host folders named in volume mounts), then
apply the change and retry. With WSL 2, keep the repository in the WSL Linux
filesystem and enable Docker Desktop integration for that WSL distribution.
See [Docker's Windows mount troubleshooting](https://docs.docker.com/desktop/troubleshoot-and-support/troubleshoot/topics/#using-mounted-volumes-and-getting-runtime-errors-indicating-an-application-file-is-not-found-access-to-a-volume-mount-is-denied-or-a-service-cannot-start).

For this path, `.env` only needs to exist; no values need to be edited. Then open `http://localhost:5374`. The Docker stack starts MongoDB Atlas Local, the API server, and the dashboard.

<details>
<summary>User running experiments</summary>

**Prerequisites:**

- Git
- Python 3.12+
- `uv`
- MongoDB Atlas Cloud or MongoDB Atlas Local through Docker
- `MONGODB_URI` when using the host CLI
- Voyage AI credentials only for Voyage configurations
- Node.js 22+ and npm only when running the dashboard on the host

See [Getting Started](docs/user-guide/getting-started.md) for the detailed experiment setup and [MongoDB Setup](docs/user-guide/mongodb-setup.md) for the selected database path.

</details>

<details>
<summary>Researcher comparing configurations</summary>

**Prerequisites:**

- Everything required to run experiments
- Example data and question files
- The dashboard is recommended for comparing results
- A local or hosted embedding provider, depending on the experiment

See the [Configuration Reference](docs/user-guide/configuration.md) for sweep dimensions, parallelism, and Bayesian search.

</details>

<details>
<summary>Developer extending or debugging the project</summary>

**Prerequisites:**

- Git
- Python 3.12+
- `uv`
- Node.js 22+ and npm
- Docker Desktop

Install development dependencies with:

```bash
uv pip install -e ".[dev]"
cd frontend && npm install
```

See the [Development Guide](docs/contributor-guide/development.md) for quality gates, Docker workflows, and the development loop.

</details>

<details>
<summary>Operator or troubleshooter</summary>

Requirements depend on the deployed setup:

- Docker for Docker-managed services
- Atlas credentials and `MONGODB_URI` for MongoDB Atlas Cloud
- Development dependencies are not required unless changing code

See the [Troubleshooting Guide](docs/user-guide/troubleshooting.md) for health checks, logs, indexes, storage, and recovery procedures.

</details>

---

<details>
<summary>Install</summary>

```bash
git clone https://github.com/neomatrix369/rag-params-finder.git
cd rag-params-finder
uv venv && source .venv/bin/activate
uv pip install -e .
cd frontend && npm install && cd ..

cp .env.example .env
```

In **Windows PowerShell**, use these Python environment commands instead of
the Bash activation line above:

```powershell
uv venv
.venv\Scripts\Activate.ps1
uv pip install -e .
```

The Docker startup scripts are Bash scripts. On Windows, run them from WSL 2
with Docker Desktop WSL integration enabled, or from a Bash environment that
can use Docker Desktop.

The `.env.example` file contains the available settings and safe placeholders. The `.env` file is the local, uncommitted configuration read by the server and startup scripts. Edit only the values required by the path you selected:

- Atlas Cloud: set `MONGODB_URI` to the Atlas connection string.
- Atlas Local: leave the placeholders unchanged; `--mongodb-local` supplies the
  container connection internally.
- Voyage: add `VOYAGE_API_KEY` when using a Voyage configuration.
- SIE: enable it and set `SIE_ENDPOINT` when using an SIE configuration.

Keep credentials in `.env`; never put them in committed YAML configs.

To install the `rag-params-finder` command, run this from the project root
before starting the services:

```bash
uv pip install -e .
```

The editable install registers the `rag-params-finder` command in the active
Python environment. Check it with `rag-params-finder version` while the
environment is active. If your shell says the command is not found, activate
the environment again (`source .venv/bin/activate`; PowerShell:
`.venv\Scripts\Activate.ps1`) and retry, or run it directly as
`.venv/bin/rag-params-finder version` (PowerShell:
`.venv\Scripts\rag-params-finder.exe version`).

During installation, `uv` may warn that hardlinks are unavailable and it is
copying files instead. This is a performance warning, not an install failure;
wait for the command to finish and check its exit status. To suppress it, set
`UV_LINK_MODE=copy` before installing (PowerShell:
`$env:UV_LINK_MODE = "copy"`). If installation exits with an error, use the
last lines of its output to diagnose the failure.

After the server is running, submit a sweep with:

```bash
rag-params-finder run --config configs/mongodb/example-local.yaml
```

For the complete YAML and environment variable reference, see [Configuration Reference](docs/user-guide/configuration.md).

> **Naming note:** `configs/mongodb/example-local.yaml` uses **local embedding models** (sentence-transformers), not local MongoDB. Any MongoDB example works with either Atlas backend — only `MONGODB_URI` (or `./start-services.sh --mongodb-local`) picks the database. Matching Supabase/pgvector examples live under `configs/supabase/`.

---
</details>

## Local stack at a glance

| Service | URL / port | Required? | Started by |
|---------|------------|-----------|------------|
| FastAPI server | `http://localhost:8001` | Yes | `./start-services.sh --mongodb-local` / `--postgres-local` / `--elasticsearch-local` / `--redis-local` / default / `uvicorn` |
| Dashboard | `http://localhost:5374` | Recommended | same as server row, or `npm run dev` |
| MongoDB | `localhost:27017` (local) or Atlas cloud | Mongo path | `./start-services.sh --mongodb-local`, `mongodb start`, or Atlas |
| Postgres/pgvector | `localhost:5433` | Postgres path | `./start-services.sh --postgres-local`, `postgres start`, or hosted URI |
| Elasticsearch | `localhost:9200` | ES path | `./start-services.sh --elasticsearch-local`, `elasticsearch start`, or hosted URL |
| Redis | `localhost:6379` | Redis path | `./start-services.sh --redis-local`, `redis start`, or hosted URL |
| SIE gateway | `http://localhost:8720` | SIE sweeps only | Manual — **not** in `start-services.sh`; see [sie-setup.md](docs/user-guide/sie-setup.md) |

CLI on the host always uses `SERVER_URL=http://localhost:8001` (default in `.env`).

---

## Choose how to start

Pick **one** path. MongoDB must be reachable before the server health check passes (Docker waits for the server; the dashboard waits on the server).

> **First Docker start:** Docker downloads the base images and builds the dependency layers. This can take several minutes, or longer on a slow connection. Allow at least **3 GB of free Docker disk space** for the images and build layers; more is useful if Docker already has other images or caches.

### Path A — Docker + zero cloud (recommended offline)

No Atlas account. MongoDB Atlas Local runs in Docker; indexes are auto-created on boot (~3 –60 s first time).

Before starting, make sure `.env` exists:

```bash
cp .env.example .env
```

No `.env` values need to be edited for this path.

Before starting the stack, create and activate a Python virtual environment, then install the CLI from the project root:

```bash
uv venv
source .venv/bin/activate
uv pip install -e .
```

Once the server is healthy, run your first sweep with:

```bash
rag-params-finder run --config configs/mongodb/example-local.yaml
```

```bash
./start-services.sh --mongodb-local      # MongoDB + server + dashboard
```

For host CLI sweeps after Path A, use the local URI (also printed by the script):

```bash
export MONGODB_URI="mongodb://localhost:27017/rag_params_finder?directConnection=true"
```

Do **not** run `./start-services.sh` (without `--mongodb-local`) while `.env` points a `localhost:27017` — the server container cannot reach the host’s `localhost`.

If MongoDB stays unhealthy (`keyfile` / `Unable to acquire security key`), reset stale volumes once after upgrading:

```bash
./start-services.sh mongodb reset && ./start-services.sh --mongodb-local
```

<details><summary>Other paths</summary>

### Path B — Docker + Atlas cloud (one command)

Copy `.env.example` to `.env`, then set a real `mongodb+srv://…` value for `MONGODB_URI` (not the placeholder).

```bash
./start-services.sh              # server :8001 + dashboard :5374
```

### Path C — Manual (two terminals, any MongoDB backend)

Copy `.env.example` to `.env` first, then set `MONGODB_URI` for the selected backend ([mongodb-setup.md](docs/user-guide/mongodb-setup.md)).

**Local MongoDB in Docker, server on host:**

```bash
./start-services.sh mongodb start   # blocks until MongoDB is healthy
# .env: MONGODB_URI=mongodb://localhost:27017/rag_params_finder?directConnection=true

uvicorn server.main:app --reload --port 8001   # Terminal 1
cd frontend && npm run dev                      # Terminal 2 (optional)
```

**Atlas cloud:** create search indexes in the Atlas UI first (M0), then start uvicorn + frontend as above with `mongodb+srv://…` in `.env`.

### Path D — Docker + Postgres/pgvector

No Atlas account. Local `pgvector` on host port **5433** (same Postgres backend as
Supabase-hosted; only the URI differs). Dense, sparse, and hybrid run end to end.
Prefer a short first prove (16 runs).

```bash
cp .env.example .env   # if needed — no cloud URI required for local pgvector
./start-services.sh --postgres-local
```

For host CLI after Path D:

```bash
export STORAGE_BACKEND=postgres
export DATABASE_URL=postgresql://rag:rag@localhost:5433/rag_params_finder
rag-params-finder run --config configs/supabase/example-unified-retrievers.yaml
```

Do **not** run `./start-services.sh` (without `--postgres-local`) while `.env` has
`STORAGE_BACKEND=postgres` and `DATABASE_URL=…@localhost:5433` — the server
container cannot reach the host’s `localhost` (use `--postgres-local`, or run the
server on the host).

If Postgres stays unhealthy or schema bootstrap fails after an image change:

```bash
./start-services.sh postgres reset && ./start-services.sh --postgres-local
```

**Postgres in Docker, server on host** (mirror of Path C):

```bash
./start-services.sh postgres start   # blocks until pgvector is healthy
# STORAGE_BACKEND=postgres
# DATABASE_URL=postgresql://rag:rag@localhost:5433/rag_params_finder
uvicorn server.main:app --reload --port 8001   # Terminal 1
cd frontend && npm run dev                      # Terminal 2 (optional)
```

**Hosted Supabase** (same backend, cloud URI): put Session-mode pooler URI in
`.env` as `DATABASE_URL` or optional `SUPABASE_URI`, then
`./start-services.sh --postgres-cloud`. URI comes from the project **Connect**
button (not Project Settings → Database). Details:
[postgres-setup.md → Path B](docs/user-guide/postgres-setup.md#path-b--hosted-supabase).

Full setup: [postgres-setup.md](docs/user-guide/postgres-setup.md).

### Path E — Docker + Elasticsearch (vector-only)

No Atlas account. Elasticsearch 9.5 runs in Docker; run state defaults to SQLite (ADR-008) — no extra run-state container needed.

**Prerequisites:** Docker running, `uv pip install -e ".[elasticsearch]"`. On Linux, set `vm.max_map_count ≥ 262144` first (see [elasticsearch-setup.md](docs/user-guide/elasticsearch-setup.md#prerequisites-linux-only)).

```bash
cp .env.example .env   # no values need editing for local ES
./start-services.sh --elasticsearch-local
```

Wait for Elasticsearch and the server to report healthy, then:

```bash
rag-params-finder run --config configs/elasticsearch/example-local.yaml
```

**If Elasticsearch stays unhealthy:** check `docker logs elasticsearch-local`. On Linux, ensure `vm.max_map_count ≥ 262144`. Reset: `./start-services.sh elasticsearch reset && ./start-services.sh --elasticsearch-local`.

Full setup: [elasticsearch-setup.md](docs/user-guide/elasticsearch-setup.md).

### Path F — Docker + Redis (vector-only)

No Atlas account. Redis 8 runs in Docker; run state defaults to SQLite (ADR-008).

**Prerequisites:** Docker running, `uv pip install -e ".[redis]"`.

```bash
cp .env.example .env   # no values need editing for local Redis
./start-services.sh --redis-local
rag-params-finder run --config configs/redis/example-local.yaml
```

Full setup: [redis-setup.md](docs/user-guide/redis-setup.md).

---
</details>

## Verify the stack

```bash
./scripts/docker/health-check.sh        # /healthz active backend + any local Mongo/Postgres containers + dashboard
curl -s http://localhost:8001/healthz | python3 -m json.tool
```

Expect `"ok": true` plus the active backend: `"mongodb": "ok"` (Mongo path),
`"storage_backend": "postgres"` / `"postgres": "ok"` (Postgres path),
`"storage_mode": "elasticsearch-local"` (ES path),
or `"vector_store_backend": "redis-local"` (Redis path).
When local containers are running, `health-check.sh` also reports each as healthy.
If the server is unhealthy, see [troubleshooting → Docker](docs/user-guide/troubleshooting.md#docker).

Dev hot reload (Docker): `docker compose -f docker-compose.yml -f docker-compose.dev.yml up --build` — details in [development.md → Docker Compose](docs/contributor-guide/development.md#docker-compose).

---

## Run a sweep

Complete the checklist for your config in [mongodb-setup → Before you run a sweep](docs/user-guide/mongodb-setup.md#before-you-run-a-sweep)
or [postgres-setup](docs/user-guide/postgres-setup.md) for Postgres/Supabase.

```bash
rag-params-finder run --config configs/mongodb/example-local-bayesian.yaml
# 100 runs using the Bayesian optimizer

rag-params-finder run --config configs/mongodb/example-sie-parallel.yaml
# 120 runs of configs/mongodb/example-local.yaml using the Grid Search run using parallelisation

rag-params-finder run --config configs/mongodb/example-local.yaml   # 120 runs, no API key


rag-params-finder run --config configs/mongodb/example-voyage.yaml  # 40 runs, Voyage + Tier 1
# rag-params-finder run --config configs/mongodb/example-sie.yaml   # SIE — see sie-setup.md

# Postgres/Supabase (Path D — see postgres-setup.md)
rag-params-finder run --config configs/supabase/example-unified-retrievers.yaml
rag-params-finder run --config configs/supabase/example-local.yaml

# Elasticsearch (Path E — start services first, then run)
rag-params-finder run --config configs/elasticsearch/example-local.yaml

# Redis (Path F — start services first, then run)
rag-params-finder run --config configs/redis/example-local.yaml
```

Open `http://localhost:5374` to watch progress and explore results. See [docs/images](https://github.com/neomatrix369/rag-params-finder#-screenshots).

---

## Teardown

Stop every local profile registered in `scripts/lib/stores.tsv` (MongoDB, Postgres, Elasticsearch, Redis). Volumes stay unless you choose the deep-cleanup option.

```bash
NONINTERACTIVE=1 ./stop-services.sh
./start-services.sh mongodb reset
./start-services.sh postgres reset
./start-services.sh elasticsearch reset
./start-services.sh redis reset
```

## Next steps

- **Step-by-step first experiment:** [Getting Started](docs/user-guide/getting-started.md)
- **MongoDB cloud vs local:** [mongodb-setup.md](docs/user-guide/mongodb-setup.md)
- **Postgres/pgvector:** [postgres-setup.md](docs/user-guide/postgres-setup.md)
- **Elasticsearch:** [elasticsearch-setup.md](docs/user-guide/elasticsearch-setup.md)
- **Redis:** [redis-setup.md](docs/user-guide/redis-setup.md)
- **Full documentation map:** [docs/README.md](docs/README.md)
- **Choose your path (lookup table):** [README → Choose Your Path](README.md#-choose-your-path)
