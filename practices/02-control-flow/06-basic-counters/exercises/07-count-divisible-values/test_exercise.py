from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_positive():
    expect_output(EXERCISE, '1\n10\n3\n', '3\n')

def test_zero_only():
    expect_output(EXERCISE, '0\n0\n5\n', '1\n')

def test_reversed():
    expect_output(EXERCISE, '5\n1\n1\n', '0\n')

def test_negatives():
    expect_output(EXERCISE, '-4\n4\n2\n', '5\n')

def test_single():
    expect_output(EXERCISE, '2\n2\n2\n', '1\n')
