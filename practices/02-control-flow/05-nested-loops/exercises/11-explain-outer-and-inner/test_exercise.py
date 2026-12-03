from pathlib import Path

from tests.support import expect_explanation_started

EXERCISE = Path(__file__).resolve().parent


def test_explanation_is_started():
    expect_explanation_started(EXERCISE / "answer.md")
