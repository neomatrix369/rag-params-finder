"""End-to-end sweep orchestration (grid + Bayesian).

Search + signature helpers live in sibling modules and are re-exported here.
Phase/status helpers stay in this module so ``patch(...get_storage_backend)``
on the orchestrator namespace continues to affect ``_update_phase``.
"""

from __future__ import annotations

import threading
import time
import uuid
from concurrent.futures import FIRST_COMPLETED, Future, ThreadPoolExecutor, wait
from datetime import UTC, datetime
from typing import Any, cast

from server.core.aim_logger import AimLogger
from server.core.chunkers import chunk_text
from server.core.data_loader import load_all_files
from server.core.embedding.embedder_factory import get_embedder
from server.core.model_registry import EMBEDDING_MODELS
from server.core.pipeline.experiment_control import (
    ExperimentCancelledError,
    ExperimentPausedError,
    check_control,
    register_sweep_control,
    unregister_sweep_control,
)
from server.core.pipeline.outcome import CompletionReason, RunTally, tally_runs
from server.core.pipeline.search import (
    _RERANKER_RETRIEVER_TYPES,
    _TRADITIONAL_RETRIEVER_TYPES,
    _primary_retriever,
    _search_reranker_retriever,
    _search_traditional_retriever,
)
from server.core.pipeline.signatures import (
    ParamSignature,
    _completed_param_signatures,
    _params_signature,
)
from server.core.pipeline.signatures import (
    _run_doc_signature as _run_doc_signature,
)
from server.core.pipeline.signatures import (
    _stored_enum_value as _stored_enum_value,
)
from server.core.query_loader import load_queries
from server.core.search_index_guard import validate_experiment_search_indexes
from server.core.search_index_plan import SearchIndexMismatchError
from server.core.sie_guard import SIEUnavailableError, validate_sie_readiness
from server.db.ports import store_factory
from server.db.ports.store_factory import get_storage_backend
from server.models.config import (
    ExperimentConfig,
    RunParams,
    expand_sweep,
    grid_equivalent_count,
    resolve_bayesian_n_trials,
)
from server.models.enums import ExperimentStatus, Phase, RetrieverType
from server.models.results import QueryResult
from server.models.status import RunStatus
from server.settings import settings
from server.utils.logger import get_logger

logger = get_logger(__name__)

# re-exported: tests/.../test_bayesian_finalise.py imports this name (Slice 67B moved the owner)
_resolve_bayesian_n_trials = resolve_bayesian_n_trials

_run_start_times: dict[str, float] = {}


def _make_trial_log_entry(params: RunParams, state: str, score: float | None) -> dict[str, object]:
    """Create a trial log entry from run params and outcome.

    Args:
        params: The RunParams for this trial.
        state: Trial state ("completed", "pruned", "failed", "interrupted").
        score: Trial score, or None if not applicable.

    Returns:
        A dict with chunk_size, overlap, state, and score keys.
    """
    return {
        "chunk_size": params.chunk_size,
        "overlap": params.overlap,
        "state": state,
        "score": score,
    }


def _experiment_cancelled_in_db(experiment_id: str) -> bool:
    return get_storage_backend().is_experiment_cancelled(experiment_id)


def _store_chunks(chunk_docs: list[dict], *, run_id: str, dims: int) -> None:
    """Write chunk documents through the vector-store port (DECISIONS #240).

    Module-qualified access (``store_factory.get_vector_store()``, not a
    directly-imported name) so ``patch("...store_factory.get_vector_store")``
    at the test boundary affects this call site — see
    ``tests/helpers/pipeline_sweep.py::_patch_backends``. Chunks used to be
    written via ``get_storage_backend().insert_chunks(...)`` (Slice 49A
    wiring); Slice 49B moves this one call site onto the vector store so
    run-state and vector data never share a write path again.
    """
    start = time.monotonic()
    vector_store = store_factory.get_vector_store()
    guarded_insert = getattr(type(vector_store), "insert_chunks_with_capacity_check", None)
    if guarded_insert is None:
        vector_store.insert_chunks(chunk_docs)
    else:
        cast(Any, vector_store).insert_chunks_with_capacity_check(
            chunk_docs,
            dims=dims,
            run_id=run_id,
        )
    logger.debug(
        "vector store write — store=%s elapsed_ms=%s docs=%s",
        vector_store.storage_mode(),
        int((time.monotonic() - start) * 1000),
        len(chunk_docs),
    )


def run_sweep(experiment_id: str, config: ExperimentConfig) -> dict:
    """Execute all sweep runs for a pre-created experiment."""
    return _execute_sweep(experiment_id, config, skip_signatures=set())


def resume_sweep(experiment_id: str, config: ExperimentConfig) -> dict:
    """Continue a paused experiment, skipping parameter sets that already completed."""
    completed = _completed_param_signatures(experiment_id)
    logger.info(
        "resuming sweep — experiment %s, skipping %s completed parameter combination(s)",
        experiment_id,
        len(completed),
    )
    return _execute_sweep(experiment_id, config, skip_signatures=completed)


