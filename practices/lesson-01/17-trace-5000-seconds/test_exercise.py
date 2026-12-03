from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_trace_5000():
    expect_output(EXERCISE, '', 'total_seconds = 5000\nhours = 1\nleft = 1400\nminutes = 23\nseconds = 20\n')
