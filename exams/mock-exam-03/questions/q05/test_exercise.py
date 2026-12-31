from pathlib import Path

from tests.exam_support import (
    expect_quiz_question,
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

# Public tests must store the expected choices to grade this unofficial quiz.
# A reader of this file can see those choices. They are not hidden.

def test_quiz_c1():
    expect_quiz_question(
        EXERCISE,
        'c1',
        'A',
        hint="Trace the given code. Then choose one answer.",
        review="The failure names the question. It does not print the correct choice.",
    )

def test_quiz_c2():
    expect_quiz_question(
        EXERCISE,
        'c2',
        'A',
        hint="Trace the given code. Then choose one answer.",
        review="The failure names the question. It does not print the correct choice.",
    )

def test_quiz_c3():
    expect_quiz_question(
        EXERCISE,
        'c3',
        'C',
        hint="Trace the given code. Then choose one answer.",
        review="The failure names the question. It does not print the correct choice.",
    )

def test_quiz_c4():
    expect_quiz_question(
        EXERCISE,
        'c4',
        'A',
        hint="Trace the given code. Then choose one answer.",
        review="The failure names the question. It does not print the correct choice.",
    )
