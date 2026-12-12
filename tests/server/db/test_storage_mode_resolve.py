"""
Author: Slice 37 planning/execution
Created: 2026-07-26
Scope: start-services mode resolver (engine × location) — scripts/lib/storage_mode.sh
"""

from __future__ import annotations

import os
import re
import subprocess
from pathlib import Path

import pytest

from tests.helpers.repo_paths import repo_root_from

_REPO = repo_root_from(Path(__file__))
_LIB = _REPO / "scripts" / "lib" / "storage_mode.sh"

# Every env var that can steer mode resolution. Cleared before each scenario so a
# developer's own .env / shell cannot change outcomes.
_MODE_ENV_KEYS = (
    "RAG_MONGODB_LOCAL",
    "RAG_MONGODB_CLOUD",
    "RAG_POSTGRES_LOCAL",
    "RAG_POSTGRES_CLOUD",
    "RAG_LOCAL_ATLAS",
    "RAG_LOCAL_POSTGRES",
    "STORAGE_BACKEND",
    "MONGODB_ATLAS_CLOUD_URI",
    "MONGODB_ATLAS_LOCAL_URI",
    "POSTGRES_CLOUD_URL",
    "POSTGRES_LOCAL_URL",
    "ELASTICSEARCH_CLOUD_URL",
    "ELASTICSEARCH_LOCAL_URL",
    # Legacy — cleared for test isolation; still accepted by apply_postgres_uri_aliases
    "DATABASE_URL",
    "SUPABASE_URI",
    "MONGODB_URI",
    "RAG_FORCE_BUILD",
)


def _clean_env(**overrides: str) -> dict[str, str]:
    """Process env with every mode selector removed, plus explicit overrides."""
    env = os.environ.copy()
    for key in _MODE_ENV_KEYS:
        env.pop(key, None)
    env.update(overrides)
    return env


def _resolve(
    *args: str,
    env: dict[str, str] | None = None,
) -> subprocess.CompletedProcess[str]:
    """
    Run resolve_stack_mode in a clean bash and print STACK_STORAGE_MODE.
    """
    quoted = " ".join(f"'{a}'" for a in args)
    script = f"""
set -euo pipefail
source '{_LIB}'
resolve_stack_mode {quoted}
printf 'mode=%s\\n' "$STACK_STORAGE_MODE"
printf 'db=%s\\n' "$STACK_DB_TYPE"
printf 'loc=%s\\n' "$STACK_LOCATION"
printf 'atlas=%s\\n' "$LOCAL_ATLAS"
printf 'pg=%s\\n' "$LOCAL_POSTGRES"
printf 'cli=%s\\n' "${{STACK_MODE_FROM_CLI:-0}}"
"""
    merged = _clean_env(**(env or {}))
    return subprocess.run(
        ["bash", "-c", script],
        capture_output=True,
        text=True,
        cwd=_REPO,
        env=merged,
        check=False,
    )


def _kv(stdout: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for line in stdout.strip().splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            out[key] = value
    return out


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (("--mongodb-local",), "mongodb-local"),
        (("--mongodb-cloud",), "mongodb-cloud"),
        (("--postgres-local",), "postgres-local"),
        (("--supabase-local",), "postgres-local"),
        (("--postgres-cloud",), "postgres-cloud"),
    ],
)
def test_given_a_stack_flag_when_resolved_then_storage_mode_matches(
    args: tuple[str, ...],
    expected: str,
) -> None:
    """
    Scenario: Canonical flags and the Supabase local alias map to storage modes.
    Slice: slice-70-supabase-local-alias

    Given a single mode selector
    When resolve_stack_mode runs
    Then STACK_STORAGE_MODE equals the expected compound.
    """
    ### Given / When
    result = _resolve(*args)

    ### Then
    assert result.returncode == 0, f"Stack mode resolution failed: {result.stderr}"
    assert _kv(result.stdout)["mode"] == expected, "Resolved mode differs from the flag contract"


def test_given_supabase_local_flag_when_resolved_then_cli_mode_is_explicit() -> None:
    """
    Scenario: The Supabase-named local alias cannot be overridden by .env resolution.
    Slice: slice-70-supabase-local-alias

    Given --supabase-local selects the local Postgres stack
    When resolve_stack_mode handles the flag
    Then it reports canonical postgres-local mode as an explicit selector.
    """
    ### Given / When
    result = _resolve("--supabase-local")
    actual_state = _kv(result.stdout)

    ### Then
    assert result.returncode == 0, f"Alias resolution failed: {result.stderr}"
    assert actual_state["mode"] == "postgres-local", "Alias changed the canonical mode"
    assert actual_state["cli"] == "1", "Alias must prevent .env mode from overriding it"


