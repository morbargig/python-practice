from pathlib import Path

from tests.exam_support import expect_exam_print, expect_exam_return, workshop

EXERCISE = Path(__file__).resolve().parent

WORKSHOPS = [
    workshop(11, "clay", 8, 12),
    workshop(14, "clay", 10, 10),
    workshop(20, "wood", 3, 9),
    workshop(21, "clay", 4, 8),
]


def test_total_taken():
    expect_exam_return(EXERCISE, "total_taken", (WORKSHOPS, "clay"), 22)
    expect_exam_return(EXERCISE, "total_taken", (WORKSHOPS, "wood"), 3)
    expect_exam_return(EXERCISE, "total_taken", (WORKSHOPS, "glass"), 0)
    expect_exam_return(EXERCISE, "total_taken", ([], "clay"), 0)


def test_print_open_codes():
    expect_exam_print(EXERCISE, "print_open_codes", (WORKSHOPS, "clay", 3), "11\n21\n")
    expect_exam_print(EXERCISE, "print_open_codes", (WORKSHOPS, "clay", 4), "11\n21\n")
    expect_exam_print(EXERCISE, "print_open_codes", (WORKSHOPS, "clay", 5), "")
    expect_exam_print(EXERCISE, "print_open_codes", (WORKSHOPS, "wood", 6), "20\n")
    expect_exam_print(EXERCISE, "print_open_codes", (WORKSHOPS, "glass", 1), "")
