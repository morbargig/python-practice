from pathlib import Path

from tests.exam_support import expect_exam_answers_started

EXERCISE = Path(__file__).resolve().parent


def test_written_answers_are_started():
    expect_exam_answers_started(EXERCISE / "answer.md")