def test_given_supabase_local_and_mongodb_cloud_when_resolved_then_conflict_is_reported() -> None:
    """
    Scenario: The local alias conflicts with another backend selector.
    Slice: slice-70-supabase-local-alias

    Given --supabase-local and --mongodb-cloud together
    When resolve_stack_mode handles the flags
    Then it rejects the conflicting backend selection.
    """
    ### Given / When
    result = _resolve("--supabase-local", "--mongodb-cloud")

    ### Then
    assert result.returncode == 1, "Conflicting modes must be rejected"
    assert "conflicting mode selectors" in result.stderr, "Conflict guidance must be shown"
    assert "postgres-local" in result.stderr, "Alias must identify its canonical mode"
    assert "mongodb-cloud" in result.stderr, "The second conflicting mode must be named"


def test_given_supabase_local_when_help_is_requested_then_alias_is_explained() -> None:
    """
    Scenario: Launcher help explains the local Postgres alias.
    Slice: slice-70-supabase-local-alias

    Given the user requests launcher help
    When the help is rendered
    Then it identifies --supabase-local as an alias for local pgvector/Postgres.
    """
    ### Given / When
    result = subprocess.run(
        ["bash", str(_REPO / "start-services.sh"), "--help"],
        capture_output=True,
        text=True,
        cwd=_REPO,
        check=False,
    )

    ### Then
    assert result.returncode == 0, f"Launcher help failed: {result.stderr}"
    assert "--supabase-local" in result.stdout, "Help must list the local alias"
    assert "Alias for --postgres-local" in result.stdout, "Help must explain canonical behavior"


@pytest.mark.parametrize(
    ("env_var", "expected"),
    [
        ("RAG_MONGODB_LOCAL", "mongodb-local"),
        ("RAG_MONGODB_CLOUD", "mongodb-cloud"),
        ("RAG_POSTGRES_LOCAL", "postgres-local"),
        ("RAG_POSTGRES_CLOUD", "postgres-cloud"),
    ],
)
def test_canonical_env_selectors_resolve_storage_mode(env_var: str, expected: str) -> None:
    """
    Scenario: Each canonical RAG_* env selector maps to one storage_mode compound.
    Slice: slice-37-postgres-local-cloud-parity

    Given a single RAG_* env selector set to 1 and no flags
    When resolve_stack_mode runs
    Then STACK_STORAGE_MODE equals the expected compound.
    """
    ### Given / When
    result = _resolve(env={env_var: "1"})

    ### Then
    assert result.returncode == 0, result.stderr
    assert _kv(result.stdout)["mode"] == expected


@pytest.mark.parametrize(
    ("env_var", "expected", "replacement"),
    [
        ("RAG_LOCAL_ATLAS", "mongodb-local", "--mongodb-local"),
        ("RAG_LOCAL_POSTGRES", "postgres-local", "--postgres-local"),
    ],
)
def test_deprecated_env_selectors_still_resolve_and_warn(
    env_var: str,
    expected: str,
    replacement: str,
) -> None:
    """
    Scenario: Deprecated RAG_LOCAL_* env selectors keep working and warn.
    Slice: slice-37-postgres-local-cloud-parity

    Given a deprecated RAG_LOCAL_* env selector set to 1
    When resolve_stack_mode runs
    Then the mode still resolves and stderr names the canonical replacement.
    """
    ### Given / When
    result = _resolve(env={env_var: "1"})

    ### Then
    assert result.returncode == 0, result.stderr
    assert _kv(result.stdout)["mode"] == expected
    assert "Deprecated:" in result.stderr
    assert replacement in result.stderr


def test_empty_database_url_resolves_postgres_cloud() -> None:
    """
    Scenario: An empty DATABASE_URL is treated as unset, not as a local URI.
    Slice: slice-37-postgres-local-cloud-parity

    Given STORAGE_BACKEND=postgres and DATABASE_URL set to an empty string (legacy var)
    When resolve_stack_mode runs with no flags
    Then the location falls back to cloud (empty legacy var is not promoted to POSTGRES_LOCAL_URL).
    """
    ### Given / When
    result = _resolve(env={"STORAGE_BACKEND": "postgres", "DATABASE_URL": ""})

    ### Then
    assert result.returncode == 0, result.stderr
    assert _kv(result.stdout)["mode"] == "postgres-cloud"


