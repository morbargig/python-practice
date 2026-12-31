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

def test_quiz_b():
    expect_quiz_question(
        EXERCISE,
        'b',
        'A',
        hint="Trace the given code. Then choose one answer.",
        review="The failure names the question. It does not print the correct choice.",
    )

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
