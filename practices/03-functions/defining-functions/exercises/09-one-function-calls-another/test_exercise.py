from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_card():
    expect_output(EXERCISE, '', 'Label\nName\n')
