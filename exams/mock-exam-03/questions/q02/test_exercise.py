from pathlib import Path

from tests.exam_support import expect_exam_return, expect_exam_return_unchanged

EXERCISE = Path(__file__).resolve().parent


def test_count_digit_even():
    expect_exam_return(EXERCISE, "count_digit_even", ([24, 12, 0, -4],), 2)
    expect_exam_return(EXERCISE, "count_digit_even", ([13, 11],), 2)
    expect_exam_return(EXERCISE, "count_digit_even", ([],), 0)
    expect_exam_return(EXERCISE, "count_digit_even", ([12],), 0)
    expect_exam_return(EXERCISE, "count_digit_even", ([0],), 1)
    expect_exam_return_unchanged(EXERCISE, "count_digit_even", ([24, 12, 0, -4],), 2)


def test_sum_digit_even():
    expect_exam_return(EXERCISE, "sum_digit_even", ([24, 12, 0, -4],), 24)
    expect_exam_return(EXERCISE, "sum_digit_even", ([13, 11],), 24)
    expect_exam_return(EXERCISE, "sum_digit_even", ([],), 0)
    expect_exam_return(EXERCISE, "sum_digit_even", ([12, 10],), 0)
    expect_exam_return_unchanged(EXERCISE, "sum_digit_even", ([24, 12, 0, -4],), 24)
