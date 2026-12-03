from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_five_lines():
    expect_output(EXERCISE, '', '4\n4\n4.0\nTrue\nTrue\n')
