from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_sum_to_three():
    expect_output(EXERCISE, '', 'total = 0\ntotal = 1\ntotal = 3\ntotal = 6\nprint = 6\n')
