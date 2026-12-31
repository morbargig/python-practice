# Python Mock Exam 01

This is unofficial practice material. It is not an official Mahat examination.

Hebrew guide: [README.he.md](README.he.md)

## Title

Python Mock Exam 01 — Algorithms and Programming practice paper.

## Duration

270 minutes.

## Structure

The paper has 10 questions in three parts.

| Part | Questions | Answer | Points each | Part total |
| --- | --- | --- | --- | --- |
| A | 1–4 | exactly 3 | 12 | 36 |
| B | 5–7 | exactly 2 | 15 | 30 |
| C | 8–10 | exactly 2 | 17 | 34 |

Total: 100 points.

Only the selected questions count toward the mock-exam score. An unselected question is not a failed submission.

## Question selection

Part A: choose exactly 3 of questions 1–4.

Part B: choose exactly 2 of questions 5–7.

Part C: choose exactly 2 of questions 8–10.

Write the selection with:

```bash
python exams/mock-exam-01/scripts/select_questions.py --part-a 1 2 4 --part-b 5 6 --part-c 8 10
```

The command writes `exams/mock-exam-01/selection.json`.

## Score

Each selected question keeps the points of its part. Subparts have their own points. A question score never goes above the points of that question. The selected questions add up to 100 possible points.

## Prerequisites

This paper uses strings, numbers, lists, tracing, matrices, classes, and recursion. The published course currently covers Python Basics, Control Flow, Defining Functions, Parameters and Return, Strings, Lists, and Recursion. Advanced matrices and object-oriented programming are still planned. Use this paper after those later subjects have been taught.

Useful pages:

- [Parameters and Return](../../practices/03-functions/02-parameters-and-return/README.md)
- [Strings](../../practices/04-data-structures/strings/README.md)
- [Lists](../../practices/04-data-structures/lists/README.md)
- [Data Structures](../../practices/04-data-structures/README.md)
- [Algorithmic Thinking](../../practices/05-algorithmic-thinking/README.md)
- [List Algorithms](../../practices/06-list-algorithms/README.md)
- [Advanced Algorithms](../../practices/07-advanced-algorithms/README.md)
- [Matrices](../../practices/08-matrices/README.md)
- [Object-Oriented Programming](../../practices/10-object-oriented-programming/README.md)
- [Expert Algorithms](../../practices/14-expert-algorithms/README.md)

## How to write answers

1. Open the question folder.
2. Read `README.md` or `README.he.md`.
3. Write code in `exercise.py`. Keep the given names.
4. Remove `raise NotImplementedError` when you write a function or a method.
5. Write a trace or an explanation in `answer.md` when the question asks for one.
6. Keep the line `Answer:`. Replace `Write your explanation here.`
7. For Question 3, write three integers in `quiz_answers.py`. Do not change the given function.

Print and return stay different. If the question asks for a returned value, return it.

## File structure

```text
exams/mock-exam-01/
  README.md
  README.he.md
  exam.json
  PROGRESS.md
  selection.json
  manual-grades.json
  questions/q01 ... q10
  tests/
  scripts/
```

Each question folder has `README.md`, `README.he.md`, `exercise.py`, and `test_exercise.py`. A written part also has `answer.md`. Question 3 has `quiz_answers.py`.

## Run one question

From the repository root:

```bash
python -m pytest exams/mock-exam-01/questions/q01
```

## Run every question test

```bash
python -m pytest exams/mock-exam-01/questions
```

On the teaching branch the starters are unfinished, so these tests fail. That failure is expected there.

## Submit work

Keep the same file names. Select the questions. Then run the grading command below. The simplest Git path is the `student/answers` branch, or a pull request into that branch.

## Automated grading

```bash
python exams/mock-exam-01/scripts/grade_exam.py
```

The command writes:

- `reports/mock-exam-01-report.md`
- `reports/mock-exam-01-report.json`

Statuses are `UNRESOLVED`, `PASS`, and `FAIL`. An infrastructure error is not a student status.

`PASS` means the public tests passed. It does not prove that a written explanation is correct.

Automated points are awarded only when the tests of that subpart pass. A submitted file does not receive full points by itself.

Question 3 is an automated quiz. Each part receives its points only when that part's choice is correct. The public tests store the expected choices. Those choices are not hidden.

## Manual assessment

Trace tables, explanations, and complexity answers need instructor review. Pytest only checks that a written answer was started.

The instructor writes points in `manual-grades.json`. Example:

```json
{
  "examId": "mock-exam-01",
  "grades": {
    "q07": {"a": 6, "b": 5}
  }
}
```

If a manual grade is missing, the report stays incomplete. It does not invent a final grade.

## Troubleshooting

- `NotImplementedError` means the starter is still unfinished.
- A missing function message names the function to define.
- A timeout means the program did not finish. Recursive functions must stop.
- If grading says the selection is invalid, choose the required number of questions in each part.
- Run commands from the repository root after activating `.venv`.

## Questions

1. [Stable shelf labels](questions/q01/README.md)
2. [Even numbers and adjacent pairs](questions/q02/README.md)
3. [Trace a valley check](questions/q03/README.md)
4. [Workshop seats](questions/q04/README.md)
5. [Heat jumps in a weather log](questions/q05/README.md)
6. [Bike rental stations](questions/q06/README.md)
7. [Trace a reverse window score](questions/q07/README.md)
8. [Layered matrices](questions/q08/README.md)
9. [Museum exhibits](questions/q09/README.md)
10. [Falling numbers by recursion](questions/q10/README.md)
