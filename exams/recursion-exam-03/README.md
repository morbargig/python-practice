# Recursion Exam 03 — MAHAT-level

Unofficial practice · Automated grading

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

Hebrew headings are optional. This paper is written in English.

## Duration

110 minutes.

This duration is a classroom practice length. It is not an official Mahat standard.

## Points

80 points. Answer every question.

| Question | Points |
| --- | --- |
| 1. Wide-gap numbers | 20 |
| 2. Smallest wide-gap value | 20 |
| 3. Reverse a range with two indexes | 20 |
| 4. Write a recursive all-values check | 20 |

Total: 80 points.

## Classroom rules

These rules are local classroom rules. They are not official Mahat rules.

- Work alone.
- Use Python 3.
- Do not use a solutions file.
- You may use the published Recursion lesson pages.
- Tracing questions are graded by the quiz.

## Instructions

1. Read every question.
2. Trace by hand when the question asks for a trace.
3. Write functions in `exercise.py`.
4. When a question has a quiz, run `python scripts/run_quiz.py` on that question folder. The answers save in `answers.json`.
5. Do not change a given function unless the question says so.

Prerequisites: Recursion Exam 02 skills, helper parameters, list walks, and changing the original list.

## Questions

1. [Wide-gap numbers](questions/q01/README.md) — 20 points
2. [Smallest wide-gap value](questions/q02/README.md) — 20 points
3. [Reverse a range with two indexes](questions/q03/README.md) — 20 points
4. [Write a recursive all-values check](questions/q04/README.md) — 20 points

## Submit

Keep the same file names. Write functions in `exercise.py`. Choose quiz answers in `answers.json`. Tracing questions are graded by the quiz.

## Run the tests

```bash
python -m pytest exams/recursion-exam-03/questions
```

On the teaching copy, unfinished starters fail. That failure is expected.

## Validate the paper structure

```bash
python exams/recursion-exam-03/scripts/validate_exam.py
```
