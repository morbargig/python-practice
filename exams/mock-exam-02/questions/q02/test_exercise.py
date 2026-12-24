from pathlib import Path

from tests.exam_support import expect_exam_return, expect_exam_return_unchanged

EXERCISE = Path(__file__).resolve().parent


def test_digit_span():
    expect_exam_return(EXERCISE, "digit_span", (452,), 3)
    expect_exam_return(EXERCISE, "digit_span", (19,), 8)
    expect_exam_return(EXERCISE, "digit_span", (7,), 0)
    expect_exam_return(EXERCISE, "digit_span", (100,), 1)
    expect_exam_return(EXERCISE, "digit_span", (808,), 8)
    expect_exam_return(EXERCISE, "digit_span", (111,), 0)


def test_count_same_span():
    numbers = [452, 173, 808, 19, 91]
    expect_exam_return_unchanged(EXERCISE, "count_same_span", (numbers,), 2)
    expect_exam_return(EXERCISE, "count_same_span", ([7],), 0)
    expect_exam_return(EXERCISE, "count_same_span", ([],), 0)
    expect_exam_return(EXERCISE, "count_same_span", ([12, 21],), 1)
    expect_exam_return(EXERCISE, "count_same_span", ([11, 22, 34],), 1)
    expect_exam_return(EXERCISE, "count_same_span", ([90, 18, 27],), 0)
