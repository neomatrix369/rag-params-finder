#!/bin/bash
# Resolve rag-params-finder stack mode: engine × location → storage_mode compound.
# Source from project root: source ./scripts/lib/storage_mode.sh
#
# Canonical modes: mongodb-local | mongodb-cloud | postgres-local | postgres-cloud
# Input alias: --supabase-local → postgres-local (not a separate runtime mode).
#                  elasticsearch-local | elasticsearch-cloud
# elasticsearch is vector-only: it exports VECTOR_STORE_BACKEND and pairs a
# run-state store (default mongodb-local, overridable by STORAGE_BACKEND).
# Exports (when resolve_stack_mode succeeds):
#   STACK_DB_TYPE, STACK_LOCATION, STACK_STORAGE_MODE
#   LOCAL_ATLAS, LOCAL_POSTGRES, LOCAL_ELASTICSEARCH

# shellcheck disable=SC2034

_stack_mode_error() {
  echo "$*" >&2
}

_stack_mode_conflict() {
  local left="$1"
  local right="$2"
  _stack_mode_error "ERROR: conflicting mode selectors: ${left} and ${right}"
  _stack_mode_error "Pick one of: --mongodb-local | --mongodb-cloud | --postgres-local | --postgres-cloud | --elasticsearch-local | --elasticsearch-cloud | --redis-local | --redis-cloud"
  return 1
}

# Map a single selector token to STACK_DB_TYPE + STACK_LOCATION.
# Tokens: mongodb-local|mongodb-cloud|postgres-local|postgres-cloud|elasticsearch-local|elasticsearch-cloud
_stack_mode_apply_token() {
  local token="$1"
  case "$token" in
    mongodb-local)
      STACK_DB_TYPE=mongodb
      STACK_LOCATION=local
      ;;
    mongodb-cloud)
      STACK_DB_TYPE=mongodb
      STACK_LOCATION=cloud
      ;;
    postgres-local)
      STACK_DB_TYPE=postgres
      STACK_LOCATION=local
      ;;
    postgres-cloud)
      STACK_DB_TYPE=postgres
      STACK_LOCATION=cloud
      ;;
    elasticsearch-local)
      STACK_DB_TYPE=elasticsearch
      STACK_LOCATION=local
      ;;
    elasticsearch-cloud)
      STACK_DB_TYPE=elasticsearch
      STACK_LOCATION=cloud
      ;;
    redis-local)
      STACK_DB_TYPE=redis
      STACK_LOCATION=local
      ;;
    redis-cloud)
      STACK_DB_TYPE=redis
      STACK_LOCATION=cloud
      ;;
    *)
      _stack_mode_error "ERROR: unknown mode token: ${token}"
      return 1
      ;;
  esac
  STACK_STORAGE_MODE="${STACK_DB_TYPE}-${STACK_LOCATION}"
}

# resolve_stack_mode [--flags...]
# Map POSTGRES_LOCAL_URL → POSTGRES_CLOUD_URL precedence note: cloud wins when both set.
# Also accepts legacy DATABASE_URL / SUPABASE_URI for backward compat during transition.
apply_postgres_uri_aliases() {
  # Legacy: promote SUPABASE_URI → POSTGRES_CLOUD_URL when canonical cloud var is unset.
  if [[ -z "${POSTGRES_CLOUD_URL:-}" && -n "${SUPABASE_URI:-}" ]]; then
    export POSTGRES_CLOUD_URL="${SUPABASE_URI}"
  fi
  # Legacy: promote DATABASE_URL → POSTGRES_CLOUD_URL or POSTGRES_LOCAL_URL as applicable.
  if [[ -n "${DATABASE_URL:-}" ]]; then
    if [[ -z "${POSTGRES_CLOUD_URL:-}" && -z "${POSTGRES_LOCAL_URL:-}" ]]; then
      if [[ "${DATABASE_URL}" == *"localhost"* || "${DATABASE_URL}" == *"127.0.0.1"* ]]; then
        export POSTGRES_LOCAL_URL="${DATABASE_URL}"
      else
        export POSTGRES_CLOUD_URL="${DATABASE_URL}"
      fi
    fi
  fi
}

