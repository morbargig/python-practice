from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_3723():
    expect_output(EXERCISE, '3723\n', 'hours 1\nminutes 2\nseconds 3\n')

def test_4000():
    expect_output(EXERCISE, '4000\n', 'hours 1\nminutes 6\nseconds 40\n')

def test_exact_hour():
    expect_output(EXERCISE, '3600\n', 'hours 1\nminutes 0\nseconds 0\n')

def test_under_one_minute():
    expect_output(EXERCISE, '59\n', 'hours 0\nminutes 0\nseconds 59\n')
