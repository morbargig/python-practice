"""Tests for the grading report. The rows are stand-ins, not student work."""

from scripts.ci_progress_report import render, summarize
from scripts.ci_run_subject import classify, count_tests, short_detail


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


def test_classify_keeps_a_wrong_program_failed():
    assert classify("1 failed in 0.01s\nThe printed output does not match.", 1) == "fail"
    assert classify("The exercise is not finished. Write your program inside main().", 1) == "not_started"
    assert classify("The explanation is not written yet.", 1) == "not_started"
    assert classify("2 passed in 0.01s", 0) == "pass"


def test_count_and_detail_from_pytest_text():
    output = "\n".join(
        [
            "F                                                                    [100%]",
            "E   AssertionError: The printed output does not match.",
            "Checked: the printed line",
            "1 failed in 0.02s",
        ]
    )
    assert count_tests(output) == (0, 1)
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
