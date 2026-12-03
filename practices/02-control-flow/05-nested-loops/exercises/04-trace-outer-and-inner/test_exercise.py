from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_two_by_two():
    expect_output(EXERCISE, '', 'row = 1\ncol = 1\ncol = 2\nrow = 2\ncol = 1\ncol = 2\n')
