# Slice 69 — Feasibility findings (2026-12-12)

## Decision

**NEEDS-INPUT.** No graph or Modal implementation slice is ready. The repository has no supplied TuringDB study guide, representative raw dataset, or record of the prior manual RAGAS adjudication workflow. Slice 56 independently records that RAGAS code was not supplied and its golden-master work was blocked. No owner-approved quality thresholds are present. These omissions prevent a representative end-to-end dataset trial and a fair graph/vector comparison.

| Required input | Evidence checked | Owner | Next action |
|---|---|---|---|
| Raw representative public/de-identified dataset, license, provenance and schema | No local TuringDB/raw dataset artifacts found; Slice 69 names it as pending input | Product/data owner | Supply a small approved sample and license/provenance details |
| Previous RAGAS candidate generation and manual review procedure/artifacts | Slice 56 says no RAGAS code/dependency is in repo and `<RAGAS_CODE_PATH>` is required | Product/data owner | Supply workflow/code plus exact adjudication steps and existing candidate/accepted examples |
| TuringDB study guide and walkthrough claims | Not present locally; references are listed in the slice spec | Product/research owner | Provide study guide and extract claims/use cases from linked walkthrough/material |
| Pre-trial acceptance thresholds | No owner-approved thresholds recorded in spec or project decisions | Human owner | Set dataset-quality and retrieval-comparison thresholds before candidate generation |
| Modal deployment/data constraints | No deployment trial or account-specific evidence in repo | Platform/data owner | Approve public/de-identified trial and verify connectivity, region, retention, artifact persistence, costs and recovery |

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

## Data workflow and golden record contract

Once inputs arrive: inventory and license check → deterministic parse/normalize → stable document IDs and corpus hash → define held-out split → generate RAGAS candidates on development data only → freeze candidate artifact and manifest → human review with versioned rubric → publish accepted/rejected/unresolved records and final hash → compare vector and graph using the identical held-out corpus and queries.

The manifest should capture source and output hashes, licenses, parser/normalizer/RAGAS versions, model/provider, prompts, config/seeds where supported, stable IDs, and candidate artifact hash. Do not store credentials. A golden record should retain source/document ID, query, expected answer, evidence spans, expected entities/relations where applicable, labels, reviewer and timestamp, rubric version, decision, reason, edits, and disagreement/resolution status. Generated judgments remain candidates until adjudicated.

Held-out queries, answers, labels and source annotations must not enter either index or candidate-generation examples. The owner must set acceptance thresholds before generation; none are inferred here.

## Modal boundary

Modal is only a candidate for offline preparation/evaluation in this discovery. A trial must use approved public/de-identified data, least-privilege credentials outside artifacts, explicit input/output hashes, durable artifact location, region and retention/deletion policy, retry/idempotency behavior, partial-failure recovery, logs without secrets/PII, and measured runtime/resource cost. Test network reachability to the proposed TuringDB deployment and artifact recovery. No Modal deployment or connectivity claim is verified by this repo inspection. Production query-time retrieval is explicitly out of scope until a separate latency, availability, data-boundary and operational review.

## Comparison and metrics

The trial must record dataset/corpus hash, held-out query IDs, identical index corpus, graph construction configuration, top-k, warm/cold latency method, resource use, and manual relevance adjudication. Compare judged precision/recall or nDCG only after owner-approved labels/thresholds exist; record graph traversal coverage and operational effort separately. Similarity scores and retrieved locations are not relevance judgments. Heatmaps may show rank/score or chunk location, clearly labeled as retrieval signals; they must not say “correct” or “hit” absent judged ground truth.

Slice 60 owns implementing retrieval-quality metrics. Slice 69 should hand it metric definitions, sample/label contract and instrumentation requirements only; it must not add metrics or dashboard heatmaps.

## Evidence classification

| Source | Classification | Supports | Limitation |
|---|---|---|---|
| Live `server/db/ports/vector_store.py`, `retriever_backend.py`, `store_factory.py` | Repository evidence | Existing adapter/retriever/run-state boundaries | Does not prove TuringDB compatibility |
| `SLICE-56-MEETUP-DEMO-KIT.md` | Repository evidence | RAGAS code absent; golden master deferred pending supplied code path | Does not supply the missing workflow |
| TuringDB GraphRAG repository and AskAlan, named in Slice 69 | Example | Candidate principles/patterns to inspect | Not benchmark or fit evidence for this app |
| TuringDB study guide, named in Slice 69 | Required research input | Intended concepts and constraints | Attachment not present in worktree; unverified |
| [Use-case walkthrough](https://studio.youtube.com/video/9F8gl67DDGM/edit) | User-provided evidence | Intended pain points/workflows | Not inspected in this worktree; claims unverified |
| [Supporting material](https://drive.google.com/file/d/1indo9Emnht_5kgB6ghgrNGa2KIxq29rv/view?usp=sharing) | User-provided evidence | Intended use cases/context | Not inspected in this worktree; claims unverified |
| AIE7 heatmap example, named in Slice 69 | Example | Visualization inspiration | No evidence for relevance semantics here |

## Follow-up sequencing if inputs and thresholds support GO

1. Data preparation and adjudication pipeline with frozen, versioned golden set.
2. Reproducible small graph principle benchmark against existing vector retrieval.
3. Modal offline job trial only if measured local/hosted compute needs justify it.
4. Separate decision on graph experiment target/adapter and operational deployment.
5. Slice 60 follow-up for accepted metric instrumentation and visualization, with its own scope and gates.

These are proposed sequencing steps, not approved implementation work. Human owner acceptance of the evidence and GO decision remains required.
