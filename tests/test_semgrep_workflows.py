"""Regression checks for the Semgrep workflow security scan (#514)."""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

pytestmark = pytest.mark.unit

WORKFLOW = (
    Path(__file__).resolve().parents[1]
    / ".github"
    / "workflows"
    / "semgrep-workflows.yml"
)


def _load_workflow() -> dict[str, object]:
    data = yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))
    assert isinstance(data, dict)
    return data


def test_semgrep_workflow_uses_read_only_permissions_and_artifact_upload() -> None:
    """Workflow must stay read-only, never push to main, and upload SARIF."""
    workflow = _load_workflow()
    assert workflow.get("permissions") == {"contents": "read"}

    jobs = workflow["jobs"]
    assert isinstance(jobs, dict)
    job = jobs["scan-workflows"]
    assert isinstance(job, dict)
    assert job.get("permissions") == {"contents": "read"}

    steps = job["steps"]
    assert isinstance(steps, list)
    upload_steps = [
        s
        for s in steps
        if str(s.get("uses", "")).startswith("actions/upload-artifact@")
    ]
    assert len(upload_steps) == 1
    assert upload_steps[0]["with"]["path"] == "semgrep.sarif"

    run_scripts = "\n".join(str(s.get("run", "")) for s in steps)
    assert "git push" not in run_scripts


def test_semgrep_workflow_pins_python_312_before_running_semgrep() -> None:
    """Pin Python 3.12 so semgrep==1.102.0 avoids Python 3.14 protobuf TypeError."""
    workflow = _load_workflow()
    jobs = workflow["jobs"]
    assert isinstance(jobs, dict)
    steps = jobs["scan-workflows"]["steps"]
    assert isinstance(steps, list)

    setup_idx = next(
        (
            i
            for i, s in enumerate(steps)
            if str(s.get("uses", "")).startswith("actions/setup-python@")
        ),
        None,
    )
    semgrep_idx = next(
        (
            i
            for i, s in enumerate(steps)
            if s.get("name") == "Run Semgrep against workflow files"
        ),
        None,
    )
    assert setup_idx is not None, "Expected actions/setup-python step"
    assert semgrep_idx is not None, "Expected Semgrep run step"
    assert setup_idx < semgrep_idx
    assert steps[setup_idx]["with"]["python-version"] == "3.12"
