"""Find the quiz folder for the editor launch option."""

from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HELPER = ROOT / ".vscode" / "run_closest_quiz.py"


def load_helper():
    spec = importlib.util.spec_from_file_location("run_closest_quiz", HELPER)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def test_open_exercise_finds_quiz_folder():
    helper = load_helper()
    start = ROOT / "exams" / "recursion-exam-01" / "questions" / "q01" / "exercise.py"
    folder = helper.closest_quiz_folder(start)
    assert folder == start.parent


def test_open_quiz_json_finds_quiz_folder():
    helper = load_helper()
    start = ROOT / "exams" / "recursion-exam-01" / "questions" / "q01" / "quiz.json"
    folder = helper.closest_quiz_folder(start)
    assert folder == start.parent


def test_exam_readme_is_not_a_quiz_folder():
    helper = load_helper()
    start = ROOT / "exams" / "recursion-exam-01" / "README.md"
    assert helper.closest_quiz_folder(start) is None


def test_practice_quiz_folder():
    helper = load_helper()
    start = (
        ROOT
        / "practices"
        / "01-python-basics"
        / "01-variables"
        / "exercises"
        / "07-explain-a-clear-name"
        / "README.md"
    )
    folder = helper.closest_quiz_folder(start)
    assert folder == start.parent
