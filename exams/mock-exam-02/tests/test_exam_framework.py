"""Framework checks for Mock Exam 02.

Stand-in programs in this file are not student solutions.
They exist only to test the exam helpers and scoring rules.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
EXAM = ROOT / "exams" / "mock-exam-02"
sys.path.insert(0, str(EXAM / "scripts"))
sys.path.insert(0, str(ROOT / "scripts"))

from ci_run_subject import classify, collect_results  # noqa: E402
from exam_lib import (  # noqa: E402
    load_exam,
    score_question,
    validate_exam_metadata,
    validate_selection,
)
from grade_exam import grade_selected  # noqa: E402
from tests.exam_support import (  # noqa: E402
    expect_construct_attrs,
    expect_exam_main,
    expect_exam_mutate,
    expect_exam_return,
    expect_method_return,
    passenger,
    passenger_record,
)
from tests.support import (  # noqa: E402
    ExerciseNotFinished,
    MissingFunction,
    OutputMismatch,
    ProgramTimeout,
    ReturnedValueMismatch,
)


def write_exercise(folder: Path, source: str) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "exercise.py").write_text(source, encoding="utf-8")
    return folder


def test_exam_metadata_is_valid():
    exam = load_exam()
    assert validate_exam_metadata(exam) == []
    assert exam["official"] is False
    assert exam["durationMinutes"] == 270
    assert exam["totalPoints"] == 100


def test_selection_rules():
    exam = load_exam()
    good = {"partA": [1, 2, 4], "partB": [5, 7], "partC": [8, 10]}
    assert validate_selection(exam, good) == []
    bad = {"partA": [1, 2], "partB": [5, 7], "partC": [8, 10]}
    assert validate_selection(exam, bad)
    too_many = {"partA": [1, 2, 3, 4], "partB": [5, 6], "partC": [8, 9]}
    assert validate_selection(exam, too_many)


def test_correct_stand_in_passes(tmp_path):
    folder = write_exercise(
        tmp_path,
        "def digit_span(number):\n    return 3\n",
    )
    expect_exam_return(folder, "digit_span", (452,), 3)


def test_wrong_stand_in_fails(tmp_path):
    folder = write_exercise(
        tmp_path,
        "def digit_span(number):\n    return 0\n",
    )
    with pytest.raises(ReturnedValueMismatch):
        expect_exam_return(folder, "digit_span", (452,), 3)


def test_unfinished_stand_in_is_unresolved(tmp_path):
    folder = write_exercise(
        tmp_path,
        "def digit_span(number):\n    raise NotImplementedError\n",
    )
    with pytest.raises(ExerciseNotFinished):
        expect_exam_return(folder, "digit_span", (452,), 3)


def test_missing_function_is_reported(tmp_path):
    folder = write_exercise(tmp_path, "def other():\n    return 1\n")
    with pytest.raises(MissingFunction) as caught:
        expect_exam_return(folder, "digit_span", (452,), 3)
    assert "digit_span" in str(caught.value)


def test_wrong_return_type_fails(tmp_path):
    folder = write_exercise(
        tmp_path,
        "def digit_span(number):\n    return '3'\n",
    )
    with pytest.raises(ReturnedValueMismatch) as caught:
        expect_exam_return(folder, "digit_span", (452,), 3)
    assert "str" in str(caught.value)


def test_incorrect_printed_output_fails(tmp_path):
    folder = write_exercise(
        tmp_path,
        "def main():\n    print(9)\n",
    )
    with pytest.raises(OutputMismatch):
        expect_exam_main(folder, "", "2\n")


def test_class_state_is_checked(tmp_path):
    folder = write_exercise(
        tmp_path,
        "class Lesson:\n"
        "    def __init__(self, student, minutes, level):\n"
        "        self.student = student\n"
        "        self.minutes = 30\n"
        "        self.level = level\n",
    )
    expect_construct_attrs(
        folder,
        "Lesson",
        ("Dana", 0, "I"),
        {"student": "Dana", "minutes": 30, "level": "I"},
    )
    with pytest.raises(ReturnedValueMismatch):
        expect_construct_attrs(
            folder,
            "Lesson",
            ("Dana", 45, "A"),
            {"student": "Dana", "minutes": 45, "level": "A"},
        )


def test_matrix_boundaries_are_checked(tmp_path):
    folder = write_exercise(
        tmp_path,
        "def fill_framed(matrix, low, high):\n"
        "    for row in range(len(matrix)):\n"
        "        for col in range(len(matrix[0])):\n"
        "            matrix[row][col] = high\n",
    )
    filled = expect_exam_mutate(folder, "fill_framed", ([[0, 0, 0], [0, 0, 0], [0, 0, 0]], 2, 7))
    assert filled[0][0] == 7
    assert filled[1][1] == 7


def test_recursive_timeout(tmp_path):
    folder = write_exercise(
        tmp_path,
        "def all_step(values):\n"
        "    total = 0\n"
        "    while True:\n"
        "        total += 1\n"
        "        if total < 0:\n"
        "            return all_step(values)\n"
        "    return True\n",
    )
    with pytest.raises(ProgramTimeout):
        expect_exam_return(folder, "all_step", ([34],), True, timeout=1)


def test_unselected_questions_do_not_affect_score():
    selection = {"partA": [1, 2, 4], "partB": [5, 6], "partC": [8, 9]}
    report = grade_selected(
        EXAM,
        selection,
        {"grades": {}},
    )
    numbers = [row["number"] for row in report["questions"]]
    assert numbers == [1, 2, 4, 5, 6, 8, 9]
    assert 3 not in numbers
    assert 10 not in numbers
    assert report["maxPoints"] == 100
    assert report["finalGrade"] is None
    assert report["manualReviewPending"] is True
    assert report["examId"] == "mock-exam-02"


def test_selected_maximum_is_100():
    exam = load_exam()
    selection = {"partA": [1, 3, 4], "partB": [6, 7], "partC": [8, 10]}
    assert validate_selection(exam, selection) == []
    total = 12 * 3 + 15 * 2 + 17 * 2
    assert total == 100


def test_missing_manual_grades_keep_final_incomplete():
    exam = load_exam()
    question = exam["questions"][2]
    scored = score_question(question, "PASS", {"test_written_answers_are_started": "passed"}, {"grades": {}})
    assert scored["manualPending"] is True
    assert scored["awarded"] is None


def test_manual_points_cannot_exceed_available():
    exam = load_exam()
    question = exam["questions"][2]
    scored = score_question(
        question,
        "PASS",
        {"test_written_answers_are_started": "passed"},
        {"grades": {"q03": {"a": 99, "b": 3, "c": 3}}},
    )
    assert scored["awarded"] == 12


def test_broken_infrastructure_is_not_a_student_status(tmp_path, monkeypatch):
    folder = write_exercise(tmp_path, "def digit_span(number):\n    return 3\n")
    monkeypatch.setattr("tests.exam_support.INSPECTOR", tmp_path / "missing-inspector.py")
    from tests.support import InfrastructureError

    with pytest.raises(InfrastructureError):
        expect_exam_return(folder, "digit_span", (452,), 3)


def test_mixed_failures_are_fail_not_unresolved(tmp_path):
    folder = tmp_path / "mixed"
    folder.mkdir()
    (folder / "exercise.py").write_text(
        "def digit_span(number):\n    raise NotImplementedError\n",
        encoding="utf-8",
    )
    (folder / "test_exercise.py").write_text(
        "from pathlib import Path\n"
        "from tests.exam_support import expect_exam_return\n"
        "EXERCISE = Path(__file__).resolve().parent\n"
        "def test_one():\n"
        "    expect_exam_return(EXERCISE, 'digit_span', (452,), 3)\n"
        "def test_two():\n"
        "    assert False\n",
        encoding="utf-8",
    )
    cases, returncode, _captured = collect_results(folder, cwd=ROOT)
    assert classify(cases, returncode) == "FAIL"


PASSENGER_AND_CABIN = '''
class Passenger:
    def __init__(self, full_name, ticket):
        self.full_name = full_name
        self.ticket = ticket


class Cabin:
    def __init__(self, code, capacity):
        self.code = code
        self.capacity = capacity
        self.passengers = []
'''


def test_add_passenger_that_only_returns_true_fails(tmp_path):
    folder = write_exercise(
        tmp_path,
        PASSENGER_AND_CABIN
        + "    def add_passenger(self, passenger):\n"
        + "        return True\n",
    )
    with pytest.raises(ReturnedValueMismatch):
        expect_method_return(
            folder,
            "Cabin",
            ("C2", 2),
            "add_passenger",
            (passenger("Noa", "S"),),
            True,
            expected_attrs={"passengers": [passenger_record("Noa", "S")]},
        )


def test_add_passenger_that_stores_a_rejected_passenger_fails(tmp_path):
    folder = write_exercise(
        tmp_path,
        PASSENGER_AND_CABIN
        + "    def add_passenger(self, passenger):\n"
        + "        self.passengers.append(passenger)\n"
        + "        return False\n",
    )
    with pytest.raises(ReturnedValueMismatch):
        expect_method_return(
            folder,
            "Cabin",
            ("C2", 1),
            "add_passenger",
            (passenger("Noa", "Z"),),
            False,
            expected_attrs={"passengers": []},
        )


def test_q10_starter_does_not_print_written_trace_results():
    source = (EXAM / "questions" / "q10" / "exercise.py").read_text(encoding="utf-8")
    assert "is_step(2321)" not in source
    assert "first_step([14, 45, 23, 8])" not in source
    tests = (EXAM / "questions" / "q10" / "test_exercise.py").read_text(encoding="utf-8")
    assert "2321" not in tests
    assert "2324" not in tests


def test_q08_public_tests_do_not_publish_a_framed_checker():
    text = (EXAM / "questions" / "q08" / "test_exercise.py").read_text(encoding="utf-8")
    assert "def _framed" not in text
    assert "def _is_boundary" not in text


def test_documentation_links_exist():
    english = (EXAM / "README.md").read_text(encoding="utf-8")
    hebrew = (EXAM / "README.he.md").read_text(encoding="utf-8")
    assert "README.he.md" in english
    assert "README.md" in hebrew
    assert "270" in english and "270" in hebrew
    assert "100" in english and "100" in hebrew
    for number in range(1, 11):
        folder = EXAM / "questions" / f"q{number:02d}"
        assert (folder / "README.md").is_file()
        assert (folder / "README.he.md").is_file()
        assert (folder / "exercise.py").is_file()
        assert (folder / "test_exercise.py").is_file()


def test_reports_stay_separate_from_exam_01():
    source = (EXAM / "scripts" / "grade_exam.py").read_text(encoding="utf-8")
    assert "mock-exam-02-report.md" in source
    assert "mock-exam-01-report.md" not in source


def test_source_pdf_is_not_in_the_repository():
    pdfs = list(ROOT.rglob("*.pdf"))
    names = [path.name.lower() for path in pdfs if ".venv" not in path.parts]
    assert "mahat-97103-2026-summer-a-questions.pdf" not in names
