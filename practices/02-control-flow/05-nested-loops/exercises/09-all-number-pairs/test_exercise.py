from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_two():
    expect_output(EXERCISE, '2\n', '1 1\n1 2\n2 1\n2 2\n')

def test_one():
    expect_output(EXERCISE, '1\n', '1 1\n')

def test_zero():
    expect_output(EXERCISE, '0\n', '')
