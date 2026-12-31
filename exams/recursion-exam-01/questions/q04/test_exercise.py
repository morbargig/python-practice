from pathlib import Path

from tests.exam_support import expect_exam_return

EXERCISE = Path(__file__).resolve().parent


def test_first_even():
    expect_exam_return(EXERCISE, "first_even", ([3, 5, 8, 2],), 8, timeout=2)
    expect_exam_return(EXERCISE, "first_even", ([1, 7],), -1, timeout=2)
    expect_exam_return(EXERCISE, "first_even", ([],), -1, timeout=2)
    expect_exam_return(EXERCISE, "first_even", ([0, 4],), 0, timeout=2)
    expect_exam_return(EXERCISE, "first_even", ([9, -4, 6],), -4, timeout=2)