def _execute_sweep(
    experiment_id: str,
    config: ExperimentConfig,
    skip_signatures: set[ParamSignature],
) -> dict:
    """Declared sync; scheduled on the dedicated sweep executor (see executors.py)."""
    register_sweep_control(experiment_id)
    try:
        if config.execution.search_strategy == "bayesian":
            return _run_bayesian_inner(experiment_id, config, skip_signatures)
        return _run_sweep_inner(experiment_id, config, skip_signatures)
    except SearchIndexMismatchError as exc:
        return _fail_experiment_preflight(experiment_id, config, str(exc))
    except SIEUnavailableError as exc:
        return _fail_experiment_preflight(experiment_id, config, str(exc))
    finally:
        unregister_sweep_control(experiment_id)


def _run_bayesian_inner(
    experiment_id: str,
    config: ExperimentConfig,
    skip_signatures: set[ParamSignature],
) -> dict:
    del skip_signatures

    try:
        check_control(experiment_id)
    except ExperimentCancelledError:
        logger.info("sweep skipped — experiment %s cancel signalled before start", experiment_id)
        return {
            "experiment_id": experiment_id,
            "run_ids": [],
            "status": ExperimentStatus.CANCELLED,
        }

    validate_experiment_search_indexes(config)
    validate_sie_readiness(config)

    expanded = list(expand_sweep(config))
    template = expanded[0]
    planned_runs = resolve_bayesian_n_trials(config)
    max_optuna_calls = planned_runs * 3
    visited: set[tuple[int, int]] = set()
    if config.execution.parallelism > 1:
        logger.warning(
            "Bayesian mode ignores parallelism > 1 in trial objective loop; "
            "using sequential execution"
        )

    run_ids: list[str] = []
    trial_log: list[dict[str, object]] = []
    cancelled = False
    paused = False
    stop_after_failure = False
    infrastructure_error: str | None = None

    import optuna

    study = optuna.create_study(direction="maximize", sampler=optuna.samplers.TPESampler())
    best_trial: dict | None = None

    def _try_run_trial(
        trial: optuna.trial.Trial,
        params: RunParams,
    ) -> float | None:
        nonlocal cancelled
        nonlocal paused
        nonlocal stop_after_failure
        nonlocal infrastructure_error

        if stop_after_failure:
            return None

        try:
            check_control(experiment_id)
        except ExperimentCancelledError:
            cancelled = True
            stop_after_failure = True
            return None
        except ExperimentPausedError:
            paused = True
            stop_after_failure = True
            return None

        if not run_ids:
            get_storage_backend().update_experiment(
                experiment_id, {"started_at": datetime.now(UTC)}
            )

        run_id = str(uuid.uuid4())
        run_ids.append(run_id)
        try:
            _run_single(
                experiment_id,
                run_id,
                params,
                config.execution.parallelism,
            )
            return _compute_trial_score(experiment_id, run_id)
        except ExperimentCancelledError:
            cancelled = True
            stop_after_failure = True
            return None
        except ExperimentPausedError:
            paused = True
            stop_after_failure = True
            return None
        except SIEUnavailableError as exc:
            infrastructure_error = str(exc)
            stop_after_failure = True
            return None
        except Exception:
            if config.execution.on_error == "stop":
                stop_after_failure = True
            return None

    try:
        for _ in range(max_optuna_calls):
            if len(visited) >= grid_equivalent_count(config):
                break
            if len(run_ids) >= planned_runs:
                break

            trial = study.ask()
            try:
                params = _bayesian_trial_to_run_params(
                    config,
                    template,
                    trial,
                )
                candidate = (params.chunk_size, params.overlap)
                if candidate in visited:
                    study.tell(
                        trial,
                        values=None,
                        state=optuna.trial.TrialState.PRUNED,
                    )
                    trial_log.append(_make_trial_log_entry(params, "pruned", None))
                    continue

                visited.add(candidate)
                score = _try_run_trial(trial, params)
            except Exception:
                if cancelled or paused:
                    logger.info(
                        "bayesian stopped before completing planned trials — %s",
                        experiment_id,
                    )
                    break
                if stop_after_failure:
                    study.tell(trial, float("nan"), state=optuna.trial.TrialState.FAIL)
                    break

                study.tell(trial, float("nan"), state=optuna.trial.TrialState.FAIL)
                if config.execution.on_error == "stop":
                    stop_after_failure = True
                continue

            if score is None:
                study.tell(trial, float("nan"), state=optuna.trial.TrialState.FAIL)
                state = "interrupted" if (cancelled or paused) else "failed"
                trial_log.append(_make_trial_log_entry(params, state, None))
            else:
                study.tell(trial, score)
                trial_log.append(_make_trial_log_entry(params, "completed", score))

            if stop_after_failure:
                break

            try:
                check_control(experiment_id)
            except ExperimentCancelledError:
                cancelled = True
                break
            except ExperimentPausedError:
                paused = True
                break

    finally:
        if run_ids:
            best_trial = _run_best_trial_payload(experiment_id)
        attempted_trials = len(run_ids)
        discarded_trials = max(0, planned_runs - attempted_trials)

        final_status, failed_count = _finalise_bayesian_experiment(
            experiment_id,
            config,
            planned_runs,
            cancelled,
            paused,
            run_ids,
            attempted_trials,
            discarded_trials,
            best_trial,
            infrastructure_error,
            trial_log,
        )

    return {
        "experiment_id": experiment_id,
        "run_ids": run_ids,
        "status": final_status,
    }


