"""Tests for the grading report. The rows are stand-ins, not student work."""

from pathlib import Path

from scripts.ci_progress_report import render, summarize
from scripts.ci_run_subject import (
    FAIL,
    PASS,
    UNRESOLVED,
    classify,
    count_results,
    grade_exercise,
    main,
    parse_junit,
    short_detail,
)


def test_summary_keeps_the_three_statuses():
    records = [
        {"status": PASS},
        {"status": UNRESOLVED},
        {"status": FAIL},
        {"status": None, "infrastructure_error": True},
    ]
    summary = summarize(records)
    assert summary == {
        "total": 4,
        "passed": 1,
        "failed": 1,
        "unresolved": 1,
        "infrastructure_errors": 1,
        "percent": None,
    }
    complete = summarize([{"status": PASS}, {"status": UNRESOLVED}, {"status": FAIL}])
    assert complete["percent"] == 33.33
    assert complete["infrastructure_errors"] == 0


def test_report_uses_the_three_student_labels():
    records = [
        {
            "status": PASS,
            "subject_title": "Variables",
            "exercise_title": "Sample",
            "exercise_number": "01",
            "exercise_slug": "01-sample",
            "path": "practices/01-python-basics/01-variables/exercises/01-sample",
            "tests_passed": 1,
            "tests_failed": 0,
            "detail": "",
        },
        {
            "status": UNRESOLVED,
            "subject_title": "Variables",
            "exercise_title": "Starter",
            "exercise_number": "02",
            "exercise_slug": "02-starter",
            "path": "practices/01-python-basics/01-variables/exercises/02-starter",
            "tests_passed": 1,
            "tests_failed": 1,
            "detail": "The exercise is not finished.",
        },
        {
            "status": None,
            "infrastructure_error": True,
            "subject_title": "Variables",
            "exercise_title": "Broken",
            "exercise_number": "03",
            "exercise_slug": "03-broken",
            "path": "practices/01-python-basics/01-variables/exercises/03-broken",
            "tests_passed": 0,
            "tests_failed": 0,
            "detail": "Test results could not be read.",
        },
    ]
    report = render(records, ranks={})
    assert "Total exercises: 3" in report
    assert "Passed exercises: 1" in report
    assert "Failed exercises: 0" in report
    assert "Unresolved exercises: 1" in report
    assert "Completion: unavailable" in report
    assert "33.33%" not in report
    assert "Infrastructure errors: 1" in report
    assert "not a student status" in report
    assert "| Sample | Pass | 1 | 0 |  |" in report
    assert "| Starter | Unresolved | 1 | 1 | The exercise is not finished. |" in report
    assert "| Broken | Infrastructure error | 0 | 0 | Test results could not be read. |" in report
    assert "Practice complete" not in report
    assert "Needs another try" not in report
    assert "Concept understood" not in report


def _grade(tmp_path: Path, source: str) -> dict:
    folder = tmp_path / "exercise"
    folder.mkdir()
    (folder / "test_exercise.py").write_text(source, encoding="utf-8")
    return grade_exercise(folder, cwd=tmp_path)


def test_all_tests_passed(tmp_path):
    row = _grade(
        tmp_path,
        "def test_one():\n    assert 1 == 1\n\ndef test_two():\n    assert 2 == 2\n",
    )
    assert row["status"] == PASS
    assert row["infrastructure_error"] is False
    assert row["tests_passed"] == 2
    assert row["tests_failed"] == 0
    assert classify(
        [{"outcome": "passed", "message": ""}, {"outcome": "passed", "message": ""}],
        0,
    ) == PASS


def test_only_unfinished_starter_failures(tmp_path):
    row = _grade(
        tmp_path,
        "\n".join(
            [
                "class ExerciseNotFinished(AssertionError):",
                "    pass",
                "",
                "def test_starter():",
                "    raise ExerciseNotFinished(",
                "        'The exercise is not finished. Write your program inside main().'",
                "    )",
                "",
                "def test_explanation():",
                "    raise AssertionError('The explanation is not written yet.')",
                "",
            ]
        ),
    )
    assert "not finished" in row["output"].lower()
    assert row["status"] == UNRESOLVED
    assert row["infrastructure_error"] is False
    assert row["tests_passed"] == 0
    assert row["tests_failed"] == 2
    assert row["detail"] == (
        "The exercise is not finished. Write your program inside main(). "
        "The explanation is not written yet."
    )
    assert classify(
        [
            {
                "outcome": "failed",
                "message": (
                    "tests.support.ProgramError: The exercise is not finished. "
                    "Write your program inside main()."
                ),
            }
        ],
        1,
    ) == UNRESOLVED


def test_only_incorrect_code_failures(tmp_path):
    row = _grade(
        tmp_path,
        "\n".join(
            [
                "def test_output():",
                "    raise AssertionError('The printed output does not match.')",
                "",
            ]
        ),
    )
    assert "not finished" not in row["output"].lower()
    assert row["status"] == FAIL
    assert row["infrastructure_error"] is False
    assert row["tests_passed"] == 0
    assert row["tests_failed"] == 1
    assert row["detail"] == "The printed output does not match."
    assert classify(
        [
            {
                "outcome": "failed",
                "message": "tests.support.OutputMismatch: The printed output does not match. The exercise is not finished.",
            }
        ],
        1,
    ) == FAIL
    assert classify(
        [
            {
                "outcome": "failed",
                "message": "tests.support.ProgramError: The program stopped with an error.",
            }
        ],
        1,
    ) == FAIL


