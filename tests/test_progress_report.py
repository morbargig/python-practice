"""Tests for the grading report. The rows are stand-ins, not student work."""

from pathlib import Path

from scripts.ci_progress_report import render, summarize
from scripts.ci_run_subject import classify, count_results, grade_exercise, parse_junit, short_detail


def test_summary_keeps_the_three_statuses():
    records = [
        {"status": "pass"},
        {"status": "not_started"},
        {"status": "fail"},
    ]
    summary = summarize(records)
    assert summary == {
        "passed": 1,
        "not_started": 1,
        "failed": 1,
        "total": 3,
        "percent": 33.33,
    }


def test_report_does_not_call_a_pass_mastery():
    records = [
        {
            "status": "pass",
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
            "status": "not_started",
            "subject_title": "Variables",
            "exercise_title": "Starter",
            "exercise_number": "02",
            "exercise_slug": "02-starter",
            "path": "practices/01-python-basics/01-variables/exercises/02-starter",
            "tests_passed": 1,
            "tests_failed": 1,
            "detail": "The exercise is not finished.",
        },
    ]
    report = render(records, ranks={})
    assert "Practice complete" in report
    assert "Not started" in report
    assert "does not mean the concept is understood" in report
    assert "Concept understood" in report
    assert "| Sample | Practice complete | 1 | 0 |  |" in report
    assert "| Starter | Not started | 1 | 1 | The exercise is not finished. |" in report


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
    assert row["status"] == "pass"
    assert row["tests_passed"] == 2
    assert row["tests_failed"] == 0
    assert classify(
        [{"outcome": "passed", "message": ""}, {"outcome": "passed", "message": ""}],
        0,
    ) == "pass"


def test_only_unfinished_starter_failures(tmp_path):
    row = _grade(
        tmp_path,
        "\n".join(
            [
                "def test_starter():",
                "    raise AssertionError(",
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
    assert row["status"] == "not_started"
    assert row["tests_passed"] == 0
    assert row["tests_failed"] == 2
    assert row["detail"] == (
        "The exercise is not finished. Write your program inside main(). "
        "The explanation is not written yet."
    )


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
    assert row["status"] == "fail"
    assert row["tests_passed"] == 0
    assert row["tests_failed"] == 1
    assert row["detail"] == "The printed output does not match."


def test_mixed_unfinished_and_incorrect_failures(tmp_path):
    row = _grade(
        tmp_path,
        "\n".join(
            [
                "def test_starter():",
                "    raise AssertionError(",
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
    assert row["status"] == "fail"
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
    assert "| Mixed | Needs another try | 0 | 2 |" in report
    assert "| Mixed | Not started |" not in report


def test_collection_error_stays_failed(tmp_path):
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
    assert row["status"] == "fail"
    assert row["tests_failed"] == 1
    assert classify(
        [
            {
                "outcome": "error",
                "message": "collection failure\nThe exercise is not finished. Write your program inside main().",
            }
        ],
        2,
    ) == "fail"


def test_missing_or_malformed_results_stay_failed(tmp_path):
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
    assert classify(None, 0) == "fail"
    assert classify(None, 1) == "fail"
    assert count_results(None) == (0, 0)
    row = grade_exercise(tmp_path / "no-such-exercise", cwd=tmp_path)
    assert row["status"] == "fail"
    assert row["detail"] == "Test results could not be read."
    assert row["tests_passed"] == 0
    assert row["tests_failed"] == 0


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