def test_local_postgres_hints_never_echo_operator_database_url() -> None:
    """
    Scenario: Post-start hints never leak the operator's connection secret.
    Slice: slice-37-postgres-local-cloud-parity

    Given POSTGRES_CLOUD_URL holds a hosted URI containing a password
    When print_local_postgres_cli_hints renders the operator hints
    Then the password never appears in the output.
    """
    ### Given
    secret = "s3cr3t-not-for-stdout"  # noqa: S105 - test fixture, not a real credential
    hosted_uri = (
        f"postgresql://postgres.ref:{secret}@aws-0-eu-west-2.pooler.supabase.com:5432/postgres"
    )
    script = f"""
set -euo pipefail
source '{_LIB}'
source '{_REPO / "scripts" / "lib" / "compose.sh"}'
print_local_postgres_cli_hints
"""
    env = _clean_env(POSTGRES_CLOUD_URL=hosted_uri)

    ### When
    result = subprocess.run(
        ["bash", "-c", script],
        capture_output=True,
        text=True,
        cwd=_REPO,
        env=env,
        check=False,
    )

    ### Then
    assert result.returncode == 0, result.stderr
    assert secret not in result.stdout
    assert secret not in result.stderr
    assert "./start-services.sh postgres reset" in result.stdout
    assert "docker rm -f" not in result.stdout


def test_wait_for_postgres_local_healthy_exists_as_shared_helper() -> None:
    """
    Scenario: Postgres health wait is a shared compose helper (Mongo parity).
    Slice: slice-38-cutover-adr-004

    Given compose.sh is sourced
    When wait_for_postgres_local_healthy is typed
    Then the function is defined (not inlined only in start-services).
    """
    ### Given / When
    result = subprocess.run(
        [
            "bash",
            "-c",
            f"source '{_REPO / 'scripts' / 'lib' / 'compose.sh'}'; "
            "type wait_for_postgres_local_healthy; type print_postgres_local_reset_hint",
        ],
        capture_output=True,
        text=True,
        cwd=_REPO,
        env=_clean_env(),
        check=False,
    )

    ### Then
    assert result.returncode == 0, result.stderr
    assert "wait_for_postgres_local_healthy is a function" in result.stdout
    assert "print_postgres_local_reset_hint is a function" in result.stdout


def test_conflicting_flags_fail_before_mode_export() -> None:
    """
    Scenario: Conflicting mode selectors fail with actionable output.
    Slice: slice-37-postgres-local-cloud-parity

    Given --postgres-local and --mongodb-cloud together
    When resolve_stack_mode runs
    Then it exits non-zero and names both selectors.
    """
    ### Given / When
    result = _resolve("--postgres-local", "--mongodb-cloud")

    ### Then
    assert result.returncode == 1
    assert "conflicting mode selectors" in result.stderr
    assert "--postgres-local" in result.stderr
    assert "--mongodb-cloud" in result.stderr


@pytest.mark.parametrize("flag", ["--local", "-l", "--postgres", "-p"])
def test_removed_alias_flags_are_rejected(flag: str) -> None:
    """
    Scenario: Removed alias flags fail as unknown options.
    Slice: slice-37-postgres-local-cloud-parity

    Given a removed alias flag such as --local or --postgres
    When resolve_stack_mode runs
    Then it exits non-zero and reports an unknown option.
    """
    ### Given / When
    result = _resolve(flag)

    ### Then
    assert result.returncode != 0
    assert "Unknown option" in result.stderr


def test_bare_start_respects_storage_backend_postgres() -> None:
    """
    Scenario: Bare start resolves from STORAGE_BACKEND=postgres.
    Slice: slice-37-postgres-local-cloud-parity

    Given STORAGE_BACKEND=postgres and a local POSTGRES_LOCAL_URL
    When resolve_stack_mode runs with no flags
    Then mode is postgres-local and LOCAL_POSTGRES=1.
    """
    ### Given / When
    result = _resolve(
        env={
            "STORAGE_BACKEND": "postgres",
            "POSTGRES_LOCAL_URL": "postgresql://rag:rag@localhost:5433/rag_params_finder",
        }
    )

    ### Then
    assert result.returncode == 0, result.stderr
    data = _kv(result.stdout)
    assert data["mode"] == "postgres-local"
    assert data["pg"] == "1"
    assert data["atlas"] == "0"


