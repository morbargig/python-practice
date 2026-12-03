from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_one_line():
    expect_output(EXERCISE, '', 'red blue\n')
