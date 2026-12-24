from pathlib import Path

from tests.exam_support import expect_exam_answers_started, expect_exam_return

EXERCISE = Path(__file__).resolve().parent


def test_all_falling():
    expect_exam_return(EXERCISE, "all_falling", ([21, 31, 12],), False, timeout=2)
    expect_exam_return(EXERCISE, "all_falling", ([21, 31, 10],), True, timeout=2)
    expect_exam_return(EXERCISE, "all_falling", ([],), True, timeout=2)
    expect_exam_return(EXERCISE, "all_falling", ([9],), False, timeout=2)
    expect_exam_return(EXERCISE, "all_falling", ([9521, 874],), True, timeout=2)
    expect_exam_return(EXERCISE, "all_falling", ([9521, 9551],), False, timeout=2)


def test_written_answers_are_started():
    expect_exam_answers_started(EXERCISE / "answer.md")
