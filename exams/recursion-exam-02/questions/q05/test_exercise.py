from pathlib import Path

from tests.exam_support import expect_exam_return

EXERCISE = Path(__file__).resolve().parent


def test_count_all_odd():
    expect_exam_return(EXERCISE, "count_all_odd", ([135, 12, 7, 20, 9],), 3, timeout=2)
    expect_exam_return(EXERCISE, "count_all_odd", ([],), 0, timeout=2)
    expect_exam_return(EXERCISE, "count_all_odd", ([2, 4],), 0, timeout=2)
    expect_exam_return(EXERCISE, "count_all_odd", ([11, 13, 15],), 3, timeout=2)
    expect_exam_return(EXERCISE, "count_all_odd", ([10, 31],), 1, timeout=2)
