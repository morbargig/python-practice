from pathlib import Path

from tests.exam_support import (
    expect_exam_answers_started,
    expect_exam_return,
    expect_exam_return_unchanged,
)

EXERCISE = Path(__file__).resolve().parent

LOG = [[1, 12], [2, 7], [3, 9], [4, 6], [5, 8]]


def test_is_cold_drop():
    expect_exam_return(EXERCISE, "is_cold_drop", (LOG, 1, 8), True)
    expect_exam_return(EXERCISE, "is_cold_drop", (LOG, 2, 8), False)
    expect_exam_return(EXERCISE, "is_cold_drop", (LOG, 0, 8), False)
    expect_exam_return(EXERCISE, "is_cold_drop", (LOG, 3, 8), True)
    expect_exam_return(EXERCISE, "is_cold_drop", (LOG, 4, 8), False)
    expect_exam_return(EXERCISE, "is_cold_drop", (LOG, 9, 8), False)
    equal_limit = [[1, 8], [2, 6]]
    expect_exam_return(EXERCISE, "is_cold_drop", (equal_limit, 1, 8), False)
    drop_to_limit = [[1, 9], [2, 8]]
    expect_exam_return(EXERCISE, "is_cold_drop", (drop_to_limit, 1, 8), True)


def test_cold_drop_days():
    expect_exam_return_unchanged(EXERCISE, "cold_drop_days", (LOG, 8), [2, 4])
    expect_exam_return(EXERCISE, "cold_drop_days", (LOG, 20), [])
    expect_exam_return(EXERCISE, "cold_drop_days", ([[7, 12]], 8), [])
    original = [[1, 12], [2, 8]]
    expect_exam_return_unchanged(EXERCISE, "cold_drop_days", (original, 8), [2])


def test_written_answers_are_started():
    expect_exam_answers_started(EXERCISE / "answer.md")
