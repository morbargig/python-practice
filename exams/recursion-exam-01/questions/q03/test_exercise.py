from pathlib import Path

from tests.exam_support import expect_exam_return

EXERCISE = Path(__file__).resolve().parent


def test_count_digits():
    expect_exam_return(EXERCISE, "count_digits", (0,), 1, timeout=2)
    expect_exam_return(EXERCISE, "count_digits", (7,), 1, timeout=2)
    expect_exam_return(EXERCISE, "count_digits", (40,), 2, timeout=2)
    expect_exam_return(EXERCISE, "count_digits", (9081,), 4, timeout=2)
    expect_exam_return(EXERCISE, "count_digits", (100,), 3, timeout=2)
