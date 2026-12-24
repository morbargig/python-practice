from pathlib import Path

from tests.exam_support import expect_quiz_choice

QUIZ = Path(__file__).resolve().parent / "quiz_answers.py"

# Public tests must store the expected choices to grade this unofficial quiz.
# A reader of this file can see those choices. They are not hidden.
_EXPECTED = {
    "a": 3,
    "b": 1,
    "c": 4,
}

_HINTS = {
    "a": "Trace is_valley on the given list. Check the last two values.",
    "b": "Read both loops and the two False checks. Then compare each purpose.",
    "c": "The claim is only about a call that returns True. Check equal neighbors.",
}

_REVIEWS = {
    "a": "Review the given list and the two while loops.",
    "b": "Review what makes the function return True.",
    "c": "Review the neighbor claim and the True cases.",
}


def test_part_a_choice():
    expect_quiz_choice(
        QUIZ,
        "a",
        _EXPECTED["a"],
        hint=_HINTS["a"],
        review=_REVIEWS["a"],
    )


def test_part_b_choice():
    expect_quiz_choice(
        QUIZ,
        "b",
        _EXPECTED["b"],
        hint=_HINTS["b"],
        review=_REVIEWS["b"],
    )


def test_part_c_choice():
    expect_quiz_choice(
        QUIZ,
        "c",
        _EXPECTED["c"],
        hint=_HINTS["c"],
        review=_REVIEWS["c"],
    )
