from pathlib import Path

from tests.exam_support import expect_quiz_question, expect_exam_return

EXERCISE = Path(__file__).resolve().parent


def test_all_level():
    expect_exam_return(EXERCISE, "all_level", ([22, 111],), True, timeout=2)
    expect_exam_return(EXERCISE, "all_level", ([22, 12],), False, timeout=2)
    expect_exam_return(EXERCISE, "all_level", ([],), True, timeout=2)
    expect_exam_return(EXERCISE, "all_level", ([7],), False, timeout=2)
    expect_exam_return(EXERCISE, "all_level", ([33, 444],), True, timeout=2)
    expect_exam_return(EXERCISE, "all_level", ([33, 343],), False, timeout=2)

# Public tests must store the expected choices to grade this unofficial quiz.
# A reader of this file can see those choices. They are not hidden.

def test_quiz_a1():
    expect_quiz_question(
        EXERCISE,
        'a1',
        'A',
        hint="Trace the given code. Then choose one answer.",
        review="The failure names the question. It does not print the correct choice.",
    )

def test_quiz_a2():
    expect_quiz_question(
        EXERCISE,
        'a2',
        'B',
        hint="Trace the given code. Then choose one answer.",
        review="The failure names the question. It does not print the correct choice.",
    )

def test_quiz_a3():
    expect_quiz_question(
        EXERCISE,
        'a3',
        'A',
        hint="Trace the given code. Then choose one answer.",
        review="The failure names the question. It does not print the correct choice.",
    )

def test_quiz_b1():
    expect_quiz_question(
        EXERCISE,
        'b1',
        'B',
        hint="Trace the given code. Then choose one answer.",
        review="The failure names the question. It does not print the correct choice.",
    )

def test_quiz_b2():
    expect_quiz_question(
        EXERCISE,
        'b2',
        'A',
        hint="Trace the given code. Then choose one answer.",
        review="The failure names the question. It does not print the correct choice.",
    )
