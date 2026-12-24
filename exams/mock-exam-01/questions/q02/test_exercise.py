from pathlib import Path

from tests.exam_support import expect_exam_return, expect_exam_return_unchanged

EXERCISE = Path(__file__).resolve().parent


def test_count_even():
    expect_exam_return(EXERCISE, "count_even", ([2, 3, 4, 5, 6],), 3)
    expect_exam_return(EXERCISE, "count_even", ([1, 3, 5],), 0)
    expect_exam_return(EXERCISE, "count_even", ([],), 0)
    expect_exam_return(EXERCISE, "count_even", ([8],), 1)
    expect_exam_return(EXERCISE, "count_even", ([7],), 0)
    expect_exam_return(EXERCISE, "count_even", ([2, 4, 6, 8],), 4)
    expect_exam_return(EXERCISE, "count_even", ([1, 3, 5, 7],), 0)
    expect_exam_return(EXERCISE, "count_even", ([-2, -3, -4, 5],), 2)
    expect_exam_return(EXERCISE, "count_even", ([0, 1, 2],), 2)
    expect_exam_return(EXERCISE, "count_even", ([0],), 1)
    expect_exam_return_unchanged(EXERCISE, "count_even", ([2, 3, 4, 5, 6],), 3)


def test_count_even_pairs():
    expect_exam_return(EXERCISE, "count_even_pairs", ([2, 4, 6, 3, 8],), 2)
    expect_exam_return(EXERCISE, "count_even_pairs", ([2, 3, 4],), 0)
    expect_exam_return(EXERCISE, "count_even_pairs", ([2, 4],), 1)
    expect_exam_return(EXERCISE, "count_even_pairs", ([],), 0)
    expect_exam_return(EXERCISE, "count_even_pairs", ([2],), 0)
    expect_exam_return(EXERCISE, "count_even_pairs", ([2, 4, 6],), 2)
    expect_exam_return(EXERCISE, "count_even_pairs", ([2, 4, 6, 8],), 3)
    expect_exam_return(EXERCISE, "count_even_pairs", ([1, 3, 5, 7],), 0)
    expect_exam_return(EXERCISE, "count_even_pairs", ([-2, -4, 3, -6],), 1)
    expect_exam_return(EXERCISE, "count_even_pairs", ([0, 2, 1],), 1)
    expect_exam_return(EXERCISE, "count_even_pairs", ([8, 3, 4],), 0)
    expect_exam_return(EXERCISE, "count_even_pairs", ([1, 2],), 0)
    expect_exam_return_unchanged(EXERCISE, "count_even_pairs", ([2, 4, 6, 3, 8],), 2)
