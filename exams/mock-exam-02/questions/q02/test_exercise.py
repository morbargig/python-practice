from pathlib import Path

from tests.exam_support import expect_exam_return, expect_exam_return_unchanged

EXERCISE = Path(__file__).resolve().parent


def test_count_positive():
    expect_exam_return(EXERCISE, "count_positive", ([3, -1, 0, 4, 2],), 3)
    expect_exam_return(EXERCISE, "count_positive", ([-2, 0, -5],), 0)
    expect_exam_return(EXERCISE, "count_positive", ([],), 0)
    expect_exam_return(EXERCISE, "count_positive", ([8],), 1)
    expect_exam_return(EXERCISE, "count_positive", ([0],), 0)
    expect_exam_return(EXERCISE, "count_positive", ([-4],), 0)
    expect_exam_return(EXERCISE, "count_positive", ([1, 2, 3],), 3)
    expect_exam_return(EXERCISE, "count_positive", ([-1, -2, -3],), 0)
    expect_exam_return(EXERCISE, "count_positive", ([0, 1, -1],), 1)
    expect_exam_return_unchanged(EXERCISE, "count_positive", ([3, -1, 0, 4, 2],), 3)


def test_count_rising_pairs():
    expect_exam_return(EXERCISE, "count_rising_pairs", ([1, 3, 2, 4, 5],), 3)
    expect_exam_return(EXERCISE, "count_rising_pairs", ([5, 4, 3],), 0)
    expect_exam_return(EXERCISE, "count_rising_pairs", ([2, 2, 3],), 1)
    expect_exam_return(EXERCISE, "count_rising_pairs", ([],), 0)
    expect_exam_return(EXERCISE, "count_rising_pairs", ([4],), 0)
    expect_exam_return(EXERCISE, "count_rising_pairs", ([1, 3, 5],), 2)
    expect_exam_return(EXERCISE, "count_rising_pairs", ([1, 2, 3, 4],), 3)
    expect_exam_return(EXERCISE, "count_rising_pairs", ([-3, -1, -2, 0],), 2)
    expect_exam_return(EXERCISE, "count_rising_pairs", ([0, 0, 1],), 1)
    expect_exam_return(EXERCISE, "count_rising_pairs", ([9, 1, 8],), 1)
    expect_exam_return(EXERCISE, "count_rising_pairs", ([2, 2],), 0)
    expect_exam_return_unchanged(EXERCISE, "count_rising_pairs", ([1, 3, 2, 4, 5],), 3)
