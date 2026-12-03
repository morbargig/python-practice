from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_trace_54():
    expect_output(EXERCISE, '', 'price = 46\npayment = 100\nchange = 54\ntens = 5\nleft = 4\nfives = 0\nones = 4\n')
