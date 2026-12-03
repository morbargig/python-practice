from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_up_to_three():
    expect_output(EXERCISE, '', 'number = 1\nprint = 1\nnumber = 2\nprint = 2\nnumber = 3\nprint = 3\nnumber = 4\n')
