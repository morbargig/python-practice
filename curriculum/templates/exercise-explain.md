# NN — TITLE

SUBJECT · Explain the algorithm · LEVEL

| | |
| --- | --- |
| Exercise ID | `ID` |
| Subject | SUBJECT |
| Activity | Explain the algorithm |
| Difficulty | LEVEL |
| Exam readiness | Not an official exam. Use: Practice or Lesson check. |
| Learning objective | OBJECTIVE |
| Prerequisites | EARLIER IDS |

## Task

Ask a why question. Turn each original written prompt into one or more quiz questions. Do not include the correct choice in a hint.

The student starts the quiz with `python scripts/run_quiz.py PATH_TO_EXERCISE`. The choices save in `answers.json`. The questions are in `quiz.json`.

Show quiz instructions only on a page that has a quiz. Do not tell the student to edit `answers.json` by hand.

## Input

The program reads no input, unless the page shows code that reads input.

## Output

Quiz choices in `answers.json`. Pytest grades the choices.

## Examples

Do not print the assessed answers on this page.

## Edge cases

- Read every question before you choose.

## Steps

1. Read the problem.
2. Identify the input.
3. Identify the output.
4. Design the algorithm.
5. Trace the algorithm by hand.
6. Choose the quiz answers.
7. Test the result.
8. Check the edge cases named in the task.
9. Explain the solution.

## How to submit

Leave a value as `null` until you choose. Start the quiz. The choices save in `answers.json`.

## Start the quiz

From the repository root:

```bash
python scripts/run_quiz.py practices/MODULE/SUBJECT/exercises/FOLDER
```

Choose your answers in the window.

Your answers will be saved automatically.

## Check your answers

```bash
python -m pytest practices/MODULE/SUBJECT/exercises/FOLDER
```

## Test

From the repository root:

```bash
python -m pytest practices/MODULE/SUBJECT/exercises/FOLDER
```

---

Previous: PREVIOUS TITLE · Next: NEXT TITLE
