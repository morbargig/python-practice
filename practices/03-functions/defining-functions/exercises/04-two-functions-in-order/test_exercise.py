from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_open_then_close():
    expect_output(EXERCISE, '', 'Open\nClose\n')
