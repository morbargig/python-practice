from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_three_lines():
    expect_output(EXERCISE, '', '3.5\n3\n1\n')
