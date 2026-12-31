from pathlib import Path

from tests.support import expect_quiz, expect_output

EXERCISE = Path(__file__).resolve().parent

# Public tests must store the expected choices to grade this practice quiz.
# A reader of this file can see those choices. They are not hidden.
_EXPECTED = {
    "q1": "A",
    "q2": "B",
    "q3": "A"
}


def test_quiz_answers():
    expect_quiz(
        EXERCISE,
        _EXPECTED,
        hint="Read each question. Trace the given code when the page shows code.",
        review="A wrong choice fails. An unfinished answers.json stays unfinished.",
    )


def test_printed_answer():
    expect_output(
        EXERCISE,
        "",
        'choice 2\nfirst 3\nsecond 0\nempty 0\n',
        checked='the choice and the three returned values',
        hint='Trace each listed call by hand. Then compare the four choices.',
        review='A value is not an index.',
    )
