from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_two_minutes():
    expect_output(EXERCISE, '2\n', '120\n')

def test_zero_minutes():
    expect_output(EXERCISE, '0\n', '0\n')

def test_ninety_minutes():
    expect_output(EXERCISE, '90\n', '5400\n')