def _bayesian_completion_reason(
    final_status: ExperimentStatus,
    failed_count: int,
    planned_trials: int,
    attempted_trials: int,
) -> CompletionReason:
    """Bayesian reason rules (unchanged from the inline finaliser block)."""
    if final_status == ExperimentStatus.COMPLETE and attempted_trials < planned_trials:
        return CompletionReason.COMPLETED_WITH_SAMPLING_SHORTFALL
    if final_status == ExperimentStatus.COMPLETE:
        return CompletionReason.ALL_PLANNED_TRIALS_COMPLETED
    if final_status == ExperimentStatus.FAILED and failed_count == planned_trials:
        return CompletionReason.ALL_TRIALS_FAILED
    if final_status == ExperimentStatus.FAILED:
        return CompletionReason.PARTIAL_FAILURES
    return CompletionReason.PARTIAL_COMPLETION


def _attempted_bayesian_outcome(
    experiment_id: str,
    planned_trials: int,
    attempted_trials: int,
) -> tuple[ExperimentStatus, int, CompletionReason]:
    """Outcome for a Bayesian study that attempted at least one trial."""
    final_status, failed_count = _compute_final_status(experiment_id, planned_trials)
    if final_status == ExperimentStatus.PARTIAL and failed_count == 0:
        final_status = ExperimentStatus.COMPLETE

    reason = _bayesian_completion_reason(
        final_status, failed_count, planned_trials, attempted_trials
    )
    if failed_count == planned_trials and final_status != ExperimentStatus.FAILED:
        return ExperimentStatus.FAILED, failed_count, CompletionReason.ALL_TRIALS_FAILED
    return final_status, failed_count, reason


def _resolve_bayesian_outcome(
    experiment_id: str,
    planned_trials: int,
    cancelled: bool,
    paused: bool,
    run_ids: list[str],
    attempted_trials: int,
) -> tuple[ExperimentStatus, int, CompletionReason]:
    if cancelled:
        return (
            ExperimentStatus.CANCELLED,
            _count_failed_runs(experiment_id),
            CompletionReason.CANCELLED_BY_USER,
        )
    if paused:
        return (
            ExperimentStatus.PAUSED,
            _count_failed_runs(experiment_id),
            CompletionReason.PAUSED_BY_USER,
        )
    if not run_ids:
        return ExperimentStatus.CANCELLED, 0, CompletionReason.CANCELLED_BEFORE_ATTEMPT
    return _attempted_bayesian_outcome(experiment_id, planned_trials, attempted_trials)


def _finalise_bayesian_experiment(
    experiment_id: str,
    config: ExperimentConfig,
    planned_trials: int,
    cancelled: bool,
    paused: bool,
    run_ids: list[str],
    attempted_trials: int,
    discarded_trials: int,
    best_trial: dict | None,
    infrastructure_error: str | None,
    trial_log: list[dict[str, object]] | None = None,
) -> tuple[ExperimentStatus, int]:
    final_status, failed_count, completion_reason = _resolve_bayesian_outcome(
        experiment_id,
        planned_trials,
        cancelled,
        paused,
        run_ids,
        attempted_trials,
    )

    experiment_update: dict = {
        "status": final_status,
        "run_count": planned_trials,
        "failed_count": failed_count,
        "completed_at": datetime.now(UTC),
        "grid_equivalent_count": grid_equivalent_count(config),
        "completion_reason": completion_reason.value,
    }

    bayesian_summary: dict[str, object] = {
        "grid_equivalent_count": grid_equivalent_count(config),
        "planned_trials": planned_trials,
        "attempted_trials": attempted_trials,
        "discarded_trials": discarded_trials,
        "not_started": max(
            0,
            planned_trials - attempted_trials - discarded_trials,
        ),
    }
    if discarded_trials > 0 and final_status == ExperimentStatus.PARTIAL:
        bayesian_summary["termination_reason"] = "sampler_candidate_exhaustion"

    if trial_log:
        bayesian_summary["trial_log"] = trial_log

    if best_trial is not None:
        bayesian_summary.update(
            {
                "best_query_avg_score": best_trial.get("query_avg_score"),
                "best_chunk_size": best_trial.get("chunk_size"),
                "best_overlap": best_trial.get("overlap"),
                "best_embedding_model": best_trial.get("embedding_model"),
                "best_retrieval_method": best_trial.get("retrieval_method"),
                "best_retriever_type": best_trial.get("retrieval_method"),
            }
        )

    experiment_update["bayesian_summary"] = bayesian_summary

    if infrastructure_error:
        experiment_update["error_message"] = infrastructure_error
        if final_status not in {ExperimentStatus.CANCELLED, ExperimentStatus.PAUSED}:
            final_status = ExperimentStatus.FAILED
            experiment_update["status"] = final_status
            experiment_update["completion_reason"] = CompletionReason.INFRASTRUCTURE_ERROR.value

    get_storage_backend().update_experiment(experiment_id, experiment_update)
    _log_failed_run_summary(experiment_id, failed_count)
    if best_trial is not None:
        _log_bayesian_summary(
            experiment_id,
            best_trial,
            planned_trials,
            grid_equivalent_count(config),
            trial_log,
        )

    return final_status, failed_count


