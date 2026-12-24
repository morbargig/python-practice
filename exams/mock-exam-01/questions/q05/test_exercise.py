from pathlib import Path

from tests.exam_support import (
    expect_exam_answers_started,
    expect_exam_return,
    expect_exam_return_unchanged,
)

EXERCISE = Path(__file__).resolve().parent

LOG = [[1, 20], [2, 21], [3, 26], [4, 25], [5, 30]]


def test_is_heat_jump():
    expect_exam_return(EXERCISE, "is_heat_jump", (LOG, 2, 3), True)
    expect_exam_return(EXERCISE, "is_heat_jump", (LOG, 1, 3), False)
    expect_exam_return(EXERCISE, "is_heat_jump", (LOG, 0, 3), False)
    expect_exam_return(EXERCISE, "is_heat_jump", (LOG, 4, 4), True)
    expect_exam_return(EXERCISE, "is_heat_jump", (LOG, 4, 5), False)
    expect_exam_return(EXERCISE, "is_heat_jump", ([[1, 18]], 0, 1), False)
    expect_exam_return(EXERCISE, "is_heat_jump", (LOG, -1, 3), False)
    expect_exam_return(EXERCISE, "is_heat_jump", (LOG, 5, 3), False)


def test_heat_jump_days():
    expect_exam_return_unchanged(EXERCISE, "heat_jump_days", (LOG, 3), [3, 5])
    expect_exam_return(EXERCISE, "heat_jump_days", (LOG, 10), [])
    expect_exam_return(EXERCISE, "heat_jump_days", ([[7, 12]], 1), [])
    original = [[1, 10], [2, 14]]
    expect_exam_return_unchanged(EXERCISE, "heat_jump_days", (original, 3), [2])


def test_written_answers_are_started():
    expect_exam_answers_started(EXERCISE / "answer.md")
