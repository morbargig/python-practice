from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_trace():
    expect_output(EXERCISE, '', 'score = 10\nscore = 15\nprint = 15\n')
