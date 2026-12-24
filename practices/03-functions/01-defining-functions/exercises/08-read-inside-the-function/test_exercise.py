from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_six():
    expect_output(EXERCISE, '6\n', '12\n')

def test_zero():
    expect_output(EXERCISE, '0\n', '0\n')

def test_negative():
    expect_output(EXERCISE, '-4\n', '-8\n')
