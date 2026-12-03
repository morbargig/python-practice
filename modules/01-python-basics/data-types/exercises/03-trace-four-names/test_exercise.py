from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_trace():
    expect_output(EXERCISE, '', 'whole = 17\nprice = 3.5\nname = Ada\nready = True\n')
