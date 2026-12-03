from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_two_lines():
    expect_output(EXERCISE, '', 'catdog\ncat dog\n')
