# SLICE-69 — TuringDB + Modal feasibility and data-pipeline spike

**Theme**: 05-storage | **Priority**: Must (discovery gate) | **Estimate**: To size after data and access review
**Depends on**: Existing storage and retrieval architecture; supplied TuringDB research and datasets
**Status**: 🔨 PARTIAL — discovery findings recorded; use the existing approved `input_data/` corpus and `configs/questions.example.json` for the feasibility run. No new zip, golden set, or quality thresholds are required for this slice. TuringDB/Modal trial evidence remains pending. Findings: [`SLICE-69-FEASIBILITY-OUTCOME.md`](SLICE-69-FEASIBILITY-OUTCOME.md). No production implementation approval.

## Goal

Determine whether TuringDB and Modal can run a small experiment with the current
`rag-params-finder` architecture and owner-approved inputs. Produce bounded operational
evidence and implementation-ready follow-up slices only after feasibility is demonstrated.

## Context and known inputs

- `rag-params-finder` currently evaluates retrieval configurations across vector stores and
  records experiment/run state separately from vector data.
- The existing Federal Loan corpus is under `input_data/` and its query bank is
  `configs/questions.example.json`. The owner approved these as the initial feasibility
  inputs; an additional zip is optional. The query bank supports running experiments but
  its `focus` labels are not expected answers or judged relevance labels.
- TuringDB has a small GraphRAG example for learning the principles and a larger AskAlan
  biomedical application as a production reference. These are reference implementations,
  not evidence that the same architecture or scale applies here.
- Modal is under consideration as a compute/deployment option. This slice must verify the
  actual workload, data handling, operational needs, and cost assumptions before choosing it.
- Retrieval metrics are planned separately in Slice 60. This spike should define the
  boundary and data contract, not silently expand Slice 60.

## Entry gate and missing-input outcome

Use the owner-approved corpus already in `input_data/` and the existing query bank in
`configs/questions.example.json` for this feasibility run. A new zip and a new gold set are
not entry requirements. Record the corpus file list, source/provenance, license where
available, and input hashes in the run manifest. Treat the existing query bank as query
inputs only; do not infer answer correctness from its `focus` labels. RAGAS generation,
manual adjudication, quality thresholds, and judged retrieval comparisons belong to the
comparison/metrics slice (Slice 60), not this feasibility gate. The owner reports that a
TuringDB study guide and RAGAS workflow exist; they are not required to start this
operational trial and must not be represented as inspected unless their artifacts are
available to the executor.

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
2. Can the existing Federal Loan corpus and query bank run through a representative
   experiment, and what source, license, provenance, and format details can be recorded?
3. Can the same corpus and query bank be used to run both the current vector experiment
   and the TuringDB principle test? Quality adjudication is outside this slice.
4. Which run outputs and provenance must be retained so the comparison/metrics slice can
   evaluate retrieval quality later?
5. Where should Modal run preprocessing/evaluation, and how are artifacts, credentials,
   retries, logs, costs, and reproducibility handled? Distinguish offline data preparation
   and evaluation from production query-time retrieval. Verify network access between Modal
   and the proposed TuringDB deployment, artifact persistence, processing region, retention
   and deletion behavior, and recovery from retries and partial failures.
6. How would TuringDB coexist with the current vector-store adapters and run-state store?
   Is it an optional graph retriever, a graph index sidecar, or a separate experiment target?
7. What metrics are needed for graph and vector retrieval, and how can heatmaps show hit
   locations without implying relevance that has not been judged?

## Run input and reproducibility contract

The feasibility trial must retain a manifest with source-file hashes, available license and
provenance, parser/normalizer versions, stable document and query IDs, graph/index
configuration, and run outputs. Record model/provider and prompt configuration if the run
uses a model. Keep credentials outside the manifest and artifacts. The comparison/metrics
slice owns held-out evaluation design, judged labels, quality metrics, and any thresholds;
Slice 69 makes no quality claim from the query bank or similarity scores.

## Deliverables

