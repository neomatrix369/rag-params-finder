# Slice 69 — Feasibility findings (2026-12-12)

## Decision

**PARTIAL — operational trial pending.** The owner approved the existing Federal Loan corpus
under `input_data/` and identified `configs/questions.example.json` as the existing golden
query set for running experiments. A new zip and a new golden dataset are not required for
this slice. Its focus tags are not judged relevance labels, so Slice 69 makes no quality or
ranking claim. The comparison/metrics slice owns held-out evaluation and any thresholds.

The owner reports that the RAGAS workflow and TuringDB study guide were supplied/are in the
codebase. I could not locate executable RAGAS code or the study guide in this checkout,
workspace attachment list, or accessible Pages. Their implementation and source review are
deferred for a later owner discussion; neither blocks the operational experiment under the
updated scope. Use current official TuringDB documentation for API/setup claims and record the
owner-supplied materials as uninspected until their paths are available. No TuringDB or Modal
run has yet been verified, so no implementation slice is ready.

| Input or decision | Evidence checked | Status / next action |
|---|---|---|
| Representative corpus and query set | `input_data/` contains Federal Loan PDFs/Markdown; `configs/questions.example.json` is the existing query set; owner approved use in this feasibility run | Available. Record source/license details where available and input hashes in the run manifest |
| New zip / new golden dataset | Owner confirmed neither is needed; existing corpus and question set are sufficient to run experiments | Not a blocker |
| RAGAS workflow and TuringDB study guide | Owner reports both supplied/available; neither found in the current checkout, attachment list, or accessible Pages | Deferred for a later owner discussion; not an entry gate. Use official docs for verified TuringDB API/setup facts |
| Quality thresholds / judged comparison | Owner assigned comparison criteria to the comparison/metrics slice | Not a Slice 69 gate; no numeric thresholds are inferred |
| Modal account and deployment/data constraints | Modal CLI is installed; no live trial evidence collected yet | Trial must record connectivity, region, retention, artifact persistence, cost, retries, and recovery; report a specific blocker if the live environment is unavailable |

## Verified current architecture

- `get_vector_store()` resolves the configured vector adapter; `get_retriever_backend()` composes `get_vector_store().retriever()`.
- `VectorStore` owns chunk operations, index planning, health and the retriever factory. `RetrieverBackend.search()` is the backend-agnostic dense/sparse/hybrid search contract.
- `get_storage_backend()` independently resolves experiment/run-state storage. Current split-store rules prohibit treating vector data and run state as one interchangeable concern.
- Therefore, the lowest-risk future experiment is a **separate graph experiment target** behind an adapter implementing the retriever contract, with experiment identity/configuration kept explicit. An optional sidecar is a later alternative only if a demonstrated query needs combined vector + graph evidence. A graph-only experiment target should be compared before any adapter is added to the supported backend registry.
- Rejected for now: replacing vector stores, changing defaults, or embedding TuringDB in the run-state contract. There is no workload or benchmark evidence to justify those choices.

| Integration option | Contract fit | Assessment |
|---|---|---|
| Separate experiment target | Reuses `RetrieverBackend.search()` for retrieval while keeping graph configuration and run identity explicit; graph storage remains separately owned | Best first benchmark seam; does not require TuringDB to masquerade as a vector store |
| Graph retrieval adapter | Could implement `RetrieverBackend`, but that contract currently returns `SearchResult` and takes a query embedding plus dense/sparse/hybrid `RetrievalMethod`; graph traversal/query semantics and graph writes/index lifecycle are not represented | Potential adapter only after mapping graph operations and result semantics; contract fit is unproven |
| Graph sidecar | Keeps current vector store as primary and composes graph expansion/results alongside it | Consider only if a demonstrated workflow needs relationship expansion; requires fusion, provenance and evaluation contract not present today |

All options must keep `get_storage_backend()` responsible for experiment/run state. None authorizes adding a new supported backend or changing defaults in this discovery slice.

## Operational experiment input contract

