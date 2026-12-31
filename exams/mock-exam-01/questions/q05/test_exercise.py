from pathlib import Path

from tests.exam_support import (
    expect_quiz_question,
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
        'B',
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
