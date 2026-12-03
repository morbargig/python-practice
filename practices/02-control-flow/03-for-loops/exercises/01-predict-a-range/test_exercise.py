from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_backward_step():
    expect_output(EXERCISE, '', '5\n3\n1\n')
