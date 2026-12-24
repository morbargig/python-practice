from pathlib import Path

from tests.exam_support import expect_exam_answers_started, expect_exam_return

EXERCISE = Path(__file__).resolve().parent


def test_all_step():
    expect_exam_return(EXERCISE, "all_step", ([34, 45],), True, timeout=2)
    expect_exam_return(EXERCISE, "all_step", ([34, 44],), False, timeout=2)
    expect_exam_return(EXERCISE, "all_step", ([],), True, timeout=2)
    expect_exam_return(EXERCISE, "all_step", ([7],), False, timeout=2)
    expect_exam_return(EXERCISE, "all_step", ([56, 67],), True, timeout=2)
    expect_exam_return(EXERCISE, "all_step", ([56, 65],), True, timeout=2)
    expect_exam_return(EXERCISE, "all_step", ([56, 68],), False, timeout=2)


def test_written_answers_are_started():
    expect_exam_answers_started(EXERCISE / "answer.md")
