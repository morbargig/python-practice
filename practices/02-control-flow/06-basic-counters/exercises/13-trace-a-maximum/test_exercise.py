from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_negatives():
    expect_output(EXERCISE, '', 'largest = -4\nlargest = -1\nlargest = -1\nprint = -1\n')
