from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_above():
    expect_output(EXERCISE, '11\n', 'True\n')

def test_boundary():
    expect_output(EXERCISE, '10\n', 'False\n')

def test_below():
    expect_output(EXERCISE, '9\n', 'False\n')

def test_negative():
    expect_output(EXERCISE, '-1\n', 'False\n')
