from pathlib import Path

from tests.support import expect_output, expect_return

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the label returned by sign_label"
HINT = "Greater than 0 is Positive. Less than 0 is Negative. 0 is Zero."
REVIEW = "A condition can choose the returned value. Greater than does not include 0."


def test_sign_label_returns_each_input():
    expect_return(
        EXERCISE, "sign_label", (4,), "Positive", checked=CHECKED, hint=HINT, review=REVIEW
    )
    expect_return(
        EXERCISE, "sign_label", (-2,), "Negative", checked=CHECKED, hint=HINT, review=REVIEW
    )
    expect_return(
        EXERCISE, "sign_label", (0,), "Zero", checked=CHECKED, hint=HINT, review=REVIEW
    )


def test_main_prints_the_returned_value():
    expect_return(
        EXERCISE, "sign_label", (4,), "Positive", checked=CHECKED, hint=HINT, review=REVIEW
    )
    expect_output(
        EXERCISE,
        "",
        "Positive\n",
        checked="the line printed by main",
        hint="main already prints the value returned by sign_label(4).",
        review="Return the label. Do not print it inside sign_label.",
    )