_golden_persisted: set[str] = set()
_golden_persisted_lock = threading.Lock()
_golden_failure_traced = False


def _persist_golden_query_count(experiment_id: str, golden_queries: int) -> None:
    """Store the golden-dataset record count once, when the first run loads queries.

    ``golden_queries`` is ``len(load_queries(...))`` — the same loader that decides
    how many result rows each run writes. Write-once and idempotent: a stored value
    is never rewritten, so it goes stale if ``queries_file`` changes between pause
    and resume. A process-local memo limits the read to once per experiment per
    process. Best effort: stats fall back to inference if this fails.
    """
    with _golden_persisted_lock:
        if experiment_id in _golden_persisted:
            return
    try:
        backend = get_storage_backend()
        experiment = backend.find_experiment_by_id(experiment_id) or {}
        sweep = dict(experiment.get("sweep_summary") or {})
        if sweep.get("golden_queries") is None:
            sweep["golden_queries"] = golden_queries
            backend.update_experiment(experiment_id, {"sweep_summary": sweep})
        with _golden_persisted_lock:
            _golden_persisted.add(experiment_id)
    except Exception:
        global _golden_failure_traced
        with _golden_persisted_lock:
            first = not _golden_failure_traced
            _golden_failure_traced = True
        # Traceback once per process; later failures stay one line.
        logger.warning(
            "golden query count not persisted — experiment %s",
            experiment_id,
            exc_info=first,
        )


def _fail_experiment_preflight(
    experiment_id: str,
    config: ExperimentConfig,
    error_message: str,
) -> dict:
    """Mark experiment failed before any run starts due to search-index preflight."""
    runs = (
        resolve_bayesian_n_trials(config)
        if config.execution.search_strategy == "bayesian"
        else len(expand_sweep(config))
    )
    get_storage_backend().update_experiment(
        experiment_id,
        {
            "status": ExperimentStatus.FAILED,
            "run_count": runs,
            "failed_count": 0,
            "completion_reason": CompletionReason.INFRASTRUCTURE_ERROR.value,
            "completed_at": datetime.now(UTC),
            "error_message": error_message,
        },
    )
    logger.error(
        "experiment preflight failed — %s: %s",
        experiment_id,
        error_message,
    )
    return {
        "experiment_id": experiment_id,
        "run_ids": [],
        "status": ExperimentStatus.FAILED,
        "error_message": error_message,
    }


def _bayesian_trial_to_run_params(
    config: ExperimentConfig,
    template_run: RunParams,
    trial,
) -> RunParams:
    chunk_sizes = config.chunking.params.chunk_sizes
    overlaps = config.chunking.params.overlaps
    chunk_size = trial.suggest_categorical("chunk_size", chunk_sizes)
    overlap = trial.suggest_categorical("overlap", overlaps)
    return RunParams(
        **template_run.model_dump(exclude={"chunk_size", "overlap"}),
        chunk_size=int(chunk_size),
        overlap=int(overlap),
    )


def _compute_trial_score(experiment_id: str, run_id: str) -> float:
    results = get_storage_backend().find_results_for_run(experiment_id, run_id)
    if not results:
        return 0.0

    query_scores: dict[str, list[float]] = {}
    for result in results:
        query_text = str(result.get("query_text", ""))
        for scored in result.get("results", []):
            score = scored.get("rerank_score")
            if score is None:
                score = scored.get("dense_score", 0.0)
            query_scores.setdefault(query_text, []).append(float(score))

    if not query_scores:
        return 0.0

    query_avgs = [sum(values) / len(values) for values in query_scores.values() if values]
    if not query_avgs:
        return 0.0
    return sum(query_avgs) / len(query_avgs)


def _run_best_trial_payload(experiment_id: str) -> dict | None:
    from server.core.results_analyzer import analyze_results

    query_results = get_storage_backend().find_results_for_experiment(experiment_id)
    if not query_results:
        return None

    run_statuses = get_storage_backend().find_run_statuses(experiment_id)

    best_result = analyze_results(query_results, run_statuses).get("best_params")
    if not isinstance(best_result, dict):
        return None
    best: dict[Any, Any] = cast(dict[Any, Any], best_result)
    if not best:
        return None
    return best


