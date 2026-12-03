from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_ten():
    expect_output(EXERCISE, '10\n', '15\n')

def test_zero():
    expect_output(EXERCISE, '0\n', '5\n')

def test_negative():
    expect_output(EXERCISE, '-2\n', '3\n')