def test_bare_start_defaults_to_mongodb_cloud() -> None:
    """
    Scenario: Bare start with no backend flag defaults to mongodb-cloud.
    Slice: slice-37-postgres-local-cloud-parity

    Given an empty mode environment
    When resolve_stack_mode runs with no flags
    Then mode is mongodb-cloud.
    """
    ### Given / When
    result = _resolve()

    ### Then
    assert result.returncode == 0, result.stderr
    assert _kv(result.stdout)["mode"] == "mongodb-cloud"


def test_ensure_postgres_cloud_requires_database_url_not_mongodb_uri() -> None:
    """
    Scenario: Hosted postgres ensure_env demands POSTGRES_CLOUD_URL only.
    Slice: slice-37-postgres-local-cloud-parity

    Given --postgres-cloud without POSTGRES_CLOUD_URL
    When ensure_stack_mode_env runs
    Then it fails mentioning POSTGRES_CLOUD_URL and not MONGODB_URI / MONGODB_ATLAS_CLOUD_URI.
    """
    ### Given
    script = f"""
set -euo pipefail
source '{_LIB}'
resolve_stack_mode --postgres-cloud
ensure_stack_mode_env
"""
    env = _clean_env()

    ### When
    result = subprocess.run(
        ["bash", "-c", script],
        capture_output=True,
        text=True,
        cwd=_REPO,
        env=env,
        check=False,
    )

    ### Then
    assert result.returncode == 1
    assert "POSTGRES_CLOUD_URL" in result.stderr
    assert "MONGODB_URI" not in result.stderr
    assert "MONGODB_ATLAS" not in result.stderr


def test_ensure_postgres_cloud_accepts_supabase_uri_alias() -> None:
    """
    Scenario: Legacy SUPABASE_URI is promoted to POSTGRES_CLOUD_URL via apply_postgres_uri_aliases.
    Slice: slice-37-postgres-local-cloud-parity

    Given --postgres-cloud with SUPABASE_URI only (legacy alias)
    When ensure_stack_mode_env runs
    Then it succeeds and POSTGRES_CLOUD_URL is exported from the alias.
    """
    ### Given
    script = f"""
set -euo pipefail
source '{_LIB}'
resolve_stack_mode --postgres-cloud
ensure_stack_mode_env
printf 'postgres_cloud_url=%s\\n' "$POSTGRES_CLOUD_URL"
"""
    env = _clean_env(
        SUPABASE_URI="postgresql://postgres:secret@db.example.supabase.co:5432/postgres"
    )

    ### When
    result = subprocess.run(
        ["bash", "-c", script],
        capture_output=True,
        text=True,
        cwd=_REPO,
        env=env,
        check=False,
    )

    ### Then
    assert result.returncode == 0, result.stderr
    expected = (
        "postgres_cloud_url=postgresql://postgres:secret@db.example.supabase.co:5432/postgres"
    )
    assert expected in result.stdout


def test_ensure_postgres_local_does_not_require_mongodb_uri() -> None:
    """
    Scenario: Local postgres ensure_env never requires MONGODB_URI.
    Slice: slice-37-postgres-local-cloud-parity

    Given --postgres-local
    When ensure_stack_mode_env runs without MONGODB_URI
    Then it succeeds.
    """
    ### Given
    script = f"""
set -euo pipefail
source '{_LIB}'
resolve_stack_mode --postgres-local
ensure_stack_mode_env
printf 'ok\\n'
"""
    env = _clean_env()

    ### When
    result = subprocess.run(
        ["bash", "-c", script],
        capture_output=True,
        text=True,
        cwd=_REPO,
        env=env,
        check=False,
    )

    ### Then
    assert result.returncode == 0, result.stderr
    assert "ok" in result.stdout


