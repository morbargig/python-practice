from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_below_boundary():
    expect_output(EXERCISE, '', 'Fail\nDone\n')
