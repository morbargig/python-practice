from pathlib import Path

from tests.exam_support import (
    expect_exam_answers_started,
    expect_exam_return,
    expect_exam_return_unchanged,
)

EXERCISE = Path(__file__).resolve().parent

LOG = [[1, 40], [2, 55], [3, 48], [4, 62], [5, 51]]


def test_is_recovery():
    expect_exam_return(EXERCISE, "is_recovery", (LOG, 1, 50), True)
    expect_exam_return(EXERCISE, "is_recovery", (LOG, 2, 50), False)
    expect_exam_return(EXERCISE, "is_recovery", (LOG, 0, 50), False)
    expect_exam_return(EXERCISE, "is_recovery", (LOG, 3, 50), True)
    expect_exam_return(EXERCISE, "is_recovery", (LOG, 3, 62), True)
    expect_exam_return(EXERCISE, "is_recovery", (LOG, 3, 63), False)
    expect_exam_return(EXERCISE, "is_recovery", ([[1, 18]], 0, 10), False)
    expect_exam_return(EXERCISE, "is_recovery", (LOG, 9, 50), False)
    equal_floor = [[1, 50], [2, 60]]
    expect_exam_return(EXERCISE, "is_recovery", (equal_floor, 1, 50), False)


def test_recovery_rounds():
    expect_exam_return_unchanged(EXERCISE, "recovery_rounds", (LOG, 50), [2, 4])
    expect_exam_return(EXERCISE, "recovery_rounds", (LOG, 10), [])
    expect_exam_return(EXERCISE, "recovery_rounds", ([[7, 12]], 10), [])
    original = [[1, 40], [2, 50]]
    expect_exam_return_unchanged(EXERCISE, "recovery_rounds", (original, 50), [2])


def test_written_answers_are_started():
    expect_exam_answers_started(EXERCISE / "answer.md")