def _log_bayesian_summary(
    experiment_id: str,
    best_trial: dict,
    planned_trials: int,
    grid_equivalent_count: int,
    trial_log: list[dict[str, object]] | None = None,
) -> None:
    best_score = best_trial.get("query_avg_score")
    best_signature = (
        best_trial.get("chunk_size"),
        best_trial.get("overlap"),
        best_trial.get("embedding_model"),
        best_trial.get("retrieval_method"),
    )
    logger.info(
        "bayesian complete — experiment=%s best=%s score=%s trials=%s/%s",
        experiment_id,
        best_signature,
        best_score,
        planned_trials,
        grid_equivalent_count,
    )
    if trial_log:
        by_state: dict[str, int] = {}
        for entry in trial_log:
            state = str(entry.get("state", "unknown"))
            by_state[state] = by_state.get(state, 0) + 1
        logger.info(
            "bayesian trial log — experiment=%s entries=%s states=%s",
            experiment_id,
            len(trial_log),
            by_state,
        )
        for i, entry in enumerate(trial_log, start=1):
            score = entry.get("score")
            score_str = f"{score:.4f}" if isinstance(score, float) else "—"
            logger.debug(
                "  trial %02d  chunk_size=%-4s overlap=%-3s state=%-11s score=%s",
                i,
                entry.get("chunk_size"),
                entry.get("overlap"),
                entry.get("state"),
                score_str,
            )


class _SweepControl:
    """Control flags a sweep accumulates while its runs execute.

    Replaces the four ``nonlocal`` flags the scheduler used to mutate. The
    recorded transitions are unchanged: a control signal both records itself
    and stops further submission.
    """

    def __init__(self) -> None:
        self.cancelled = False
        self.paused = False
        self.stop_after_failure = False
        self.infrastructure_error: str | None = None

    @property
    def interrupted(self) -> bool:
        return self.cancelled or self.paused

    def may_continue(self, experiment_id: str) -> bool:
        """Poll the control channel; record cancel/pause and stop the sweep."""
        try:
            check_control(experiment_id)
        except ExperimentCancelledError:
            self.cancelled = True
            self.stop_after_failure = True
            return False
        except ExperimentPausedError:
            self.paused = True
            self.stop_after_failure = True
            return False
        return True

    def note_infrastructure_error(self, message: str) -> None:
        self.infrastructure_error = message
        self.stop_after_failure = True

    def note_run_failure(self, on_error: str) -> None:
        if on_error == "stop":
            self.stop_after_failure = True


class _SweepScheduler:
    """Bounded-concurrency submission loop for one sweep's runs."""

    def __init__(
        self,
        experiment_id: str,
        config: ExperimentConfig,
        runs: list[RunParams],
        control: _SweepControl,
        executor: ThreadPoolExecutor,
    ) -> None:
        self._experiment_id = experiment_id
        self._config = config
        self._run_iter = iter(runs)
        self._control = control
        self._executor = executor
        self._futures: dict[Future, tuple[str, RunParams]] = {}
        self._started_at_set = False
        self.run_ids: list[str] = []

    def drain(self) -> None:
        """Keep ``parallelism`` runs in flight until the sweep ends or stops."""
        for _ in range(self._config.execution.parallelism):
            if not self._submit_next():
                break

        while self._futures:
            done, _ = wait(self._futures.keys(), return_when=FIRST_COMPLETED)
            if not done:
                break

            self._collect(done)
            if self._control.stop_after_failure:
                continue
            if not self._control.may_continue(self._experiment_id):
                continue

            while self._submit_next():
                pass

    def _collect(self, done: set[Future]) -> None:
        for future in done:
            run_id, _ = self._futures.pop(future)
            self._record_run_outcome(future, run_id)
            if self._control.interrupted:
                self._control.stop_after_failure = True

    def _record_run_outcome(self, future: Future, run_id: str) -> None:
        try:
            future.result()
        except ExperimentCancelledError:
            self._control.cancelled = True
            logger.info("experiment cancelled — %s during run %s", self._experiment_id, run_id)
        except ExperimentPausedError:
            self._control.paused = True
            logger.info("experiment paused — %s during run %s", self._experiment_id, run_id)
        except SIEUnavailableError as exc:
            self._control.note_infrastructure_error(str(exc))
            logger.error(
                "SIE unavailable — stopping experiment %s after run %s: %s",
                self._experiment_id,
                run_id,
                exc,
            )
        except Exception as e:
            logger.error("run failed — %s: %s", run_id, e, exc_info=True)
            self._control.note_run_failure(self._config.execution.on_error)

    def _submit_next(self) -> bool:
        """Submit exactly one run if available and control allows execution."""
        if self._control.stop_after_failure:
            return False

        try:
            params = next(self._run_iter)
        except StopIteration:
            return False

        if not self._control.may_continue(self._experiment_id):
            return False

        self._mark_started()
        run_id = str(uuid.uuid4())
        self.run_ids.append(run_id)
        logger.info("run submitted — experiment %s, run_id=%s", self._experiment_id, run_id)
        self._futures[
            self._executor.submit(
                _run_single,
                self._experiment_id,
                run_id,
                params,
                self._config.execution.parallelism,
            )
        ] = (run_id, params)
        return True

    def _mark_started(self) -> None:
        if self._started_at_set:
            return
        get_storage_backend().update_experiment(
            self._experiment_id, {"started_at": datetime.now(UTC)}
        )
        self._started_at_set = True


