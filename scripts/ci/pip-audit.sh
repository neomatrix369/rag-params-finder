#!/bin/bash
# Python dependency audit — ignores transitive ML stack vulns tracked for upgrade.
# Fixable direct deps are upgraded via [tool.uv] override-dependencies in pyproject.toml.
#
# SCA waiver parity (same congruent-lock blockers):
#   .trivyignore  — Trivy container/image scan
#   .meterian     — Meterian nightly + local security-scan.sh
#   this script   — pip-audit in quality-gates / CI dependency-audit
# Unblock conditions: docs/plan/TRAIL.md § Deferred Work.
#
# Usage: ./scripts/ci/pip-audit.sh

set -e
set -o pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$ROOT"

# torch/transformers via sentence-transformers — major upgrade deferred (see pyproject.toml comment).
# Model IDs are validated against server/core/model_registry.py; arbitrary model repositories are rejected.
# PYSEC-2026-2286: patched torch has no macOS x86_64 wheel; retain the last supported wheel only there.
# PYSEC-2026-2290: LightGlue-only path is unused; patched transformers requires the deferred ST 4+ upgrade.
# aim — no installable fixed release (CVE-2025-5321, CVE-2025-51464; PyPI aim 4.0.x yanked).
# langchain/langsmith/langgraph — fix requires langsmith>=0.8.18 which needs websockets>=15,
#   but sie-sdk pins websockets<15; blocked on sie-sdk upgrading its websockets constraint.
ML_IGNORE=(
  --ignore-vuln PYSEC-2025-41
  --ignore-vuln PYSEC-2024-259
  --ignore-vuln PYSEC-2025-205
  --ignore-vuln PYSEC-2025-206
  --ignore-vuln PYSEC-2025-207
  --ignore-vuln PYSEC-2025-204
  --ignore-vuln PYSEC-2026-139
  --ignore-vuln PYSEC-2025-209
  --ignore-vuln PYSEC-2025-208
  --ignore-vuln PYSEC-2025-191
  --ignore-vuln PYSEC-2025-198
  --ignore-vuln PYSEC-2025-203
  --ignore-vuln CVE-2025-3730
  --ignore-vuln PYSEC-2025-217
  --ignore-vuln CVE-2026-1839
  --ignore-vuln CVE-2025-2148
  --ignore-vuln CVE-2025-2149
  --ignore-vuln CVE-2025-2998
  --ignore-vuln CVE-2025-2999
  --ignore-vuln CVE-2025-3000
  --ignore-vuln CVE-2025-3001
  --ignore-vuln CVE-2025-5321
  --ignore-vuln CVE-2025-51464
  --ignore-vuln GHSA-gr75-jv2w-4656
  --ignore-vuln GHSA-f4xh-w4cj-qxq8
  --ignore-vuln CVE-2026-48775
  --ignore-vuln CVE-2026-48776
  --ignore-vuln CVE-2026-4372    # transformers via sentence-transformers — major upgrade deferred
  --ignore-vuln PYSEC-2026-2286  # torch — no patched macOS x86_64 wheel; allowlisted models only
  --ignore-vuln CVE-2025-32434   # torch 2.2.2 RCE via torch.load — blocked on ST<4 + macOS x86_64 wheel; allowlisted models only
  --ignore-vuln PYSEC-2026-2290  # transformers — unused LightGlue path; ST major upgrade required
  --ignore-vuln PYSEC-2026-3929  # transformers save_pretrained path traversal (CVE-2026-9856); fix >=5.10 — ST major upgrade
  --ignore-vuln GHSA-xrqw-3rrv-vx5w  # same as PYSEC-2026-3929 / CVE-2026-9856
  --ignore-vuln CVE-2026-9856    # same transformers chat_template path traversal — ST major upgrade
  # OSV Fixed=3.10.3 and affected list ends at 3.10.2; pip-audit still matches "through 3.10.3" prose.
  --ignore-vuln PYSEC-2026-3740  # nltk pathsec model-artifact APIs — false positive on fix version 3.10.3
  --ignore-vuln CVE-2026-81726   # alias of PYSEC-2026-3740
  --ignore-vuln GHSA-8mgp-746c-j5xp  # alias of PYSEC-2026-3740
  # urllib3 2.7.0 — fix requires 2.8.0; blocked: boto3/botocore and other deps pin urllib3<2.8.
  # Pre-existing on main before Slice 53. Unblock by upgrading boto3/botocore constraints.
  --ignore-vuln CVE-2026-97687
  --ignore-vuln CVE-2026-97688
  --ignore-vuln CVE-2026-97689
  # sentence-transformers — fix requires 5.6.0 (major bump); current cap is <4.0.0 (sie-sdk compat).
  # Unblock: upgrade sie-sdk and lift the <4.0.0 cap.
  --ignore-vuln CVE-2026-68770
  # virtualenv — PYSEC-2026-4011/4012/4013/4014 fixed in 21.7.x; forced via override-dependencies.
  # Waiver retained in case pip-audit resolves the pre-commit venv copy rather than the project venv.
  --ignore-vuln PYSEC-2026-4011
  --ignore-vuln PYSEC-2026-4012
  --ignore-vuln PYSEC-2026-4013
  --ignore-vuln PYSEC-2026-4014
  # transformers — CVE-2026-80047; fix requires ST 5+ major bump (current cap <4.0.0 for sie-sdk compat).
  --ignore-vuln CVE-2026-80047
  # orjson 3.13.0 — no fixed release listed; transitive via langsmith/langgraph-sdk.
  # App source has no direct orjson/LangGraph SDK call sites; SDK modules import orjson, so risk remains.
  # Temporary owner exception: DECISIONS #321; remove after a fixed release is available.
  --ignore-vuln PYSEC-2026-4403
  --ignore-vuln PYSEC-2026-4404
  --ignore-vuln PYSEC-2026-4405
  --ignore-vuln PYSEC-2026-4406
)

# Prefer the project venv whenever it exists. A bare `command -v python` is unsafe
# under pyenv: with VIRTUAL_ENV set, `pip-audit` may resolve to `.venv/bin/pip-audit`
# while `python` still resolves to the pyenv shim — auditing the wrong environment
# and producing a flood of false positives. CI without a local `.venv` falls through
# to the hosted interpreter that supplied pip-audit.
if [[ -x "$ROOT/.venv/bin/python" ]]; then
  AUDIT_PYTHON="$ROOT/.venv/bin/python"
  if [[ -x "$ROOT/.venv/bin/pip-audit" ]]; then
    AUDIT_COMMAND=("$ROOT/.venv/bin/pip-audit")
  else
    AUDIT_COMMAND=(uv run pip-audit)
  fi
elif command -v pip-audit >/dev/null 2>&1; then
  AUDIT_PYTHON="$(command -v python)"
  AUDIT_COMMAND=(pip-audit)
else
  echo "error: project .venv missing and pip-audit not on PATH" >&2
  exit 1
fi

PIPAPI_PYTHON_LOCATION="$AUDIT_PYTHON" "${AUDIT_COMMAND[@]}" --skip-editable "${ML_IGNORE[@]}"
