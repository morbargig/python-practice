from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_welcome():
    expect_output(EXERCISE, '', 'Welcome\n')
