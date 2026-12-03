from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_trace_17():
    expect_output(EXERCISE, '', 'age = 17\nnext_age = 18\nprint = 18\n')
