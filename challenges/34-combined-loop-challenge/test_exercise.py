from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_mixed():
    expect_output(EXERCISE, '2\n3\n-4\n0\n', '3\n2\n1\n3\n')

def test_empty():
    expect_output(EXERCISE, '0\n', '0\n0\n0\nnone\n')

def test_negatives():
    expect_output(EXERCISE, '-5\n-1\n0\n', '2\n0\n-6\n-1\n')

def test_negative_even():
    expect_output(EXERCISE, '-2\n0\n', '1\n1\n-2\n-2\n')
