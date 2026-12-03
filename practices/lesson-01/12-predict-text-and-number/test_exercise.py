from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_both_lines():
    expect_output(EXERCISE, '', '83\n11\n')
