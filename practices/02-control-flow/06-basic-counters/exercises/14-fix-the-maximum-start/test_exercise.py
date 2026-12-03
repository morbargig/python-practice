from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_all_negative():
    expect_output(EXERCISE, '3\n-5\n-1\n-3\n', '-1\n')

def test_single_negative():
    expect_output(EXERCISE, '1\n-4\n', '-4\n')

def test_positive():
    expect_output(EXERCISE, '2\n3\n1\n', '3\n')

def test_includes_zero():
    expect_output(EXERCISE, '2\n0\n-2\n', '0\n')
