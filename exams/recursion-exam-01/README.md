# Recursion Exam 01 — Foundation

Unofficial practice · Automated grading

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

Hebrew headings are optional. This paper is written in English.

## Duration

50 minutes.

This duration is a classroom practice length. It is not an official Mahat standard.

## Points

50 points. Answer every question.

| Question | Points |
| --- | --- |
| 1. Trace a digit product | 10 |
| 2. Trace a positive count | 10 |
| 3. Count digits by recursion | 10 |
| 4. First even value | 10 |
| 5. Trace calls and returns | 10 |

Total: 50 points.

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

Prerequisites: the published Recursion lesson, integer division, remainder, and lists.

## Questions

1. [Trace a digit product](questions/q01/README.md) — 10 points
2. [Trace a positive count](questions/q02/README.md) — 10 points
3. [Count digits by recursion](questions/q03/README.md) — 10 points
4. [First even value](questions/q04/README.md) — 10 points
5. [Trace calls and returns](questions/q05/README.md) — 10 points

## Submit

Keep the same file names. Write functions in `exercise.py`. Choose quiz answers in `answers.json`. Tracing questions are graded by the quiz.

## Run the tests

```bash
python -m pytest exams/recursion-exam-01/questions
```

On the teaching copy, unfinished starters fail. That failure is expected.

## Validate the paper structure

```bash
python exams/recursion-exam-01/scripts/validate_exam.py
```
