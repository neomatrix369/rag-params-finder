# SLICE-70 — `--supabase-local` launcher alias

**Theme**: 05-storage | **Priority**: Should (operator experience and backend isolation) | **Estimate**: ~2–3 h
**Depends on**: Slice 37 stack-mode resolver; Slice 33 local pgvector service
**Status**: 🔀 ON BRANCH — implementation is on `main`; closeout evidence is `PENDING_VERIFICATION` because dependency and security audits still report unresolved findings. See [`slice-70.json`](../../gate-evidence/slice-70.json).

## Goal

Let operators use `./start-services.sh --supabase-local` as a product-friendly alias for
`./start-services.sh --postgres-local`. The alias must run the same local pgvector/Postgres
stack and keep runtime identity as `postgres-local`; it must not imply that local Supabase
software is being launched. A non-MongoDB vector-store path must also start when the
MongoDB-only `MONGODB_STORAGE_LIMIT_MB` setting is absent, blank, or otherwise irrelevant
to that backend.

## Context

`start-services.sh` currently recognizes `--postgres-local`. The shared resolver in
`scripts/lib/storage_mode.sh` maps that token to `STACK_DB_TYPE=postgres`,
`STACK_LOCATION=local`, and `STACK_STORAGE_MODE=postgres-local`. There is no
`--supabase-local` selector mapping, and the launcher’s explicit-mode detection also scans
for Postgres flags. An alias must be normalized before mode resolution so configuration
and environment precedence remain identical to the canonical flag.

The server currently receives `MONGODB_STORAGE_LIMIT_MB` as an empty environment value
when it is unset in `.env`, because Compose declares the variable unconditionally. Pydantic
validates it as a number during settings construction, so the server exits before starting
Postgres. This MongoDB-specific setting must not participate in validation or startup when
the active vector store is not MongoDB. MongoDB vector-store mode retains the setting's
existing numeric validation and storage-limit behavior, including split-store configurations
where run state uses a different backend.

## Non-goals

- Do not add or launch the Supabase CLI/local Supabase stack.
- Do not change `STORAGE_BACKEND`, Compose profiles, service names, URIs, or storage-mode
  labels.
- Do not change MongoDB storage-limit semantics when MongoDB is the active vector store.
- Do not suppress unrelated invalid configuration or relax validation for settings used by
  the active backend.
- Do not add a cloud `--supabase` alias; hosted Supabase remains `--postgres-cloud`.

## Acceptance criteria

- [x] `--supabase-local` resolves to the same mode tuple and Compose service/profile as
      `--postgres-local`.
- [x] It exports the same server and CLI configuration as `--postgres-local`.
- [x] It is treated as an explicit stack selector, so `.env` cannot override it.
- [x] Combining it with a conflicting mode selector fails with the existing conflict error.
- [x] `--help` and operator docs explain that it is an alias for local pgvector/Postgres,
      not a local Supabase stack.
- [x] When `VECTOR_STORE_BACKEND` resolves to a non-MongoDB backend, an unset or blank
      `MONGODB_STORAGE_LIMIT_MB`
      does not make settings validation or server startup fail.
- [x] When `VECTOR_STORE_BACKEND` resolves to a non-MongoDB backend, an irrelevant malformed
      MongoDB limit does not block startup; active-backend configuration is still validated
      normally.
- [x] When MongoDB is the vector store, valid `MONGODB_STORAGE_LIMIT_MB` retains its current
      behavior and malformed numeric values still produce a clear validation error, including
      when run state uses another backend.
- [x] Regression coverage proves parity with `--postgres-local` and conflict behavior.
- [x] Regression coverage proves backend-specific validation behavior, including Postgres
      settings construction without a MongoDB limit and MongoDB vector-store behavior with
      either MongoDB or split-store run state.
- [ ] Shell lint and the repository's prescribed quality gates pass.

### Closing Gates

- Focused Slice 70 tests and the full backend/frontend test suites pass; see
  [`slice-70.json`](../../gate-evidence/slice-70.json) for exact counts and coverage.
- The repo-wide quality and security commands remain blocking until the recorded
  Python dependency findings and HIGH/CRITICAL Trivy findings are resolved or handled
  through the project's human-owned security decision process.
- Keep the slice at `PENDING_VERIFICATION`; do not mark it `PASSED` while those
  findings remain open.

## Likely owners to extend

- `scripts/lib/storage_mode.sh` — normalize alias to canonical mode token.
- `start-services.sh` — recognize the alias as an explicit selector and show it in help.
- `docker-compose.yml` and/or `server/settings.py` — prevent a MongoDB-only environment
  variable from blocking non-MongoDB startup while retaining validation for MongoDB mode.
- Existing storage-mode/start-services tests and relevant setup documentation.

## Implementation steps

1. Keep alias normalization at the launcher boundary and preserve the canonical
   `postgres-local` identity.
2. Scope `MONGODB_STORAGE_LIMIT_MB` validation/use to the MongoDB vector-store path. Ensure
   the Compose-provided empty value is treated as absent when the vector store is another
   backend; preserve validation when MongoDB is the vector store, including split-store
   configurations. Do not add a MongoDB-specific default to Postgres setup.
3. Add focused regression coverage for blank/unset and malformed values on non-MongoDB
   backends, plus existing MongoDB validation and alias parity.
4. Update Postgres setup/troubleshooting guidance only if the existing workaround is
   documented; remove any instruction that tells operators to set a MongoDB variable to
   use Postgres.

## Abstraction views

**L1 — Context**: CLI flag → shared stack-mode resolver → existing Postgres local Compose
profile.

**L2 — Process**: `--supabase-local` → normalize to `postgres-local` → settings are
validated for the selected backend → existing setup, health check, and ready hints.

**Delta**: Adds one alias at the input boundary and prevents a MongoDB-only setting from
affecting non-MongoDB startup; downstream mode identity stays canonical as `postgres-local`.
