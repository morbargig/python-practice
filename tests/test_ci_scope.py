"""The teaching branch stays valid while starters are unfinished."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _workflow(name):
    return (ROOT / ".github" / "workflows" / name).read_text(encoding="utf-8")


def test_integrity_workflow_runs_for_the_teaching_branch():
    text = _workflow("validate.yml")
    assert "name: Repository integrity" in text
    assert "pull_request:" in text
    assert "python -m pytest tests -q" in text
    assert "validate_repo.py" in text
    assert "check_unfinished_starters.py" in text


def test_grading_workflow_does_not_run_on_every_branch():
    text = _workflow("exercise-tests.yml")
    assert "name: Grade submissions" in text
    assert "student/answers" in text
    assert "workflow_dispatch:" in text
    assert 'branches: ["**"]' not in text
    assert "does not run on the teaching branch" in text
