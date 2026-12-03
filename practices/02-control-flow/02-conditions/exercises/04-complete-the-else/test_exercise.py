from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_negative():
    expect_output(EXERCISE, '-1\n', 'Negative\n')

def test_zero():
    expect_output(EXERCISE, '0\n', 'Not negative\n')

def test_positive():
    expect_output(EXERCISE, '5\n', 'Not negative\n')
