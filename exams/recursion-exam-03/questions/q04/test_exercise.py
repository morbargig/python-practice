from pathlib import Path

from tests.exam_support import expect_exam_return

EXERCISE = Path(__file__).resolve().parent


def test_all_wide_gap():
    expect_exam_return(EXERCISE, "all_wide_gap", ([13, 24, 135],), True, timeout=2)
    expect_exam_return(EXERCISE, "all_wide_gap", ([13, 12],), False, timeout=2)
    expect_exam_return(EXERCISE, "all_wide_gap", ([],), True, timeout=2)
    expect_exam_return(EXERCISE, "all_wide_gap", ([9],), False, timeout=2)
    expect_exam_return(EXERCISE, "all_wide_gap", ([2468, 131],), True, timeout=2)
