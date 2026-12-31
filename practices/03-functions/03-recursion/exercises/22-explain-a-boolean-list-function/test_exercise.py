from pathlib import Path

from tests.support import expect_quiz, expect_output

EXERCISE = Path(__file__).resolve().parent

# Public tests must store the expected choices to grade this practice quiz.
# A reader of this file can see those choices. They are not hidden.
_EXPECTED = {
    "q1": "A",
    "q2": "A",
    "q3": "F"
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
        'choice 2\nfirst True\nsecond False\nempty True\n',
        checked='the choice and the three Boolean results',
        hint='Trace each listed call by hand. Then compare the four choices.',
        review='Greater than is not greater than or equal to.',
    )
