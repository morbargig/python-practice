from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_one_call():
    expect_output(EXERCISE, '', 'Ready\nSet\n')
