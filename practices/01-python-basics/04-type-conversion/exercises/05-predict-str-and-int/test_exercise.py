from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_three_lines():
    expect_output(EXERCISE, '', '83\n2.5\n2\n')
