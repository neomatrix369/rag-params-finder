# SLICE-69 — TuringDB + Modal feasibility and data-pipeline spike

**Theme**: 05-storage | **Priority**: Must (discovery gate) | **Estimate**: To size after data and access review
**Depends on**: Existing storage and retrieval architecture; supplied TuringDB research and datasets
**Status**: 📋 PLANNED — discovery spec, not implementation approval

## Goal

Determine whether TuringDB and Modal fit the current `rag-params-finder` architecture and
whether the supplied raw data can be transformed into a trustworthy golden dataset using
the existing RAGAS work plus the previously manual review steps. Produce evidence and
implementation-ready follow-up slices only after feasibility is demonstrated.

## Context and known inputs

- `rag-params-finder` currently evaluates retrieval configurations across vector stores and
  records experiment/run state separately from vector data.
- Existing evaluation examples use Federal Loan raw data plus a RAGAS-generated golden
  dataset. New public or de-identified raw data now needs a repeatable preparation path.
- TuringDB has a small GraphRAG example for learning the principles and a larger AskAlan
  biomedical application as a production reference. These are reference implementations,
  not evidence that the same architecture or scale applies here.
- Modal is under consideration as a compute/deployment option. This slice must verify the
  actual workload, data handling, operational needs, and cost assumptions before choosing it.
- Retrieval metrics are planned separately in Slice 60. This spike should define the
  boundary and data contract, not silently expand Slice 60.

## Non-goals

- Do not replace the current vector-store architecture or make TuringDB the default.
- Do not deploy production services or process a large corpus before a small representative
  end-to-end trial succeeds.
- Do not treat generated RAGAS judgments as ground truth without manual review and provenance.
- Do not add metrics or dashboard heatmaps in this feasibility slice; capture requirements
  and identify follow-up slices.

## Questions this slice must answer

1. Which current user workflow benefits from graph retrieval, and what query types require
   graph relationships that vector retrieval does not provide?
2. What is the smallest representative raw-data sample, and what are its schema, licensing,
   provenance, and quality constraints?
3. What exact manual steps previously turned RAGAS output into the accepted golden set?
   Which steps can be scripted, and which require an explicit reviewer decision?
4. What should a golden record contain: source/document identifiers, evidence spans,
   expected entities/relations, expected answer, labels, reviewer state, and provenance?
5. Where should Modal run preprocessing/evaluation, and how are artifacts, credentials,
   retries, logs, costs, and reproducibility handled?
6. How would TuringDB coexist with the current vector-store adapters and run-state store?
   Is it an optional graph retriever, a graph index sidecar, or a separate experiment target?
7. What metrics are needed for graph and vector retrieval, and how can heatmaps show hit
   locations without implying relevance that has not been judged?

## Deliverables

1. A current-system architecture view and proposed integration boundary, with data/control
   flows and rejected alternatives.
2. A data inventory and repeatable raw-data → normalized corpus → RAGAS candidates → manual
   adjudication → versioned golden dataset workflow, including provenance and validation.
3. A small, reproducible TuringDB GraphRAG principle test against a representative sample;
   compare it with the current vector path for quality, latency, and operational effort.
4. A Modal feasibility note covering runtime, inputs/outputs, secrets, artifact persistence,
   reproducibility, cost measurement, and failure recovery.
5. A metric and visualization requirements note covering existing metrics, Slice 60,
   candidate graph-aware measures, and vector hit heatmaps.
6. A decision record with evidence-based GO / NO-GO / NEEDS-INPUT outcome, followed by
   sequenced implementation slices if GO.

## Acceptance criteria

- [ ] Current architecture is verified from live code paths and documented with at least
      context, container/component, and data-flow views.
- [ ] All reference repos and supplied research are labeled as evidence, hypothesis, or
      example; no reference feature is assumed to exist in this project.
- [ ] A sample dataset can be processed end to end with recorded versions, provenance,
      deterministic output, schema validation, and a manual-review checkpoint.
- [ ] The resulting golden set has a documented schema and reviewer status; rejected or
      ambiguous judgments remain traceable.
- [ ] TuringDB and current vector retrieval are compared on the same queries and corpus,
      with limitations and resource use recorded.
- [ ] Modal has a documented deployment/data boundary and a small trial or a specific
      blocking reason; no credentials or restricted data are placed in source control.
- [ ] Metrics, heatmap semantics, and required instrumentation are written as follow-up
      scope, with Slice 60 dependencies explicit.
- [ ] Human owner accepts the GO / NO-GO / NEEDS-INPUT decision before implementation slices
      are treated as ready.

## Initial evidence and dependencies

- TuringDB study guide: local attachment supplied by the owner.
- Use-case and pain-point walkthrough: <https://studio.youtube.com/video/9F8gl67DDGM/edit>
- Supporting use-case material: <https://drive.google.com/file/d/1indo9Emnht_5kgB6ghgrNGa2KIxq29rv/view?usp=sharing>
- GraphRAG principle example: <https://github.com/turing-db/turingdb-graphrag>
- AskAlan production reference: <https://github.com/turing-db/askalan>
- Heatmap example: <https://github.com/neomatrix369/aie7-cert-challenge>
- RAGAS and raw-data workflow: owner to provide raw dataset and prior manual-step notes.
- Use only public or de-identified data, as confirmed by the owner.

## Abstraction views

**L1 — Context**: Evaluator → corpus/golden-set preparation → vector and candidate graph
retrieval backends → metrics and visual analysis.

**L2 — Process**: raw files → inspect/normalize → generate candidate questions/labels with
RAGAS → manual adjudication → versioned golden set → retrieval comparison → metric/heatmap
evidence.

**Delta**: This slice produces a feasibility decision and data contract; it does not add a
production backend or change existing experiment behavior.
