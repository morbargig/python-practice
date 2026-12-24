from pathlib import Path

from tests.support import expect_output, expect_return

EXERCISE = Path(__file__).resolve().parent

SQUARE_HINT = "Return number multiplied by itself."
SUM_HINT = "Call square on each parameter. Return the sum of those two returned values."
REVIEW = "A function can use a value returned by another function."


def test_square_returns_each_input():
    expect_return(
        EXERCISE,
        "square",
        (3,),
        9,
        checked="the value returned by square",
        hint=SQUARE_HINT,
        review=REVIEW,
    )
    expect_return(
        EXERCISE,
        "square",
        (0,),
        0,
        checked="the value returned by square",
        hint=SQUARE_HINT,
        review=REVIEW,
    )
    expect_return(
        EXERCISE,
        "square",
        (-2,),
        4,
        checked="the value returned by square",
        hint=SQUARE_HINT,
        review=REVIEW,
    )


def test_sum_of_squares_returns_each_input():
    expect_return(
        EXERCISE,
        "sum_of_squares",
        (2, 3),
        13,
        checked="the value returned by sum_of_squares",
        hint=SUM_HINT,
        review=REVIEW,
    )
    expect_return(
        EXERCISE,
        "sum_of_squares",
        (0, 0),
        0,
        checked="the value returned by sum_of_squares",
        hint=SUM_HINT,
        review=REVIEW,
    )
    expect_return(
        EXERCISE,
        "sum_of_squares",
        (-2, 1),
        5,
        checked="the value returned by sum_of_squares",
        hint=SUM_HINT,
        review=REVIEW,
    )


def test_main_prints_the_returned_value():
    expect_return(
        EXERCISE,
        "sum_of_squares",
        (2, 3),
        13,
        checked="the value returned by sum_of_squares",
        hint=SUM_HINT,
        review=REVIEW,
    )
    expect_output(
        EXERCISE,
        "",
        "13\n",
        checked="the line printed by main",
        hint="main already prints the value returned by sum_of_squares(2, 3).",
        review="Return the sum. Do not print inside the functions.",
    )
