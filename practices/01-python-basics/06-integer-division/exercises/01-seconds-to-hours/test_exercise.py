from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_zero():
    expect_output(EXERCISE, '0\n', '0 0 0\n')

def test_example():
    expect_output(EXERCISE, '3723\n', '1 2 3\n')

def test_under_one_minute():
    expect_output(EXERCISE, '59\n', '0 0 59\n')

def test_exact_hour():
    expect_output(EXERCISE, '3600\n', '1 0 0\n')