def _cancelled_experiment_result(experiment_id: str) -> dict:
    return {
        "experiment_id": experiment_id,
        "run_ids": [],
        "status": ExperimentStatus.CANCELLED,
    }


def _cancel_signalled_before_start(experiment_id: str) -> bool:
    """True when the control channel already holds a cancel for this sweep."""
    try:
        check_control(experiment_id)
    except ExperimentCancelledError:
        return True
    return False


def _sweep_completion_reason(
    final_status: ExperimentStatus,
    failed_count: int,
    tally: RunTally,
    expected_run_count: int,
) -> CompletionReason:
    """Grid-sweep reason rules (unchanged from the inline decision block)."""
    if final_status == ExperimentStatus.COMPLETE:
        return CompletionReason.ALL_PLANNED_TRIALS_COMPLETED
    if final_status == ExperimentStatus.FAILED:
        return _failed_sweep_reason(failed_count, tally, expected_run_count)
    if final_status == ExperimentStatus.PARTIAL:
        return _partial_sweep_reason(failed_count, tally)
    return CompletionReason.PARTIAL_OUTCOMES


def _failed_sweep_reason(
    failed_count: int,
    tally: RunTally,
    expected_run_count: int,
) -> CompletionReason:
    if failed_count == 0 and tally.complete == 0:
        return CompletionReason.INTERRUPTED_BEFORE_COMPLETION
    if failed_count == expected_run_count:
        return CompletionReason.ALL_TRIALS_FAILED
    return CompletionReason.PARTIAL_OUTCOMES


def _partial_sweep_reason(failed_count: int, tally: RunTally) -> CompletionReason:
    if failed_count == 0 and tally.interrupted > 0:
        return CompletionReason.PAUSED_OR_INTERRUPTED_BEFORE_COMPLETION
    if failed_count > 0:
        return CompletionReason.MIXED_OUTCOMES
    return CompletionReason.PARTIAL_OUTCOMES


def _resolve_sweep_outcome(
    experiment_id: str,
    control: _SweepControl,
    expected_run_count: int,
) -> tuple[ExperimentStatus, int, CompletionReason]:
    """Final status, failed count and reason for a grid sweep."""
    if control.cancelled:
        return (
            ExperimentStatus.CANCELLED,
            _count_failed_runs(experiment_id),
            CompletionReason.CANCELLED_BY_USER,
        )
    if control.paused:
        return (
            ExperimentStatus.PAUSED,
            _count_failed_runs(experiment_id),
            CompletionReason.PAUSED_BY_USER,
        )

    final_status, failed_count = _compute_final_status(experiment_id, expected_run_count)
    tally = tally_runs(get_storage_backend().find_run_statuses(experiment_id))
    reason = _sweep_completion_reason(final_status, failed_count, tally, expected_run_count)
    return final_status, failed_count, reason


def _persist_sweep_outcome(
    experiment_id: str,
    control: _SweepControl,
    expected_run_count: int,
) -> ExperimentStatus:
    final_status, failed_count, completion_reason = _resolve_sweep_outcome(
        experiment_id, control, expected_run_count
    )

    experiment_update: dict = {
        "status": final_status,
        "run_count": expected_run_count,
        "failed_count": failed_count,
        "completion_reason": completion_reason.value,
        "completed_at": datetime.now(UTC),
    }
    if control.infrastructure_error:
        experiment_update["error_message"] = control.infrastructure_error
        if final_status not in {ExperimentStatus.CANCELLED, ExperimentStatus.PAUSED}:
            final_status = ExperimentStatus.FAILED
            experiment_update["status"] = final_status
            experiment_update["completion_reason"] = CompletionReason.INFRASTRUCTURE_ERROR.value

    get_storage_backend().update_experiment(experiment_id, experiment_update)
    _log_failed_run_summary(experiment_id, failed_count)
    return final_status


def _run_sweep_inner(
    experiment_id: str,
    config: ExperimentConfig,
    skip_signatures: set[ParamSignature],
) -> dict:
    if _experiment_cancelled_in_db(experiment_id):
        logger.info("sweep skipped — experiment %s already cancelled", experiment_id)
        return _cancelled_experiment_result(experiment_id)

    if _cancel_signalled_before_start(experiment_id):
        logger.info("sweep skipped — experiment %s cancel signalled before start", experiment_id)
        return _cancelled_experiment_result(experiment_id)

    validate_experiment_search_indexes(config)
    validate_sie_readiness(config)
    all_runs = list(expand_sweep(config))
    runs = [params for params in all_runs if _params_signature(params) not in skip_signatures]
    logger.info(
        "sweep scheduled — experiment %s, %s runnable run(s) of %s total",
        experiment_id,
        len(runs),
        len(all_runs),
    )

    control = _SweepControl()
    with ThreadPoolExecutor(
        max_workers=config.execution.parallelism,
        thread_name_prefix=f"sweep-{experiment_id[:8]}",
    ) as executor:
        scheduler = _SweepScheduler(experiment_id, config, runs, control, executor)
        scheduler.drain()

    final_status = _persist_sweep_outcome(experiment_id, control, len(all_runs))
    logger.info("sweep finished — experiment %s, status=%s", experiment_id, final_status)

    return {
        "experiment_id": experiment_id,
        "run_ids": scheduler.run_ids,
        "status": final_status,
    }


