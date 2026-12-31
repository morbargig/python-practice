from pathlib import Path

from tests.exam_support import expect_exam_print, expect_exam_return

EXERCISE = Path(__file__).resolve().parent


def loan(loan_id, branch, days, late):
    return {
        "__type__": "object",
        "class": "Loan",
        "construct": True,
        "args": [loan_id, branch, days, late],
        "attrs": {},
    }


LOANS = [
    loan(11, "east", 7, 0),
    loan(12, "east", 14, 3),
    loan(20, "west", 5, 2),
    loan(21, "east", 10, 3),
]


def test_total_days():
    expect_exam_return(EXERCISE, "total_days", (LOANS, "east"), 31)
    expect_exam_return(EXERCISE, "total_days", (LOANS, "west"), 5)
    expect_exam_return(EXERCISE, "total_days", (LOANS, "north"), 0)
    expect_exam_return(EXERCISE, "total_days", ([], "east"), 0)


def test_print_late_ids():
    expect_exam_print(EXERCISE, "print_late_ids", (LOANS, "east", 3), "12\n21\n")
    expect_exam_print(EXERCISE, "print_late_ids", (LOANS, "east", 1), "12\n21\n")
    expect_exam_print(EXERCISE, "print_late_ids", (LOANS, "east", 4), "")
    expect_exam_print(EXERCISE, "print_late_ids", (LOANS, "west", 2), "20\n")
    expect_exam_print(EXERCISE, "print_late_ids", ([], "east", 1), "")
