from pathlib import Path

from tests.support import expect_program

EXERCISE = Path(__file__).resolve().parent

def test_ten():
    expect_program(EXERCISE, '10\n', '15\n', steps=[("score", 10), ("score", 15)])

def test_zero():
    expect_program(EXERCISE, '0\n', '5\n', steps=[("score", 0), ("score", 5)])

def test_negative():
    expect_program(EXERCISE, '-2\n', '3\n', steps=[("score", -2), ("score", 3)])
