# SLICE-69A — TuringDB operational proof

**Theme**: 05-storage | **Priority**: Must | **Status**: 📋 PLANNED, conditional on Slice 69 scope | **Depends on**: Slice 69 owner-approved inputs

## Context

Run the smallest reproducible TuringDB proof using the existing `input_data/` corpus and `configs/questions.example.json`. Establish that ingestion and graph retrieval execute and produce inspectable artifacts; this is feasibility evidence, not a quality comparison.

## Non-goals

- Modal hosting, production integration, judged relevance, quality thresholds, or RAGAS implementation.
- Changing the current vector-store default or run-state contract.

## Output contract

- Reproducible setup/run instructions and a manifest with input hashes, available provenance/license, versions/configuration, and artifact locations.
- Evidence that the existing vector path runs against the same inputs, or a specific blocker.
- TuringDB GO / NO-GO / NEEDS-INPUT recommendation and smallest justified next slice.

## Acceptance criteria

- [ ] Existing input corpus and query set are used; no new golden labels are inferred.
- [ ] Graph ingestion and retrieval complete on a small bounded run, with sanitized logs and reproducible artifacts.
- [ ] Current vector run is comparable at the operational level on the same inputs; no quality claim is made.
- [ ] Limitations, failures, resource use, and integration boundary are recorded.
- [ ] Owner accepts the feasibility outcome before dependent implementation slices start.

## Before / After checks

- Before: Slice 69 inputs and TuringDB setup/prerequisites are available; credentials stay outside tracked artifacts.
- After: replay instructions and artifact manifest reproduce the proof, or document the exact blocking reason.

## Dependencies

Slice 69B is conditional on this proof showing a Modal-hosted workload is needed. Slice 71 is conditional on owner GO.

## Closing gates

- [ ] `/verify-slice` evidence and owner decision recorded before PASSED.
