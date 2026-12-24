from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_ready_then_go():
    expect_output(EXERCISE, '', 'Ready\nGo\n')