# Also reads RAG_MONGODB_LOCAL / RAG_MONGODB_CLOUD / RAG_POSTGRES_LOCAL / RAG_POSTGRES_CLOUD
# and legacy RAG_LOCAL_ATLAS / RAG_LOCAL_POSTGRES.
# Prints nothing on success; sets STACK_* and LOCAL_* globals.
resolve_stack_mode() {
  apply_postgres_uri_aliases

  STACK_DB_TYPE=""
  STACK_LOCATION=""
  STACK_STORAGE_MODE=""
  STACK_MODE_FROM_CLI=0
  LOCAL_ATLAS=0
  LOCAL_POSTGRES=0
  LOCAL_ELASTICSEARCH=0
  LOCAL_REDIS=0

  local selected=()
  local deprecations=()
  local force_build=0

  while [[ $# -gt 0 ]]; do
    # A local/cloud selector is CLI-owned. The allowlist below rejects unknown tokens.
    case "$1" in
      --*-local | --*-cloud) STACK_MODE_FROM_CLI=1 ;;
    esac
    case "$1" in
      --mongodb-local)
        selected+=("mongodb-local")
        shift
        ;;
      --mongodb-cloud)
        selected+=("mongodb-cloud")
        shift
        ;;
      --postgres-local)
        selected+=("postgres-local")
        shift
        ;;
      --supabase-local)
        selected+=("postgres-local")
        shift
        ;;
      --postgres-cloud)
        selected+=("postgres-cloud")
        shift
        ;;
      --elasticsearch-local)
        selected+=("elasticsearch-local")
        shift
        ;;
      --elasticsearch-cloud)
        selected+=("elasticsearch-cloud")
        shift
        ;;
      --redis-local)
        selected+=("redis-local")
        shift
        ;;
      --redis-cloud)
        selected+=("redis-cloud")
        shift
        ;;
      --force-build | --build | -b)
        force_build=1
        shift
        ;;
      -h | --help)
        # Caller handles help; ignore here
        shift
        ;;
      *)
        _stack_mode_error "Unknown option: $1 (try --help)"
        return 2
        ;;
    esac
  done

  # Env selectors (canonical first, then legacy)
  if [[ "${RAG_MONGODB_LOCAL:-}" == "1" ]]; then
    selected+=("mongodb-local")
  fi
  if [[ "${RAG_MONGODB_CLOUD:-}" == "1" ]]; then
    selected+=("mongodb-cloud")
  fi
  if [[ "${RAG_POSTGRES_LOCAL:-}" == "1" ]]; then
    selected+=("postgres-local")
  fi
  if [[ "${RAG_POSTGRES_CLOUD:-}" == "1" ]]; then
    selected+=("postgres-cloud")
  fi
  if [[ "${RAG_ELASTICSEARCH_LOCAL:-}" == "1" ]]; then
    selected+=("elasticsearch-local")
  fi
  if [[ "${RAG_ELASTICSEARCH_CLOUD:-}" == "1" ]]; then
    selected+=("elasticsearch-cloud")
  fi
  if [[ "${RAG_REDIS_LOCAL:-}" == "1" ]]; then
    selected+=("redis-local")
  fi
  if [[ "${RAG_REDIS_CLOUD:-}" == "1" ]]; then
    selected+=("redis-cloud")
  fi
  if [[ "${RAG_LOCAL_ATLAS:-}" == "1" ]]; then
    selected+=("mongodb-local")
    deprecations+=("RAG_LOCAL_ATLAS=1 → RAG_MONGODB_LOCAL=1 / --mongodb-local")
  fi
  if [[ "${RAG_LOCAL_POSTGRES:-}" == "1" ]]; then
    selected+=("postgres-local")
    deprecations+=("RAG_LOCAL_POSTGRES=1 → RAG_POSTGRES_LOCAL=1 / --postgres-local")
  fi

  # Deduplicate while preserving order
  local unique=()
  local token
  for token in "${selected[@]+"${selected[@]}"}"; do
    local seen=0
    local u
    for u in "${unique[@]+"${unique[@]}"}"; do
      if [[ "$u" == "$token" ]]; then
        seen=1
        break
      fi
    done
    if [[ "$seen" == "0" ]]; then
      unique+=("$token")
    fi
  done

  if [[ ${#unique[@]} -gt 1 ]]; then
    _stack_mode_conflict "${unique[0]}" "${unique[1]}"
    return 1
  fi

  if [[ ${#unique[@]} -eq 1 ]]; then
    _stack_mode_apply_token "${unique[0]}" || return 1
  else
    # Bare start: resolve from STORAGE_BACKEND in the environment (caller sources .env first
    # only when needed — here we read already-exported vars).
    local backend
    backend="$(printf '%s' "${STORAGE_BACKEND:-mongodb}" | tr '[:upper:]' '[:lower:]')"
    if [[ "$backend" == "mongo" ]]; then
      backend=mongodb
    fi
    case "$backend" in
      postgres)
        # Host decides location; prefer local when POSTGRES_LOCAL_URL is set, else cloud.
        # Without any URI, default cloud so ensure_env demands POSTGRES_CLOUD_URL.
        STACK_DB_TYPE=postgres
        if [[ -n "${POSTGRES_LOCAL_URL:-}" ]]; then
          STACK_LOCATION=local
        else
          STACK_LOCATION=cloud
        fi
        ;;
      mongodb)
        STACK_DB_TYPE=mongodb
        STACK_LOCATION=cloud
        ;;
      *)
        _stack_mode_error "ERROR: unknown STORAGE_BACKEND=${STORAGE_BACKEND:-}"
        _stack_mode_error "Set STORAGE_BACKEND to mongodb or postgres (legacy alias: mongo)."
        return 1
        ;;
    esac
    STACK_STORAGE_MODE="${STACK_DB_TYPE}-${STACK_LOCATION}"
  fi

  if [[ "$STACK_DB_TYPE" == "mongodb" && "$STACK_LOCATION" == "local" ]]; then
    LOCAL_ATLAS=1
  fi
  if [[ "$STACK_DB_TYPE" == "postgres" && "$STACK_LOCATION" == "local" ]]; then
    LOCAL_POSTGRES=1
  fi
  if [[ "$STACK_DB_TYPE" == "elasticsearch" && "$STACK_LOCATION" == "local" ]]; then
    LOCAL_ELASTICSEARCH=1
  fi
  if [[ "$STACK_DB_TYPE" == "redis" && "$STACK_LOCATION" == "local" ]]; then
    LOCAL_REDIS=1
  fi

  FORCE_BUILD="${FORCE_BUILD:-0}"
  if [[ "$force_build" == "1" || "${RAG_FORCE_BUILD:-}" == "1" ]]; then
    FORCE_BUILD=1
  fi

  local dep
  for dep in "${deprecations[@]+"${deprecations[@]}"}"; do
    echo "Deprecated: ${dep}" >&2
  done

  export STACK_DB_TYPE STACK_LOCATION STACK_STORAGE_MODE STACK_MODE_FROM_CLI LOCAL_ATLAS LOCAL_POSTGRES LOCAL_ELASTICSEARCH LOCAL_REDIS FORCE_BUILD
  return 0
}

# Mode-aware env requirements. Caller must have sourced .env when present.
# Returns 0 when required URIs are present; 1 with remediation otherwise.
ensure_stack_mode_env() {
  apply_postgres_uri_aliases
  case "${STACK_STORAGE_MODE:-}" in
    mongodb-local)
      return 0
      ;;
    mongodb-cloud)
      _mongo_uri="${MONGODB_ATLAS_CLOUD_URI:-}"
      if [[ -z "$_mongo_uri" ]] || [[ "$_mongo_uri" == *"your_mongodb_atlas_uri_here"* ]]; then
        _stack_mode_error "Set MONGODB_ATLAS_CLOUD_URI in .env (Atlas connection string), or use --mongodb-local."
        return 1
      fi
      return 0
      ;;
    postgres-local | postgres-cloud)
      _pg_url="${POSTGRES_CLOUD_URL:-${POSTGRES_LOCAL_URL:-}}"
      if _is_postgres_uri_placeholder "${_pg_url}"; then
        _stack_mode_error "Replace the placeholder POSTGRES_CLOUD_URL / POSTGRES_LOCAL_URL in .env with a real Postgres URI,"
        _stack_mode_error "or use --postgres-local (no cloud URI required)."
        return 1
      fi
      if [[ -z "${POSTGRES_CLOUD_URL:-}" ]] && [[ "${STACK_LOCATION}" == "cloud" ]]; then
        _stack_mode_error "Set POSTGRES_CLOUD_URL in .env for --postgres-cloud (Supabase Session mode URI)."
        return 1
      fi
      # Local compose exports DATABASE_URL for the server; host CLI still prints hints.
      # Never require MONGODB_URI for postgres modes.
      return 0
      ;;
    elasticsearch-local)
      return 0
      ;;
    elasticsearch-cloud)
      if [[ -z "${ELASTICSEARCH_CLOUD_URL:-}" ]]; then
        _stack_mode_error "Set ELASTICSEARCH_CLOUD_URL in .env for --elasticsearch-cloud."
        return 1
      fi
      return 0
      ;;
    redis-local)
      return 0
      ;;
    redis-cloud)
      if [[ -z "${REDIS_URL:-}" ]]; then
        _stack_mode_error "Set REDIS_URL in .env for --redis-cloud (e.g. rediss://user:pass@host:6380)."
        return 1
      fi
      return 0
      ;;
    *)
      _stack_mode_error "ERROR: STACK_STORAGE_MODE unset — call resolve_stack_mode first"
      return 1
      ;;
  esac
}

