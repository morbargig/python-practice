from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_four():
    expect_output(EXERCISE, '4\n', '1\n1 .\n1 . 3\n1 . 3 .\n')

def test_one():
    expect_output(EXERCISE, '1\n', '1\n')

def test_two():
    expect_output(EXERCISE, '2\n', '1\n1 .\n')

def test_zero():
    expect_output(EXERCISE, '0\n', '')