Use the existing corpus and query set: inventory → record provenance/license where available and hashes → run the existing vector experiment and TuringDB principle test with the same inputs → preserve separate configurations and outputs for the later comparison slice. Do not generate a new golden set or treat `focus` labels as relevance judgments in Slice 69.

The run manifest should capture source and output hashes, available licenses/provenance, parser/normalizer versions, model/provider and prompt details if used, graph/index configuration, and stable document/query IDs. Do not store credentials. Golden-set generation, RAGAS adjudication, and record-level relevance labels are outside this slice.

Held-out split design and quality thresholds belong to the comparison/metrics slice. Slice 69 only establishes whether both experiment paths can run with the selected corpus and query set.

## Modal boundary

Modal is only a candidate for offline preparation/evaluation in this discovery. A trial must use approved public/de-identified data, least-privilege credentials outside artifacts, explicit input/output hashes, durable artifact location, region and retention/deletion policy, retry/idempotency behavior, partial-failure recovery, logs without secrets/PII, and measured runtime/resource cost. Test network reachability to the proposed TuringDB deployment and artifact recovery. No Modal deployment or connectivity claim is verified by this repo inspection. Production query-time retrieval is explicitly out of scope until a separate latency, availability, data-boundary and operational review.

## Comparison and metrics

The operational trial records corpus/query hashes, graph construction and vector configurations, top-k, warm/cold latency method, resource use, and any run failures. Quality comparison, held-out query selection, and relevance metrics are owned by the comparison/metrics slice. Similarity scores and retrieved locations are not relevance judgments.

Slice 60 owns implementing retrieval-quality metrics. Slice 69 should hand it metric definitions, sample/label contract and instrumentation requirements only; it must not add metrics or dashboard heatmaps.

## Evidence classification

| Source | Classification | Supports | Limitation |
|---|---|---|---|
| Live `server/db/ports/vector_store.py`, `retriever_backend.py`, `store_factory.py` | Repository evidence | Existing adapter/retriever/run-state boundaries | Does not prove TuringDB compatibility |
| `configs/questions.example.json` and `input_data/` | Repository evidence; corpus/query set owner approved | Existing experiment inputs | Query focus tags are not relevance judgments |
| `SLICE-56-MEETUP-DEMO-KIT.md` | Repository evidence | Prior note says no RAGAS code/dependency was supplied in that slice | Owner now reports RAGAS workflow exists; current checkout search did not locate executable code |
| TuringDB GraphRAG repository and AskAlan, named in Slice 69 | Example | Candidate principles/patterns to inspect | Not benchmark or fit evidence for this app |
| TuringDB study guide, owner-reported supplied | Owner-reported input | Intended concepts and constraints | Not found in current checkout or chat attachments; claims remain unverified |
| [Official TuringDB documentation](https://docs.turingdb.ai/) | Current public documentation | SDK/setup and query/API facts | Does not prove fit with this workload; verify in the trial |
| [Use-case walkthrough](https://studio.youtube.com/video/9F8gl67DDGM/edit) | User-provided evidence | Intended pain points/workflows | Not inspected in this worktree; claims unverified |
| [Supporting material](https://drive.google.com/file/d/1indo9Emnht_5kgB6ghgrNGa2KIxq29rv/view?usp=sharing) | User-provided evidence | Intended use cases/context | Not inspected in this worktree; claims unverified |
| AIE7 heatmap example, named in Slice 69 | Example | Visualization inspiration | No evidence for relevance semantics here |

## Follow-up sequencing after operational trial

1. Run the existing vector experiment and a small graph principle test with the approved corpus/query set.
2. Run a bounded Modal offline job if the account/runtime is available; otherwise record the exact blocker.
3. Hand corpus, query IDs, and run artifacts to the comparison/metrics slice for quality evaluation.
4. Discuss whether to locate or implement the RAGAS workflow and study guide in a later scoped effort.
5. Decide separately whether to create an implementation slice for a graph experiment target/adapter and operational deployment.

These are proposed sequencing steps, not approved implementation work. Human owner acceptance of the evidence and GO decision remains required.