# True when URI still holds .env.example angle-bracket placeholders.
_is_postgres_uri_placeholder() {
  local uri="${1:-}"
  [[ -z "$uri" ]] && return 1
  [[ "$uri" == *"<project-ref>"* || "$uri" == *"<password>"* || "$uri" == *"<region>"* ]]
}

# Export STORAGE_BACKEND to match STACK_DB_TYPE (symmetric Mongo ↔ Postgres).
# Call after resolve_stack_mode so --mongodb-* overrides a leftover postgres env.
export_storage_backend_for_stack() {
  case "${STACK_DB_TYPE:-}" in
    mongodb)
      export STORAGE_BACKEND=mongodb
      export VECTOR_STORE_BACKEND=mongodb
      ;;
    postgres)
      export STORAGE_BACKEND=postgres
      export VECTOR_STORE_BACKEND=postgres
      ;;
    elasticsearch)
      export VECTOR_STORE_BACKEND=elasticsearch
      _pair_elasticsearch_run_state || return 1
      ;;
    redis)
      export VECTOR_STORE_BACKEND=redis
      _pair_redis_run_state || return 1
      ;;
    *)
      _stack_mode_error "ERROR: STACK_DB_TYPE unset — call resolve_stack_mode first"
      return 1
      ;;
  esac
  return 0
}

