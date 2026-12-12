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

## Entry gate and missing-input outcome

The representative raw dataset and the notes or artifacts that describe the previous
manual RAGAS-to-golden-set steps are required inputs for the end-to-end trial. Inventory
them before implementation work begins, including source, license, format, size, and
provenance. If either input is unavailable, complete the architecture and tool feasibility
investigation that does not depend on it, then record **NEEDS-INPUT** with the exact missing
artifact, owner, and next action. Do not claim the end-to-end data acceptance criterion is
met and do not promote an implementation slice to ready.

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
   retries, logs, costs, and reproducibility handled? Distinguish offline data preparation
   and evaluation from production query-time retrieval. Verify network access between Modal
   and the proposed TuringDB deployment, artifact persistence, processing region, retention
   and deletion behavior, and recovery from retries and partial failures.
6. How would TuringDB coexist with the current vector-store adapters and run-state store?
   Is it an optional graph retriever, a graph index sidecar, or a separate experiment target?
7. What metrics are needed for graph and vector retrieval, and how can heatmaps show hit
   locations without implying relevance that has not been judged?

## Reproducibility and adjudication contract

The feasibility trial must produce a manifest alongside every candidate and accepted
dataset. Record source-file hashes and licenses; parser, normalizer, and RAGAS versions;
model/provider identifiers; generation and evaluation prompts; configuration and random
seeds where supported; and stable document, query, candidate, and golden-record IDs. Hash
the normalized corpus, generated candidate artifacts, and final dataset so a rerun can
identify whether inputs or outputs changed. Freeze the exact candidate artifact used for
manual adjudication. Require deterministic normalized transforms and stable IDs. Do not
assume model generation is bit-for-bit repeatable: preserve its output and record the
provider, model, prompt, and configuration used to create it. Store secrets outside the
manifest and artifacts.

Before generating candidates, define a held-out evaluation split. Do not use its queries,
expected answers, evidence labels, or source annotations to build the graph/vector indexes,
select prompts, or create examples for generation. Use the same held-out queries and corpus
for the graph and vector comparison.

Manual adjudication must record the reviewer, timestamp, rubric version, decision
(accept/reject/needs-review), reason, evidence span, and any edit from candidate to accepted
record. Ambiguous cases and reviewer disagreements remain traceable; resolve disagreements
through a documented second review or mark the record unresolved. Before the trial, the
owner records the acceptance thresholds for dataset quality and retrieval comparison; this
slice defines no numeric quality target on the owner's behalf.

## Deliverables

1. A current-system architecture view and proposed integration boundary, with data/control
   flows and rejected alternatives. Update `docs/contributor-guide/architecture.md` with
   current C4 context and container views plus a proposed TuringDB/Modal data-and-control
   flow. State whether graph retrieval would be a separate experiment target, a retrieval
   adapter, or a sidecar, and map that choice to the current `VectorStore` and retriever
   contracts.
2. A data inventory and repeatable raw-data → normalized corpus → RAGAS candidates → manual
   adjudication → versioned golden dataset workflow, including provenance and validation.
3. A small, reproducible TuringDB GraphRAG principle test against a representative sample;
   compare it with the current vector path for quality, latency, and operational effort.
4. A Modal feasibility note separating offline preparation/evaluation from production
   retrieval and covering runtime, inputs/outputs, network access to TuringDB, secrets,
   artifact persistence, region and retention, reproducibility, cost measurement, retries,
   and failure recovery.
5. A metric and visualization requirements note covering existing metrics, Slice 60,
   candidate graph-aware measures, and vector hit heatmaps.
6. A decision record with evidence-based GO / NO-GO / NEEDS-INPUT outcome, followed by
   sequenced implementation slices if GO.

## Acceptance criteria

- [ ] Current architecture is verified from live code paths and documented with C4 context,
      container, and data/control-flow views in `docs/contributor-guide/architecture.md`.
- [ ] The proposed integration boundary maps to the current `VectorStore` and retriever
      contracts and compares the separate-target, adapter, and sidecar options.
- [ ] All reference repos and supplied research appear in an evidence table labeled as
      evidence, hypothesis, or example; no reference feature is assumed to exist here.
- [ ] A sample dataset can be processed end to end with recorded versions, provenance,
      source and output hashes, deterministic normalization and stable IDs, preserved
      generation artifacts, schema validation, and a manual-review checkpoint with a
      versioned rubric and disagreement path. If required inputs are
      unavailable, record NEEDS-INPUT with the missing artifacts, owners, and next actions;
      do not mark this end-to-end criterion as passed.
- [ ] The resulting golden set has a documented schema and reviewer status; rejected or
      ambiguous judgments remain traceable.
- [ ] The evaluation split is held out from index construction and candidate generation;
      owner-approved quality thresholds are recorded before the trial.
- [ ] The Modal investigation distinguishes offline from production use and records
      connectivity, artifact persistence, processing region, retention/deletion, retries,
      and recovery evidence.
- [ ] The comparison records its corpus and held-out query sample, quality measures,
      latency, resource use, and limits so the evidence is reproducible and bounded.
- [ ] TuringDB and current vector retrieval are compared on the same queries and corpus,
      with limitations and resource use recorded.
- [ ] Modal has a documented deployment/data boundary and a small trial or a specific
      blocking reason; no credentials or restricted data are placed in source control.
- [ ] Metrics, heatmap semantics, and required instrumentation are written as follow-up
      scope, with Slice 60 dependencies explicit.
- [ ] Human owner accepts the GO / NO-GO / NEEDS-INPUT decision before implementation slices
      are treated as ready.

## Initial evidence and dependencies

| Source | Initial classification | What it can support | Limits / follow-up |
|--------|------------------------|---------------------|--------------------|
| TuringDB study guide (local owner attachment) | Research evidence | Concepts and constraints in the supplied research | Verify claims against current docs and a representative trial |
| [Use-case walkthrough](https://studio.youtube.com/video/9F8gl67DDGM/edit) and [supporting material](https://drive.google.com/file/d/1indo9Emnht_5kgB6ghgrNGa2KIxq29rv/view?usp=sharing) | User-provided evidence | Use cases and pain points | Extract and map claims to observed workflows |
| [TuringDB GraphRAG example](https://github.com/turing-db/turingdb-graphrag) | Example | Small graph retrieval principles | Not evidence of scale or fit for this system |
| [AskAlan](https://github.com/turing-db/askalan) | Example | Production-oriented biomedical GraphRAG patterns | Not a drop-in design or proof of our workload fit |
| [AIE7 heatmap example](https://github.com/neomatrix369/aie7-cert-challenge) | Example | Vector-hit heatmap presentation cues | Define hit/relevance semantics and validate them |
| New raw dataset and previous manual RAGAS workflow | Required owner input; pending | Representative preparation and golden-set trial | Record exact artifacts and provenance at entry gate |

Use only public or de-identified data, as confirmed by the owner. For the comparison,
record the corpus and held-out query sample, metric definitions, latency and resource
measurement method, and sample limitations; do not generalize from a small principle test.

## Abstraction views

**L1 — Context**: Evaluator → corpus/golden-set preparation → vector and candidate graph
retrieval backends → metrics and visual analysis.

**L2 — Process**: raw files → inspect/normalize → generate candidate questions/labels with
RAGAS → manual adjudication → versioned golden set → retrieval comparison → metric/heatmap
evidence.

**Delta**: This slice produces a feasibility decision and data contract; it does not add a
production backend or change existing experiment behavior.