1. A current-system architecture view and proposed integration boundary, with data/control
   flows and rejected alternatives. Update `docs/contributor-guide/architecture.md` with
   current C4 context and container views plus a proposed TuringDB/Modal data-and-control
   flow. State whether graph retrieval would be a separate experiment target, a retrieval
   adapter, or a sidecar, and map that choice to the current `VectorStore` and retriever
   contracts.
2. A data inventory and reproducible experiment-input manifest for the existing corpus and
   query bank, including provenance and validation.
3. A small, reproducible TuringDB GraphRAG principle test against the existing sample and
   query bank, plus evidence that the current vector path can run on the same inputs.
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
- [ ] The existing `input_data/` corpus and `configs/questions.example.json` run through the
      current vector path and the TuringDB principle test with recorded input hashes,
      configuration, and outputs. No golden set is generated or claimed by this slice.
- [ ] The comparison/metrics slice owns held-out design, judged quality criteria, and
      thresholds; Slice 69 records the runnable-input contract without setting those gates.
- [ ] The Modal investigation distinguishes offline from production use and records
      connectivity, artifact persistence, processing region, retention/deletion, retries,
      and recovery evidence.
- [ ] Modal has a documented deployment/data boundary and a small trial or a specific
      blocking reason; no credentials or restricted data are placed in source control.
- [ ] Metrics, heatmap semantics, and required instrumentation are written as follow-up
      scope, with Slice 60 dependencies explicit.
- [ ] Human owner accepts the GO / NO-GO / NEEDS-INPUT decision before implementation slices
      are treated as ready.

### Closing Gates

- [ ] `nw-solution-architect-reviewer` — integration boundary and contract fit.
- [ ] `nw-documentarist-reviewer` — evidence labels, scope, and documentation consistency.
- [ ] `nw-software-crafter-reviewer` — only if the feasibility trial adds code to the repo.
- [ ] `nw-gate-evidence-validator` — gate evidence matches [`GATE_CONTRACT.md`](../../GATE_CONTRACT.md).
- [ ] `/verify-slice` — COMPLETE before any transition to PASSED.

## Initial evidence and dependencies

| Source | Initial classification | What it can support | Limits / follow-up |
|--------|------------------------|---------------------|--------------------|
| TuringDB study guide (owner reports supplied) | Owner-reported research input | Intended concepts and constraints | Not located in this checkout or current chat attachments; use current [TuringDB docs](https://docs.turingdb.ai/) for verifiable API/setup claims |
| [Use-case walkthrough](https://studio.youtube.com/video/9F8gl67DDGM/edit) and [supporting material](https://drive.google.com/file/d/1indo9Emnht_5kgB6ghgrNGa2KIxq29rv/view?usp=sharing) | User-provided evidence | Use cases and pain points | Extract and map claims to observed workflows |
| [TuringDB GraphRAG example](https://github.com/turing-db/turingdb-graphrag) | Example | Small graph retrieval principles | Not evidence of scale or fit for this system |
| [AskAlan](https://github.com/turing-db/askalan) | Example | Production-oriented biomedical GraphRAG patterns | Not a drop-in design or proof of our workload fit |
| [AIE7 heatmap example](https://github.com/neomatrix369/aie7-cert-challenge) | Example | Vector-hit heatmap presentation cues | Define hit/relevance semantics and validate them |
| Existing Federal Loan files in `input_data/` and `configs/questions.example.json` | Repository evidence; owner approved for this feasibility run | Same-input operational experiments | Query focus labels are not relevance judgments; record provenance and hashes |
| RAGAS workflow and TuringDB study guide | Owner reports supplied/available | Optional background for later data-quality work | Not located in this worktree or current chat attachments; not an entry gate for the operational trial |

Use only the owner-approved existing corpus for this trial. Record source/provenance details
where available. The later comparison must document its query sample, metric definitions,
latency/resource method, and limits; do not generalize from this small principle test.

## Abstraction views

**L1 — Context**: Evaluator → existing corpus and query bank → current vector experiment
and candidate graph experiment → run artifacts; quality comparison remains with Slice 60.

**L2 — Process**: existing files and query bank → vector experiment + TuringDB principle
test → preserve run manifests and outputs → hand off judged quality comparison to Slice 60.

**Delta**: This slice produces a feasibility decision and data contract; it does not add a
production backend or change existing experiment behavior.