# Vector-only Elasticsearch pairs with a run-state store. The default is
# sqlite (ADR-008) so the ES path needs no extra service. STORAGE_BACKEND=postgres
# or mongodb also work. STORAGE_BACKEND=elasticsearch is rejected.
_pair_elasticsearch_run_state() {
  local run_state
  run_state="$(printf '%s' "${STORAGE_BACKEND:-sqlite}" | tr '[:upper:]' '[:lower:]')"
  if [[ "$run_state" == "mongo" ]]; then
    run_state=mongodb
  fi
  if [[ "$run_state" == "elasticsearch" ]]; then
    _stack_mode_error "STORAGE_BACKEND=elasticsearch is not supported: elasticsearch is vector-store-only and cannot host run state. Set STORAGE_BACKEND to 'sqlite', 'mongodb', or 'postgres'."
    return 1
  fi
  if [[ "$run_state" != "sqlite" && "$run_state" != "mongodb" && "$run_state" != "postgres" ]]; then
    _stack_mode_error "ERROR: unknown STORAGE_BACKEND=${STORAGE_BACKEND:-} for an Elasticsearch vector store."
    return 1
  fi
  export STORAGE_BACKEND="$run_state"
  if [[ "${STACK_LOCATION:-}" == "local" && "$run_state" == "postgres" ]]; then
    LOCAL_POSTGRES=1
    export LOCAL_POSTGRES
  fi
  if [[ "${STACK_LOCATION:-}" == "local" && "$run_state" == "mongodb" ]]; then
    LOCAL_ATLAS=1
    export LOCAL_ATLAS
  fi
  return 0
}

_pair_redis_run_state() {
  local run_state
  run_state="$(printf '%s' "${STORAGE_BACKEND:-sqlite}" | tr '[:upper:]' '[:lower:]')"
  if [[ "$run_state" == "mongo" ]]; then
    run_state=mongodb
  fi
  if [[ "$run_state" == "redis" ]]; then
    _stack_mode_error "STORAGE_BACKEND=redis is not supported: redis is vector-store-only and cannot host run state. Set STORAGE_BACKEND to 'sqlite', 'mongodb', or 'postgres'."
    return 1
  fi
  if [[ "$run_state" != "sqlite" && "$run_state" != "mongodb" && "$run_state" != "postgres" ]]; then
    _stack_mode_error "ERROR: unknown STORAGE_BACKEND=${STORAGE_BACKEND:-} for a Redis vector store."
    return 1
  fi
  export STORAGE_BACKEND="$run_state"
  if [[ "${STACK_LOCATION:-}" == "local" && "$run_state" == "postgres" ]]; then
    LOCAL_POSTGRES=1
    export LOCAL_POSTGRES
  fi
  if [[ "${STACK_LOCATION:-}" == "local" && "$run_state" == "mongodb" ]]; then
    LOCAL_ATLAS=1
    export LOCAL_ATLAS
  fi
  return 0
}

example_config_for_stack_mode() {
  case "${STACK_STORAGE_MODE:-}" in
    mongodb-local | mongodb-cloud)
      echo "configs/mongodb/example-local.yaml"
      ;;
    postgres-local | postgres-cloud)
      echo "configs/supabase/example-local.yaml"
      ;;
    elasticsearch-local | elasticsearch-cloud)
      echo "configs/elasticsearch/example-local.yaml"
      ;;
    redis-local | redis-cloud)
      echo "configs/redis/example-local.yaml"
      ;;
    *)
      echo "configs/mongodb/example-local.yaml"
      ;;
  esac
}
