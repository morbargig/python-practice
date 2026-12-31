from pathlib import Path

from tests.exam_support import expect_exam_answers_started, expect_exam_return

EXERCISE = Path(__file__).resolve().parent


def test_all_level():
    expect_exam_return(EXERCISE, "all_level", ([22, 111],), True, timeout=2)
    expect_exam_return(EXERCISE, "all_level", ([22, 12],), False, timeout=2)
    expect_exam_return(EXERCISE, "all_level", ([],), True, timeout=2)
    expect_exam_return(EXERCISE, "all_level", ([7],), False, timeout=2)
    expect_exam_return(EXERCISE, "all_level", ([33, 444],), True, timeout=2)
    expect_exam_return(EXERCISE, "all_level", ([33, 343],), False, timeout=2)


def test_written_answers_are_started():
    expect_exam_answers_started(EXERCISE / "answer.md")
