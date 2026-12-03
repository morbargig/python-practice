from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_four_lines():
    expect_output(EXERCISE, '', '17\n3.5\nAda\nTrue\n')
