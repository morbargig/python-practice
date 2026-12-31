from pathlib import Path

from tests.support import expect_quiz, expect_output

EXERCISE = Path(__file__).resolve().parent

# Public tests must store the expected choices to grade this practice quiz.
# A reader of this file can see those choices. They are not hidden.
_EXPECTED = {
    "q1": "B",
    "q2": "A",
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
        'choice 2\nprocess 305 3\nprocess 0 1\n',
        checked='the choice and the two returned values',
        hint='Trace process on 305. Then check the same rule on 0.',
        review='A function name does not prove the purpose. Trace the base case.',
    )
