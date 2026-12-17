from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_three_calls():
    expect_output(EXERCISE, '', 'call = print_a\nprinted = A\ncall = print_b\nprinted = B\ncall = print_a\nprinted = A\n')
