from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_given_program():
    expect_output(EXERCISE, '', 'False\nTrue\nTrue\nTrue\nFalse\nTrue\n')
