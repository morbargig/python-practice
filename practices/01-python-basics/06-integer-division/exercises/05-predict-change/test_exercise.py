from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_four_lines():
    expect_output(EXERCISE, '', '34\n3\n0\n4\n')
