from pathlib import Path

from tests.support import expect_output, expect_return, expect_return_unchanged

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the new list of even values"
HINT = "Build a new list. Append a value when it is even. Return the new list."
REVIEW = "Creating a new list is not the same as changing the original list."


def test_keep_even_returns_a_new_list():
    expect_return(
        EXERCISE,
        "keep_even",
        ([4, 7, 2, 3, 8],),
        [4, 2, 8],
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
    expect_return(
        EXERCISE,
        "keep_even",
        ([1, 3, 5],),
        [],
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
    expect_return(
        EXERCISE,
        "keep_even",
        ([],),
        [],
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
    expect_return(
        EXERCISE,
        "keep_even",
        ([2, 4],),
        [2, 4],
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
    expect_return_unchanged(
        EXERCISE,
        "keep_even",
        ([4, 7, 2, 3, 8],),
        [4, 2, 8],
        checked="the original list after keep_even",
        hint="Build a new list. Do not change the original list.",
        review=REVIEW,
    )


def test_printed_even_values():
    expect_output(
        EXERCISE,
        "5\n4\n7\n2\n3\n8\n",
        "4\n2\n8\n",
        checked="the printed even values",
        hint="Call keep_even in main. Print each returned value.",
        review="Print writes a line. Return gives the list to the caller.",
    )


def test_printed_none():
    expect_output(
        EXERCISE,
        "3\n1\n3\n5\n",
        "",
        checked="no printed lines when no value is even",
        hint="An empty returned list prints no lines.",
        review="Check the edge case named on the exercise page.",
    )
