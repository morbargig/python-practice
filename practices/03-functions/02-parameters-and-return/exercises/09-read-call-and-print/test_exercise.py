from pathlib import Path

from tests.support import expect_output, expect_return

EXERCISE = Path(__file__).resolve().parent


def test_add_returns_each_input():
    expect_return(
        EXERCISE,
        "add",
        (2, 3),
        5,
        checked="the value returned by add",
        hint="Return left plus right. Do not print inside add.",
        review="The function returns. main prints the returned value.",
    )
    expect_return(
        EXERCISE,
        "add",
        (0, 0),
        0,
        checked="the value returned by add",
        hint="Return left plus right. Do not print inside add.",
        review="The function returns. main prints the returned value.",
    )
    expect_return(
        EXERCISE,
        "add",
        (-4, 1),
        -3,
        checked="the value returned by add",
        hint="Return left plus right. Do not print inside add.",
        review="The function returns. main prints the returned value.",
    )


def test_printed_sum():
    expect_output(
        EXERCISE,
        "2\n3\n",
        "5\n",
        checked="the printed sum for 2 and 3",
        hint="Read two integers in main. Call add. Print the returned value.",
        review="input reads text. Convert each line with int().",
    )


def test_printed_zero_sum():
    expect_output(
        EXERCISE,
        "0\n0\n",
        "0\n",
        checked="the printed sum for 0 and 0",
        hint="A zero input is still a value. Print the returned sum.",
        review="Check the edge case named on the exercise page.",
    )


def test_printed_negative_sum():
    expect_output(
        EXERCISE,
        "-4\n1\n",
        "-3\n",
        checked="the printed sum for -4 and 1",
        hint="Convert each input line, then call add with those two values.",
        review="The argument order matches the two input lines.",
    )
