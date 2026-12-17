from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_three():
    expect_output(EXERCISE, '3\n', '***\n***\n***\n')

def test_one():
    expect_output(EXERCISE, '1\n', '***\n')

def test_zero():
    expect_output(EXERCISE, '0\n', '')

def test_negative():
    expect_output(EXERCISE, '-2\n', '')
