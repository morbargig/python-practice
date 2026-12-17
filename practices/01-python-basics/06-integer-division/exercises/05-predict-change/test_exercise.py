from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_four_lines():
    expect_output(EXERCISE, '', 'change 34\ntens 3\nfives 0\nones 4\n')