def _count_failed_runs(experiment_id: str) -> int:
    return get_storage_backend().count_runs_by_phase(experiment_id, Phase.FAILED.value)


def _log_failed_run_summary(experiment_id: str, failed_count: int) -> None:
    if failed_count <= 0:
        return
    runs = get_storage_backend().find_runs_by_phase(experiment_id, Phase.FAILED.value, limit=10)
    summaries: list[str] = []
    for doc in runs:
        run_id = str(doc.get("run_id", "?"))
        label = (
            f"{run_id[:8]}… "
            f"({doc.get('embedding_model')}/{doc.get('chunking_method')}/{doc.get('chunk_size')})"
        )
        err = doc.get("error_message")
        if err:
            label = f"{label}: {str(err)[:80]}"
        summaries.append(label)
    extra = f" — {'; '.join(summaries)}"
    if failed_count > len(summaries):
        extra += f" (+{failed_count - len(summaries)} more)"
    logger.warning(
        "failed runs summary — experiment %s, %s failure(s)%s",
        experiment_id,
        failed_count,
        extra,
    )


def _compute_final_status(
    experiment_id: str,
    expected_run_count: int,
) -> tuple[ExperimentStatus, int]:
    tally = tally_runs(get_storage_backend().find_run_statuses(experiment_id))
    complete, failed = tally.complete, tally.failed

    if complete == expected_run_count and failed == 0:
        return ExperimentStatus.COMPLETE, failed
    if failed == expected_run_count or (failed > 0 and complete == 0):
        return ExperimentStatus.FAILED, failed
    return ExperimentStatus.PARTIAL, failed


