# SLICE-72 — Graph experiment target and lifecycle

**Theme**: 05-storage | **Priority**: Should after Slice 71 | **Status**: 📋 PLANNED, gated | **Depends on**: Slice 71 prototype and owner decision

## Context

Integrate the accepted graph prototype as an explicit experiment target, including configuration, run identity, artifacts, and lifecycle behavior. Preserve existing vector runs and storage choices.

## Non-goals

- Production deployment, implicit graph/vector mixing, or replacing `database_provider` / `VectorStore` semantics without an accepted architecture decision.
- Quality thresholds; Slice 60 owns judged comparisons.

## Output contract

An opt-in graph experiment path using shared run orchestration primitives where valid, with a documented configuration and artifact contract.

## Acceptance criteria

- [ ] Experiment target is explicit and validated before execution.
- [ ] Graph and vector artifacts retain source, configuration, and run provenance.
- [ ] Pause/failure/retry semantics are defined and do not corrupt existing run-state behavior.
- [ ] Existing vector experiment workflows remain compatible.
- [ ] Slice 60 has the instrumentation needed for its judged comparison.

## Before / After checks

- Before: Slice 71 prototype is accepted; lifecycle and identity decisions are documented.
- After: a graph experiment can be submitted, inspected, and safely terminated/retried through the supported path.

## Closing gates

- [ ] `/verify-slice` evidence and reviewer approval recorded before PASSED.
