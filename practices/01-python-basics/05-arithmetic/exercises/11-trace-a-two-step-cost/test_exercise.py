from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_trace():
    expect_output(EXERCISE, '', 'price = 8\ncount = 3\ncost = 24\n')
