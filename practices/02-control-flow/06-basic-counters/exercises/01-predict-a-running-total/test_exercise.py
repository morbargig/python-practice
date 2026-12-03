from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_sum_1_to_3():
    expect_output(EXERCISE, '', '6\n')
