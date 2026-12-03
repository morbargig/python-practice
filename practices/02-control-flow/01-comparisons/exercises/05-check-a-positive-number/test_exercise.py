from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_positive():
    expect_output(EXERCISE, '6\n', 'True\n')

def test_zero():
    expect_output(EXERCISE, '0\n', 'False\n')

def test_negative():
    expect_output(EXERCISE, '-2\n', 'False\n')
