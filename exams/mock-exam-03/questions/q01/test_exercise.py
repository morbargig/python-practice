from pathlib import Path

from tests.exam_support import expect_exam_main, expect_exam_return

EXERCISE = Path(__file__).resolve().parent


def test_open_code_helper():
    expect_exam_return(EXERCISE, "is_open_code", ("A12B",), True)
    expect_exam_return(EXERCISE, "is_open_code", ("Z9Y",), True)
    expect_exam_return(EXERCISE, "is_open_code", ("a12B",), False)
    expect_exam_return(EXERCISE, "is_open_code", ("A1B2",), False)
    expect_exam_return(EXERCISE, "is_open_code", ("AB",), False)
    expect_exam_return(EXERCISE, "is_open_code", ("",), False)
    expect_exam_return(EXERCISE, "is_open_code", ("ABCD",), False)
    expect_exam_return(EXERCISE, "is_open_code", ("A12b",), False)
    expect_exam_return(EXERCISE, "is_open_code", ("A 2B",), False)


def test_main_counts_open_codes():
    expect_exam_main(EXERCISE, "A12B\nA1B2\nZ9Y\nEND\n", "2\n")
    expect_exam_main(EXERCISE, "END\n", "0\n")
    expect_exam_main(EXERCISE, "a12B\nABCD\nA12B\nEND\n", "1\n")
