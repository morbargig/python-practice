from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_positive():
    expect_output(EXERCISE, '8\n3\n', '11\n')

def test_negative_and_positive():
    expect_output(EXERCISE, '-2\n5\n', '3\n')

def test_zeros():
    expect_output(EXERCISE, '0\n0\n', '0\n')

def test_two_negatives():
    expect_output(EXERCISE, '-4\n-6\n', '-10\n')
