from pathlib import Path

from tests.exam_support import expect_exam_print, expect_exam_return, visit

EXERCISE = Path(__file__).resolve().parent

VISITS = [
    visit(31, "north", 20, 2),
    visit(32, "north", 45, 5),
    visit(40, "south", 15, 4),
    visit(41, "north", 30, 5),
]


def test_total_minutes():
    expect_exam_return(EXERCISE, "total_minutes", (VISITS, "north"), 95)
    expect_exam_return(EXERCISE, "total_minutes", (VISITS, "south"), 15)
    expect_exam_return(EXERCISE, "total_minutes", (VISITS, "east"), 0)
    expect_exam_return(EXERCISE, "total_minutes", ([], "north"), 0)


def test_print_urgent_ids():
    expect_exam_print(EXERCISE, "print_urgent_ids", (VISITS, "north", 5), "32\n41\n")
    expect_exam_print(EXERCISE, "print_urgent_ids", (VISITS, "north", 2), "31\n32\n41\n")
    expect_exam_print(EXERCISE, "print_urgent_ids", (VISITS, "north", 6), "")
    expect_exam_print(EXERCISE, "print_urgent_ids", (VISITS, "south", 4), "40\n")
    expect_exam_print(EXERCISE, "print_urgent_ids", (VISITS, "east", 1), "")
    expect_exam_print(EXERCISE, "print_urgent_ids", ([], "north", 1), "")
