# SLICE-71 — Graph retrieval prototype

**Theme**: 05-storage | **Priority**: Must after feasibility GO | **Status**: 📋 PLANNED, gated | **Depends on**: Slice 69A GO and owner acceptance

## Context

Build a bounded, opt-in graph indexing and retrieval prototype to test graph-specific queries using the integration boundary selected by Slice 69. Keep graph semantics isolated from vector-store contracts.

## Non-goals

- Production readiness, default-backend changes, Modal dependency, or sweep/run lifecycle integration.
- Claiming quality gains without Slice 60 judged evaluation.

## Output contract

A runnable prototype behind an explicit graph-retrieval seam, with configuration, provenance, and operational limitations documented.

## Acceptance criteria

- [ ] Graph-specific retrieval needs and supported query shape are explicit.
- [ ] Prototype composes without changing `VectorStore` or run-state contracts for graph semantics.
- [ ] Error, empty-result, and unavailable-backend behavior are bounded and observable.
- [ ] Slice 60 can evaluate outputs without treating similarity as relevance.

## Before / After checks

- Before: Slice 69A outcome is GO and boundary decision is recorded.
- After: graph retrieval can be run independently and its output provenance is preserved.

## Closing gates

- [ ] `/verify-slice` evidence and reviewer approval recorded before PASSED.
