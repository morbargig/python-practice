from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_after_invalid():
    expect_output(EXERCISE, '0\n11\n5\n', '5\n')

def test_immediate():
    expect_output(EXERCISE, '7\n', '7\n')

def test_low_end():
    expect_output(EXERCISE, '-3\n1\n', '1\n')

def test_high_end():
    expect_output(EXERCISE, '10\n', '10\n')
