from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_five():
    expect_output(EXERCISE, '5\n', '15\n')

def test_one():
    expect_output(EXERCISE, '1\n', '1\n')

def test_zero():
    expect_output(EXERCISE, '0\n', '0\n')

def test_ten():
    expect_output(EXERCISE, '10\n', '55\n')
