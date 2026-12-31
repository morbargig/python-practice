# Recursion Exam 02 — Intermediate

Unofficial practice · Automated grading

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

Hebrew headings are optional. This paper is written in English.

## Duration

75 minutes.

This duration is a classroom practice length. It is not an official Mahat standard.

## Points

60 points. Answer every question.

| Question | Points |
| --- | --- |
| 1. Trace odd digits with a helper | 12 |
| 2. Search a list by recursion | 12 |
| 3. Stop at the first non-positive value | 12 |
| 4. Explain a digit count | 12 |
| 5. Count values with odd digits | 12 |

Total: 60 points.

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

Prerequisites: Recursion Exam 01 skills, helper parameters, and list walks with an index.

## Questions

1. [Trace odd digits with a helper](questions/q01/README.md) — 12 points
2. [Search a list by recursion](questions/q02/README.md) — 12 points
3. [Stop at the first non-positive value](questions/q03/README.md) — 12 points
4. [Explain a digit count](questions/q04/README.md) — 12 points
5. [Count values with odd digits](questions/q05/README.md) — 12 points

## Submit

Keep the same file names. Write functions in `exercise.py`. Choose quiz answers in `answers.json`. Tracing questions are graded by the quiz.

## Run the tests

```bash
python -m pytest exams/recursion-exam-02/questions
```

On the teaching copy, unfinished starters fail. That failure is expected.

## Validate the paper structure

```bash
python exams/recursion-exam-02/scripts/validate_exam.py
```
