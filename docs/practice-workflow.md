# Practice workflow

Use these steps for one exercise. You do not need to know how pytest works.

1. Understand the concept. Read the subject page.
2. Study a working example on that page.
3. Predict the result. Write the lines you expect before you run the program.
4. Open the exercise folder.
5. See where to edit. A beginner exercise has one `exercise.py` file. Write inside `main()`. Trace Age Next Year also shows two `STUDENT CODE` comments. Defining Functions can ask you to define a function above `main()`. Parameters and Return asks you to keep the function signature named on the exercise page. Strings writes inside `main()` and prints the result. Lists can write inside `main()`, or keep a function signature named on the exercise page. Print and return stay different.
6. Write the program. Remove `raise NotImplementedError` when the starter has that line.
7. Run the program from the exercise folder:

```bash
python exercise.py
```

8. Run the tests. In Visual Studio Code or Cursor, open `exercise.py`, choose **Pytest: Closest Test** in **Run and Debug**, and click the green play button. You can also run the tests from the repository root. The exercise page shows the command. It looks like this:

```bash
python -m pytest practices/01-python-basics/01-variables/exercises/02-trace-next-year
```

9. Compare the actual lines with the expected lines. The failure shows an Expected block and a Got block.
10. Read the hint. The hint does not tell you the cause, and it does not give the solution.
11. Change the program and run the test again.
12. When the page has a quiz, open a file in that folder, choose **Quiz: Closest Quiz** in **Run and Debug**, and click the green play button. You can also start the quiz from the repository root:

```bash
python scripts/run_quiz.py PATH_TO_EXERCISE
```

Choose the answers in the window. The answers save automatically in `answers.json`. Do not edit that file by hand. If a window cannot open, the same command uses the terminal. Then run pytest. Pytest grades those choices.
13. Mark the progress box when the public tests pass. That status is PASS.

The same commands work on Windows, macOS, and Linux. On some computers the command is `python3`. In Colab, paste the file into a cell and call `main()`.

## Three statuses

| Status | Label | Meaning |
| --- | --- | --- |
| UNRESOLVED | Unresolved | No solution yet, or the starter is still incomplete. |
| PASS | Pass | All required tests passed. |
| FAIL | Fail | A submitted program fails one or more required tests. |

A mix of an unfinished starter and incorrect code is FAIL.

The progress report lists total exercises, passed exercises, failed exercises, and unresolved exercises. When every exercise has one of those three statuses, completion is the number of PASS results divided by the total. When an infrastructure error is present, the report omits the completion percentage.

An infrastructure error means the tests could not be collected, a required test was skipped, the test setup is broken, or the grading configuration is missing. The report lists that error on its own. It is not a student status.

## What a failure can say

- The printed output does not match.
- Incorrect type.
- Wrong stored value.
- Missing variable.
- Incorrect call sequence.
- The program stopped with an error.
- The program did not finish within the time limit.
- The returned value does not match.
- A required function is missing.
- Modified protected code, only when a check compares the lines outside the edit region.

The message names the check, the expected result, and the actual result. It adds a hint and a review line on the exercises that use study notes.

## Where you edit

| Stage | What you change |
| --- | --- |
| Beginner | One `exercise.py` file. Write inside `main()`. Leave the entry point that calls `main()`. |
| Intermediate | A function with a named job, when the subject teaches that. The test calls the function. Defining Functions still prints from a call. It does not return a value. Parameters and Return returns a value. The test compares that returned value. |
| Advanced | More than one function, when the subject asks for that. |

The comment lines are visual guidance. A check can ask you to put the comment lines back. That check is a study aid. It is not a security boundary. It does not prove that every other line stayed the same.

An optional comparison can check the lines outside the region. Beginner exercises do not use it. Comments cannot stop an edit.

## Optional visual trace

You can paste a short program into [Python Tutor](https://pythontutor.com/visualize.html#mode=edit) and step through it. That site is optional. The course commands above are enough.

## Commands

One exercise:

```bash
python -m pytest practices/01-python-basics/03-input-and-output/exercises/01-print-a-message
```

The helper checks, from the repository root:

```bash
python -m pytest tests -q
```

Python Basics students run:

```bash
python -m pytest practices/01-python-basics
```

A green helper check means the course tools work. It does not grade your exercises.

## Your own fork or Git branch

Each student works in a separate copy.

A fork is your own copy on GitHub. Follow [Getting started](getting-started.md) to create the fork and clone it. Write the exercises in that copy. Push them to your fork. Paste the fork link where the instructor collects work.

A Git branch is a separate line of commits. Use your own Git branch when you work in a shared repository. Your commits stay on that Git branch. Push that Git branch. Leave `main` unchanged.

Another student's fork or Git branch stays independent from yours.

## Grade a selected submission

The instructor grades one selected submission.

On a checkout of that student's fork or Git branch, run:

```bash
python scripts/run_practice_ci.py
```

Clone the fork from the link the student submitted. Check out the Git branch that holds the work, then run the command above. The report is `reports/progress-report.md`.

[Grade submissions](../.github/workflows/exercise-tests.yml) runs in the course repository in these cases:

- A push to the `student/answers` Git branch.
- A pull request into `student/answers`. A student can open that pull request from a fork.
- **Grade submissions** is started by hand on a Git branch that already exists in the course repository. The branch picker lists branches in that repository. It does not list an external fork.

To grade a fork from GitHub Actions, open the student's fork and start **Grade submissions** there, on a branch of that fork. The course repository cannot select that fork from its own branch list.

The progress report lists each exercise. It keeps the exercise ids. Each exercise is UNRESOLVED, PASS, or FAIL. Open `reports/progress-report.md` locally, or the progress report artifact on the workflow run.

The report shows the total, the passed exercises, the failed exercises, and the unresolved exercises. Completion is PASS divided by the total when every exercise has a student status. An infrastructure error leaves the completion percentage out.

Repository integrity checks the course files. It runs while starters are unfinished. The instructor grades the selected submission with Grade submissions.

Before a new exercise, challenge, or mock-exam question is published, complete the [student-readiness checklist](student-readiness-checklist.md). GitHub Actions can catch missing files and broken links. A person still has to read the page as a student.
