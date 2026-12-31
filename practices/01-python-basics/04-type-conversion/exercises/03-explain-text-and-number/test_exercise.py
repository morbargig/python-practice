from pathlib import Path

from tests.support import expect_quiz

EXERCISE = Path(__file__).resolve().parent

# Public tests must store the expected choices to grade this practice quiz.
# A reader of this file can see those choices. They are not hidden.
_EXPECTED = {
    "q1": "B",
    "q2": "A",
    "q3": "B",
    "q4": "A"
}


def test_quiz_answers():
    expect_quiz(
        EXERCISE,
        _EXPECTED,
        hint="Read each question. Trace the given code when the page shows code.",
        review="A wrong choice fails. An unfinished answers.json stays unfinished.",
    )
