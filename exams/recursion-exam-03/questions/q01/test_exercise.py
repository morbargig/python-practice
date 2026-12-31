from tests.exam_support import expect_quiz_question
from pathlib import Path


EXERCISE = Path(__file__).resolve().parent

# Public tests must store the expected choices to grade this unofficial quiz.
# A reader of this file can see those choices. They are not hidden.

def test_quiz_a():
    expect_quiz_question(
        EXERCISE,
        'a',
        'A',
        hint="Trace the given code. Then choose one answer.",
        review="The failure names the question. It does not print the correct choice.",
    )

def test_quiz_b1():
    expect_quiz_question(
        EXERCISE,
        'b1',
        'A',
        hint="Trace the given code. Then choose one answer.",
        review="The failure names the question. It does not print the correct choice.",
    )

def test_quiz_b2():
    expect_quiz_question(
        EXERCISE,
        'b2',
        'B',
        hint="Trace the given code. Then choose one answer.",
        review="The failure names the question. It does not print the correct choice.",
    )

def test_quiz_c():
    expect_quiz_question(
        EXERCISE,
        'c',
        'A',
        hint="Trace the given code. Then choose one answer.",
        review="The failure names the question. It does not print the correct choice.",
    )
