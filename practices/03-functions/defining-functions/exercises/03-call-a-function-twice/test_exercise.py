from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_two_marks():
    expect_output(EXERCISE, '', '*\n*\n')