def test_mongodb_local_exports_storage_backend_over_hostile_postgres_env() -> None:
    """
    Scenario: --mongodb-local forces STORAGE_BACKEND=mongodb despite leftover postgres.
    Slice: slice-38-cutover-adr-004

    Given STORAGE_BACKEND=postgres in the environment
    When resolve_stack_mode --mongodb-local and export_storage_backend_for_stack run
    Then STORAGE_BACKEND is mongodb.
    """
    ### Given
    script = f"""
set -euo pipefail
source '{_LIB}'
resolve_stack_mode --mongodb-local
export_storage_backend_for_stack
printf 'backend=%s\\n' "$STORAGE_BACKEND"
printf 'mode=%s\\n' "$STACK_STORAGE_MODE"
"""
    env = _clean_env(STORAGE_BACKEND="postgres")

    ### When
    result = subprocess.run(
        ["bash", "-c", script],
        capture_output=True,
        text=True,
        cwd=_REPO,
        env=env,
        check=False,
    )

    ### Then
    assert result.returncode == 0, result.stderr
    data = _kv(result.stdout)
    assert data["backend"] == "mongodb", result.stdout
    assert data["mode"] == "mongodb-local"


def test_mongodb_cloud_exports_storage_backend_over_hostile_postgres_env() -> None:
    """
    Scenario: --mongodb-cloud forces STORAGE_BACKEND=mongodb despite leftover postgres.
    Slice: slice-38-cutover-adr-004

    Given STORAGE_BACKEND=postgres in the environment
    When resolve_stack_mode --mongodb-cloud and export_storage_backend_for_stack run
    Then STORAGE_BACKEND is mongodb.
    """
    ### Given
    script = f"""
set -euo pipefail
source '{_LIB}'
resolve_stack_mode --mongodb-cloud
export_storage_backend_for_stack
printf 'backend=%s\\n' "$STORAGE_BACKEND"
"""
    env = _clean_env(STORAGE_BACKEND="postgres")

    ### When
    result = subprocess.run(
        ["bash", "-c", script],
        capture_output=True,
        text=True,
        cwd=_REPO,
        env=env,
        check=False,
    )

    ### Then
    assert result.returncode == 0, result.stderr
    assert _kv(result.stdout)["backend"] == "mongodb"


def test_ensure_postgres_cloud_rejects_project_ref_placeholder() -> None:
    """
    Scenario: Placeholder Supabase URI fails closed with a clear remediation.
    Slice: slice-38-cutover-adr-004

    Given --postgres-cloud and POSTGRES_CLOUD_URL containing <project-ref>
    When ensure_stack_mode_env runs
    Then it exits non-zero and names POSTGRES_CLOUD_URL / POSTGRES_LOCAL_URL.
    """
    ### Given
    placeholder = (
        "postgresql://postgres.<project-ref>:<password>"
        "@aws-0-<region>.pooler.supabase.com:5432/postgres"
    )
    script = f"""
set -euo pipefail
source '{_LIB}'
resolve_stack_mode --postgres-cloud
ensure_stack_mode_env
"""
    env = _clean_env(POSTGRES_CLOUD_URL=placeholder)

    ### When
    result = subprocess.run(
        ["bash", "-c", script],
        capture_output=True,
        text=True,
        cwd=_REPO,
        env=env,
        check=False,
    )

    ### Then
    assert result.returncode == 1
    assert "placeholder" in result.stderr.lower() or "<project-ref>" in result.stderr
    assert "POSTGRES_CLOUD_URL" in result.stderr or "POSTGRES_LOCAL_URL" in result.stderr


# Bash 3.2 (macOS /bin/bash) treats "${arr[@]}" on an empty array as unbound under
# `set -u`; Bash >=4.4 (CI) does not. Only the guarded form is portable.
_GUARDED_ARRAY_EXPANSION = re.compile(r'\$\{(\w+)\[@\]\+"\$\{\1\[@\]\}"\}')
_BARE_ARRAY_EXPANSION = re.compile(r'"\$\{\w+\[@\]\}"')


def _unguarded_array_expansions(source: str) -> list[str]:
    """Lines expanding "${arr[@]}" outside the ${arr[@]+"${arr[@]}"} guard."""
    return [
        f"{lineno}: {line.strip()}"
        for lineno, line in enumerate(source.splitlines(), start=1)
        if _BARE_ARRAY_EXPANSION.search(_GUARDED_ARRAY_EXPANSION.sub("", line))
    ]


