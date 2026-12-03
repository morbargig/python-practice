from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_equal_values():
    expect_output(EXERCISE, '', 'left = 6\nright = 6\nis_greater = False\nis_equal = True\n')
