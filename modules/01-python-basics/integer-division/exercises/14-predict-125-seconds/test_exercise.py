from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_125_seconds():
    expect_output(EXERCISE, '', '0 2 5\n')