def test_given_elasticsearch_local_when_storage_backend_unset_then_run_state_is_sqlite() -> None:
    """
    Scenario: Local Elasticsearch defaults to sqlite run state (ADR-008).
    Slice: 51

    Given --elasticsearch-local and no STORAGE_BACKEND,
    When the stack exports its backends,
    Then run state is sqlite (no extra service needed).
    """
    ### Given
    script = f"""
set -euo pipefail
source '{_LIB}'
resolve_stack_mode --elasticsearch-local
export_storage_backend_for_stack
printf 'storage=%s\\n' "$STORAGE_BACKEND"
printf 'vector=%s\\n' "$VECTOR_STORE_BACKEND"
printf 'atlas=%s\\n' "$LOCAL_ATLAS"
printf 'pg=%s\\n' "$LOCAL_POSTGRES"
"""

    ### When
    result = subprocess.run(
        ["bash", "-c", script],
        capture_output=True,
        text=True,
        cwd=_REPO,
        env=_clean_env(),
        check=False,
    )

    ### Then
    assert result.returncode == 0, result.stderr
    data = _kv(result.stdout)
    assert data["storage"] == "sqlite"
    assert data["vector"] == "elasticsearch"
    assert data["atlas"] == "0"
    assert data["pg"] == "0"


def test_given_elasticsearch_local_when_storage_backend_is_postgres_then_postgres_stays() -> None:
    """
    Scenario: An explicit Postgres run-state choice still pairs with Elasticsearch.
    Slice: 51

    Given STORAGE_BACKEND=postgres and --elasticsearch-local,
    When the stack exports its backends,
    Then run state stays postgres.
    """
    ### Given / When
    script = f"""
set -euo pipefail
source '{_LIB}'
resolve_stack_mode --elasticsearch-local
export_storage_backend_for_stack
printf 'storage=%s\\n' "$STORAGE_BACKEND"
printf 'pg=%s\\n' "$LOCAL_POSTGRES"
"""
    result = subprocess.run(
        ["bash", "-c", script],
        capture_output=True,
        text=True,
        cwd=_REPO,
        env=_clean_env(STORAGE_BACKEND="postgres"),
        check=False,
    )

    ### Then
    assert result.returncode == 0, result.stderr
    data = _kv(result.stdout)
    assert data["storage"] == "postgres"
    assert data["pg"] == "1"


def test_given_redis_local_when_storage_backend_unset_then_run_state_is_sqlite() -> None:
    """
    Scenario: Local Redis defaults to sqlite run state (ADR-008).
    Slice: 53

    Given --redis-local and no STORAGE_BACKEND,
    When the stack exports its backends,
    Then run state is sqlite (no extra service needed).
    """
    ### Given
    script = f"""
set -euo pipefail
source '{_LIB}'
resolve_stack_mode --redis-local
export_storage_backend_for_stack
printf 'storage=%s\\n' "$STORAGE_BACKEND"
printf 'vector=%s\\n' "$VECTOR_STORE_BACKEND"
printf 'atlas=%s\\n' "$LOCAL_ATLAS"
printf 'pg=%s\\n' "$LOCAL_POSTGRES"
"""

    ### When
    result = subprocess.run(
        ["bash", "-c", script],
        capture_output=True,
        text=True,
        cwd=_REPO,
        env=_clean_env(),
        check=False,
    )

    ### Then
    assert result.returncode == 0, result.stderr
    data = _kv(result.stdout)
    assert data["storage"] == "sqlite"
    assert data["vector"] == "redis"
    assert data["atlas"] == "0"
    assert data["pg"] == "0"


@pytest.mark.parametrize(
    "lib",
    sorted((_REPO / "scripts" / "lib").glob("*.sh")),
    ids=lambda p: p.name,
)
def test_sourced_libs_use_bash32_safe_array_expansion(lib: Path) -> None:
    """
    Scenario: Sourced shell libraries stay safe for `set -u` callers on Bash 3.2.
    Slice: fix/storage-mode-bash32-empty-array

    Given a library under scripts/lib/ that callers source with `set -euo pipefail`
    When its array expansions are inspected
    Then every "${arr[@]}" uses the ${arr[@]+"${arr[@]}"} guard, so an empty
    array cannot abort on macOS /bin/bash 3.2 even though CI runs Bash 5.
    """
    ### Given
    source = lib.read_text(encoding="utf-8")

    ### When
    offenders = _unguarded_array_expansions(source)

    ### Then
    assert offenders == [], f"{lib.name}: unguarded array expansion(s): {offenders}"
