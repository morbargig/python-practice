from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_haifa():
    expect_output(EXERCISE, 'Haifa\nIsrael\n', 'Haifa\nIsrael\n')

def test_space():
    expect_output(EXERCISE, 'Tel Aviv\nIsrael\n', 'Tel Aviv\nIsrael\n')
