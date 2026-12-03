from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_zero():
    expect_output(EXERCISE, '0\n', 'True\n')

def test_positive():
    expect_output(EXERCISE, '4\n', 'False\n')

def test_negative():
    expect_output(EXERCISE, '-3\n', 'False\n')
