"""Checks for the return demonstration.

The stand-in that prints and does not return is not a student solution.
"""

import importlib.util
from pathlib import Path

import pytest

DEMO_PATH = Path(__file__).resolve().parent / "demo.py"


def load_demo():
    spec = importlib.util.spec_from_file_location("return_demo", DEMO_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def expect_returned(actual, expected):
    """Compare a returned value. Show expected and actual. Do not guess the cause."""
    if actual != expected:
        raise AssertionError(
            "Checked: the returned value\n"
            "Result: failed.\n"
            "\n"
            f"Expected: {expected!r}\n"
            f"Got: {actual!r}\n"
            "\n"
            "Hint: return gives a value back. print writes a line and gives back None.\n"
            "Review: Tell print from return.\n"
        )


def prints_the_sum(left, right):
    """A common mistake: the sum is printed, and nothing is returned."""
    print(left + right)


def test_add_returns_each_input():
    demo = load_demo()
    assert demo.add(2, 3) == 5
    assert demo.add(0, 0) == 0
    assert demo.add(-1, 4) == 3


def test_show_prints_and_returns_none(capsys):
    demo = load_demo()
    result = demo.show("Hello")
    assert capsys.readouterr().out == "Hello\n"
    assert result is None


def test_print_instead_of_return_shows_expected_and_actual(capsys):
    with pytest.raises(AssertionError) as caught:
        expect_returned(prints_the_sum(2, 3), 5)
    message = str(caught.value)
    assert capsys.readouterr().out == "5\n"
    assert "Checked: the returned value" in message
    assert "Expected: 5" in message
    assert "Got: None" in message
    assert "Hint:" in message
    assert "Review:" in message
    assert "because" not in message.lower()
