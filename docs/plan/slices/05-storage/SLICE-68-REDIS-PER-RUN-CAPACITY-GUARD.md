# SLICE-68 — Redis per-run capacity guard

**Theme**: 05-storage | **Priority**: Must (correctness and data-integrity risk) | **Estimate**: ~4–6 h, to validate
**Depends on**: Slice 53 (Redis adapter); soft: Slice 55 (SQLite run-state)
**Soft dependency for**: Redis sweeps in 57A–57E
**Status**: ✅ PASSED — verified on `codex/slice-68-closeout-pr`; PR #290 is open and mergeable. Full gates and focused capacity scenarios pass; temporary SCA exception is recorded in DECISIONS #321. | **Decision**: DECISIONS #293, #317, #321

## Context

During Slice 56 Step 0, a 120-run Redis sweep on the Pell Grant PDF completed 98 runs and
failed 22 after Redis reached its 256 MB `maxmemory` limit. The existing submit-time
preflight accepted the sweep. DECISIONS #293 records the observed key count, memory use,
and the limits of the available measurement.

The earlier Slice 66 planning artifact estimated about 2.1 KB per chunk while the observed
run reached about 6.1 KB per stored key. That measurement is a calibration point, not yet a
general capacity guarantee: validate whether retrievers duplicate chunks, what headroom is
available, and how Redis index/allocator overhead varies before choosing a durable estimate.

## Non-goals

- Do not change Redis `maxmemory` or `maxmemory-policy` defaults.
- Do not retry or resume failed runs.
- Do not implement chunk sharing across retrievers.
- Do not claim an exact memory estimate if the measured inputs cannot support one.

## Output contract

1. Submit-time capacity checking rejects a sweep before work begins when its conservative
   estimate exceeds available Redis memory.
2. A second check uses the actual chunk count after chunking and before storage. An
   over-capacity run fails with a clear message; the sweep follows its existing `on_error`
   behavior for subsequent runs.
3. Unlimited Redis memory (`maxmemory == 0`) retains current behavior.
4. Redis sizing documentation and ADR-007 describe the evidence and assumptions behind
   the estimate, including its limits.

## GWT outline

- **Given** a submit-time estimate larger than available headroom, **when** the sweep is
  submitted, **then** it is rejected before any run starts.
- **Given** actual chunks that fit remaining headroom, **when** the run reaches storage,
  **then** storage proceeds.
- **Given** actual chunks that exceed remaining headroom, **when** the run reaches storage,
  **then** the run fails with its chunk count and available headroom, and the configured
  error policy is followed.
- **Given** `maxmemory == 0`, **when** either check runs, **then** capacity checking is
  skipped as it is today.

## Implementation sketch

1. Re-measure memory use from representative Redis runs and derive a conservative
   per-chunk estimate with documented safety margin.
2. Correct the existing submit-time estimate using that evidence.
3. Add a small per-run capacity check that accepts actual chunk count and dimensions.
4. Compose it into the existing pipeline after CHUNKING and before STORING, respecting the
   existing run failure policy.
5. Update Redis setup sizing guidance and ADR-007 with measured values and caveats.

## Closing gates

- [x] Unit coverage for under-cap, over-cap, unlimited memory, and diagnostic details.
- [x] Pipeline scenario proves an oversized run fails before storage and later runs follow
      the configured error policy.
- [x] `./scripts/ci/quality-gates.sh` passes.
- [x] Sizing docs and ADR-007 match the evidence gathered in this slice.
- [x] Gate evidence is recorded in [`slice-68.json`](../../gate-evidence/slice-68.json).

## Abstraction views

**L1 — Context**: Sweep API → pipeline → Redis vector store; capacity guard protects the
Redis storage boundary.

**L2 — Process**: submit estimate → load/chunk run → check actual capacity → store chunks.

**Delta**: Existing one-time estimate becomes a conservative submit check plus an actual
per-run check before storage. Data flow is unchanged.
