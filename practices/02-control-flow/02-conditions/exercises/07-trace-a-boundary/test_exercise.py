from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_boundary():
    expect_output(EXERCISE, '', 'score = 60\nlabel = Pass\nprint = Pass\n')