def _run_single(
    experiment_id: str,
    run_id: str,
    params: RunParams,
    embedding_parallelism: int = 1,
) -> None:
    """Execute one run of the pipeline for a single parameter combination."""
    retriever_summary = ", ".join(
        r.type.value
        if r.type in {RetrieverType.DENSE, RetrieverType.SPARSE, RetrieverType.HYBRID}
        else f"{r.type.value}({r.provider}:{r.model})"
        for r in params.retrievers
    )
    logger.info(
        "run pipeline — %s model=%s chunking=%s size=%s+%s retrievers=[%s]",
        run_id,
        params.embedding_model,
        params.chunking_method.value,
        params.chunk_size,
        params.overlap,
        retriever_summary,
    )

    _model_info = EMBEDDING_MODELS.get(params.embedding_model)
    run_status = RunStatus(
        run_id=run_id,
        experiment_id=experiment_id,
        phase=Phase.QUEUED,
        database_provider=params.database_provider,
        embedding_provider=params.embedding_provider,
        embedding_model=params.embedding_model,
        chunking_method=params.chunking_method,
        chunk_size=params.chunk_size,
        overlap=params.overlap,
        padding=params.padding,
        retrievers=params.retrievers,
        retrieval_method=params.retrieval_method,
        retrieval_provider=params.retrieval_provider,
        retrieval_model=params.retrieval_model,
        embedding_dimensions=_model_info["dimensions"] if _model_info else None,
    )
    get_storage_backend().insert_run_status(run_status.model_dump())

    try:
        check_control(experiment_id)
        _update_phase(run_id, Phase.PARSING)
        text = load_all_files(params.data_paths)
        if not text.strip():
            logger.warning(
                "parse empty — run %s, 0 chars from %s path(s); check PDF text or input files",
                run_id,
                len(params.data_paths),
            )
        else:
            logger.info(
                "parse OK — run %s, %s chars from %s path(s)",
                run_id,
                len(text),
                len(params.data_paths),
            )

        check_control(experiment_id)
        _update_phase(run_id, Phase.CHUNKING)
        chunks = chunk_text(
            text, params.chunking_method, params.chunk_size, params.overlap, params.padding
        )
        if not chunks:
            logger.warning(
                "chunking empty — run %s, 0 chunks from %s chars; embedding/retrieval empty",
                run_id,
                len(text),
            )
        else:
            logger.info("chunking OK — run %s, %s chunks", run_id, len(chunks))

        check_control(experiment_id)
        _update_phase(run_id, Phase.EMBEDDING)
        embed_docs_fn, embed_query_fn = get_embedder(params.embedding_provider)

        def cancel_check() -> None:
            check_control(experiment_id)

        embed_kwargs: dict[str, object] = {"cancel_check": cancel_check}
        if params.embedding_provider == "local":
            embed_kwargs["parallelism"] = embedding_parallelism

        embeddings = embed_docs_fn(
            chunks,
            params.embedding_model,
            **embed_kwargs,
        )
        logger.info("embed OK — run %s, %s embeddings", run_id, len(embeddings))

        check_control(experiment_id)
        _update_phase(run_id, Phase.STORING)
        chunk_docs = [
            {
                "chunk_id": f"{run_id}_{i}",
                "experiment_id": experiment_id,
                "run_id": run_id,
                "text": chunk,
                "index": i,
                "embedding": emb,
                "embedding_model": params.embedding_model,
                "chunk_method": params.chunking_method.value,
                "chunk_size": params.chunk_size,
                "overlap": params.overlap,
                "padding": params.padding,
            }
            for i, (chunk, emb) in enumerate(zip(chunks, embeddings))
        ]
        _store_chunks(
            chunk_docs,
            run_id=run_id,
            dims=_model_info["dimensions"] if _model_info else 384,
        )
        logger.info("chunks stored — %s documents", len(chunk_docs))

        check_control(experiment_id)
        _update_phase(run_id, Phase.QUERYING)
        queries = load_queries(params.queries_file)
        logger.info("query phase — run %s, %s queries", run_id, len(queries))
        _persist_golden_query_count(experiment_id, len(queries))

        for i, q in enumerate(queries, start=1):
            check_control(experiment_id)
            query_id = str(uuid.uuid4())
            logger.debug(
                "query trace — run %s query %s/%s persona=%s text=%s",
                run_id,
                i,
                len(queries),
                q.persona_id,
                q.text[:60] + ("..." if len(q.text) > 60 else ""),
            )

            retriever_cfg = _primary_retriever(params)
            query_embedding: list[float] | None = None

            if retriever_cfg.type in _TRADITIONAL_RETRIEVER_TYPES:
                search_results, _ = _search_traditional_retriever(
                    retriever_cfg,
                    run_id=run_id,
                    query_text=q.text,
                    experiment_id=experiment_id,
                    embedding_model=params.embedding_model,
                    embed_query_fn=embed_query_fn,
                    top_k=params.top_k_initial,
                    query_embedding=query_embedding,
                )
                search_results = search_results[: params.top_k_final]
                logger.debug(
                    "retrieval hits — run %s query %s/%s method=%s count=%s",
                    run_id,
                    i,
                    len(queries),
                    retriever_cfg.type.value,
                    len(search_results),
                )
            elif retriever_cfg.type in _RERANKER_RETRIEVER_TYPES:
                search_results = _search_reranker_retriever(
                    retriever_cfg,
                    run_id=run_id,
                    query_text=q.text,
                    experiment_id=experiment_id,
                    embedding_model=params.embedding_model,
                    embed_query_fn=embed_query_fn,
                    top_k_initial=params.top_k_initial,
                    top_k_final=params.top_k_final,
                )
                logger.debug(
                    "rerank OK — run %s query %s/%s type=%s count=%s",
                    run_id,
                    i,
                    len(queries),
                    retriever_cfg.type.value,
                    len(search_results),
                )
            else:
                raise ValueError(f"Unknown retriever type: {retriever_cfg.type}")

            query_result = QueryResult(
                query_id=query_id,
                experiment_id=experiment_id,
                run_id=run_id,
                query_text=q.text,
                persona_id=q.persona_id,
                focus=q.focus,
                results=search_results,
                top_k=len(search_results),
            )
            get_storage_backend().insert_result(query_result.model_dump())

        logger.info("queries complete — run %s, %s queries", run_id, len(queries))

        AimLogger.log_run(
            {
                "experiment_id": experiment_id,
                "run_id": run_id,
                "vector_store": settings.vector_store_backend or settings.storage_backend,
                "run_state_store": settings.storage_backend,
                "model_name": params.embedding_model,
                "model_source": params.embedding_provider,
                "retrieval_method": params.retrieval_method.value,
                "chunking_method": params.chunking_method.value,
                "chunk_size": params.chunk_size,
                "overlap": params.overlap,
                "latency_ms": int(
                    (time.monotonic() - _run_start_times.get(run_id, time.monotonic())) * 1000
                ),
            }
        )
        _update_phase(run_id, Phase.COMPLETE)

    except ExperimentCancelledError:
        logger.info("run interrupted — %s cancelled", run_id)
        _update_phase(run_id, Phase.INTERRUPTED, error_message="Cancelled by user")
        raise
    except ExperimentPausedError:
        logger.info("run interrupted — %s paused", run_id)
        _update_phase(run_id, Phase.INTERRUPTED, error_message="Paused by user")
        raise
    except Exception as e:
        logger.error("run failed — %s: %s", run_id, e, exc_info=True)
        _update_phase(run_id, Phase.FAILED, error_message=str(e))
        raise


def _update_phase(run_id: str, phase: Phase, error_message: str | None = None) -> None:
    """Update run status and elapsed time through the active storage backend."""
    now = time.monotonic()
    if run_id not in _run_start_times:
        _run_start_times[run_id] = now

    elapsed_ms = int((now - _run_start_times[run_id]) * 1000)
    logger.info("phase updated — run %s, %s (%sms)", run_id, phase.value, elapsed_ms)

    get_storage_backend().update_run_phase(
        run_id,
        phase=phase.value,
        updated_at=datetime.now(UTC),
        elapsed_ms=elapsed_ms,
        error_message=error_message,
    )

    if phase in (Phase.COMPLETE, Phase.FAILED, Phase.INTERRUPTED):
        _run_start_times.pop(run_id, None)