def test_unrelated_assertion_containing_not_finished_is_fail(tmp_path):
    row = _grade(
        tmp_path,
        "\n".join(
            [
                "def test_comment():",
                "    raise AssertionError(",
                "        'The comment says not finished, but the printed line is wrong.'",
                "    )",
                "",
            ]
        ),
    )
    assert "not finished" in row["output"].lower()
    assert row["status"] == FAIL
    assert row["infrastructure_error"] is False
    assert classify(
        [
            {
                "outcome": "failed",
                "message": (
                    "AssertionError: The comment says not finished, "
                    "but the printed line is wrong."
                ),
            }
        ],
        1,
    ) == FAIL


def test_skipped_required_test_is_infrastructure(tmp_path):
    assert classify(
        [
            {"outcome": "passed", "message": ""},
            {"outcome": "skipped", "message": "required check is off"},
        ],
        0,
    ) is None
    row = _grade(
        tmp_path,
        "\n".join(
            [
                "import pytest",
                "",
                "def test_one():",
                "    assert 1 == 1",
                "",
                "@pytest.mark.skip(reason='required check is off')",
                "def test_two():",
                "    assert 1 == 1",
                "",
            ]
        ),
    )
    assert row["status"] is None
    assert row["infrastructure_error"] is True
    assert row["status"] not in {UNRESOLVED, PASS, FAIL}
    assert row["detail"] == "A required test was skipped."


def test_mixed_unfinished_and_incorrect_failures(tmp_path):
    row = _grade(
        tmp_path,
        "\n".join(
            [
                "class ExerciseNotFinished(AssertionError):",
                "    pass",
                "",
                "def test_starter():",
                "    raise ExerciseNotFinished(",
                "        'The exercise is not finished. Write your program inside main().'",
                "    )",
                "",
                "def test_output():",
                "    raise AssertionError('The printed output does not match.')",
                "",
            ]
        ),
    )
    assert "not finished" in row["output"].lower()
    assert row["status"] == FAIL
    assert row["infrastructure_error"] is False
    assert row["tests_passed"] == 0
    assert row["tests_failed"] == 2
    assert "The exercise is not finished. Write your program inside main()." in row["detail"]
    assert "The printed output does not match." in row["detail"]
    report = render(
        [
            {
                "status": row["status"],
                "subject_title": "Variables",
                "exercise_title": "Mixed",
                "exercise_number": "03",
                "exercise_slug": "03-mixed",
                "path": "practices/01-python-basics/01-variables/exercises/03-mixed",
                "tests_passed": row["tests_passed"],
                "tests_failed": row["tests_failed"],
                "detail": "The exercise is not finished. The printed output does not match.",
            }
        ],
        ranks={},
    )
    assert "| Mixed | Fail | 0 | 2 |" in report
    assert "| Mixed | Unresolved |" not in report
    assert classify(
        [
            {
                "outcome": "failed",
                "message": "tests.support.ExerciseNotFinished: The exercise is not finished.",
            },
            {
                "outcome": "failed",
                "message": "tests.support.OutputMismatch: The printed output does not match.",
            },
        ],
        1,
    ) == FAIL


def test_collection_error_is_infrastructure(tmp_path):
    row = _grade(
        tmp_path,
        "\n".join(
            [
                "def test_broken():",
                "    assert 'The exercise is not finished. Write your program inside main().' (",
                "",
            ]
        ),
    )
    assert "not finished" in row["output"].lower()
    assert row["status"] is None
    assert row["infrastructure_error"] is True
    assert row["status"] not in {UNRESOLVED, PASS, FAIL}
    assert classify(
        [
            {
                "outcome": "error",
                "message": "collection failure\nThe exercise is not finished. Write your program inside main().",
            }
        ],
        2,
    ) is None


def test_missing_or_malformed_results_are_infrastructure(tmp_path, monkeypatch):
    missing = tmp_path / "missing.xml"
    malformed = tmp_path / "malformed.xml"
    malformed.write_text(
        "The exercise is not finished. Write your program inside main(). <not-xml",
        encoding="utf-8",
    )
    empty = tmp_path / "empty.xml"
    empty.write_text("", encoding="utf-8")
    assert parse_junit(missing) is None
    assert parse_junit(malformed) is None
    assert parse_junit(empty) is None
    assert classify(None, 0) is None
    assert classify(None, 1) is None
    assert classify([], 0) is None
    assert count_results(None) == (0, 0)
    row = grade_exercise(tmp_path / "no-such-exercise", cwd=tmp_path)
    assert row["status"] is None
    assert row["infrastructure_error"] is True
    assert row["detail"] == "Test results could not be read."
    assert row["tests_passed"] == 0
    assert row["tests_failed"] == 0
    monkeypatch.delenv("CI_SUBJECT_PATH", raising=False)
    assert main() == 2
    monkeypatch.setenv("CI_SUBJECT_PATH", str(tmp_path / "missing-subject"))
    assert main() == 2


def test_count_and_detail_from_pytest_text():
    output = "\n".join(
        [
            "F                                                                    [100%]",
            "E   AssertionError: The printed output does not match.",
            "Checked: the printed line",
            "1 failed in 0.02s",
        ]
    )
    assert count_results(
        [
            {"outcome": "failed", "message": "The printed output does not match."},
        ]
    ) == (0, 1)
    detail = short_detail(output)
    assert detail.startswith("The printed output does not match.")
    assert "Checked: the printed line" in detail
    assert "AssertionError" not in detail
    noted = short_detail(
        "E   tests.support.ExerciseNotFinished: Checked: the printed lines\n"
        "    The exercise is not finished.\n"
    )
    assert noted.startswith("Checked: the printed lines")
    assert "ExerciseNotFinished" not in noted
