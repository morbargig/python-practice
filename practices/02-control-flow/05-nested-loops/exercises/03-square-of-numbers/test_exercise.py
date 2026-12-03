from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_three():
    expect_output(EXERCISE, '3\n', '1 2 3\n1 2 3\n1 2 3\n')

def test_one():
    expect_output(EXERCISE, '1\n', '1\n')

def test_zero():
    expect_output(EXERCISE, '0\n', '')
