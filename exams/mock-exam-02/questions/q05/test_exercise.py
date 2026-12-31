from pathlib import Path

from tests.exam_support import (
    expect_quiz_question,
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
