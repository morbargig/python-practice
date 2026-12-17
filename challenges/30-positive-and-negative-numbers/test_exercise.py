from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_both():
    expect_output(EXERCISE, '3\n-1\n0\n', 'positive 1\nnegative 1\n')

def test_empty():
    expect_output(EXERCISE, '0\n', 'positive 0\nnegative 0\n')

def test_more_negative():
    expect_output(EXERCISE, '-5\n-5\n2\n0\n', 'positive 1\nnegative 2\n')
