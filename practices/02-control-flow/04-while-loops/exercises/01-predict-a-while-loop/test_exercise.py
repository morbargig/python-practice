from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_countdown():
    expect_output(EXERCISE, '', '3\n2\n1\nGo\n')
