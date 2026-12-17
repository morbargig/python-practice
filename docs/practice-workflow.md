# Practice workflow

Use these steps for one exercise. You do not need to know how pytest works.

1. Understand the concept. Read the subject page.
2. Study a working example on that page.
3. Predict the result. Write the lines you expect before you run the program.
4. Open the exercise folder.
5. See where to edit. A beginner exercise has one `exercise.py` file. Write inside `main()`. Trace Age Next Year also shows two `STUDENT CODE` comments. Defining Functions can ask you to define a function above `main()`.
6. Write the program. Remove `raise NotImplementedError` when the starter has that line.
7. Run the program from the exercise folder:

```bash
python exercise.py
```

8. Run the tests from the repository root. The exercise page shows the command. It looks like this:

```bash
python -m pytest practices/01-python-basics/01-variables/exercises/02-trace-next-year
```

9. Compare the actual lines with the expected lines. The failure shows an Expected block and a Got block.
10. Read the hint. The hint does not tell you the cause, and it does not give the solution.
11. Change the program and run the test again.
12. Answer the reflection questions on the exercise page. Pytest does not read them.
13. Mark the progress box when the public test passes. That mark means practice complete. Concept understood is a separate step: explain the logic to your instructor.

The same commands work on Windows, macOS, and Linux. On some computers the command is `python3`. In Colab, paste the file into a cell and call `main()`.

## Three statuses

| Status | Meaning |
| --- | --- |
| Not started | The starter is still incomplete. |
| Practice complete | The public tests pass. |
| Concept understood | You can explain the steps and show the logic. |

A passing test does not set concept understood.

## What a failure can say

- The printed output does not match.
- Incorrect type.
- Wrong stored value.
- Missing variable.
- Incorrect call sequence.
- The program stopped with an error.
- The program did not finish within the time limit.
- Modified protected code, only when a check compares the lines outside the edit region.

The message names the check, the expected result, and the actual result. It adds a hint and a review line on the exercises that use study notes.

## Where you edit

| Stage | What you change |
| --- | --- |
| Beginner | One `exercise.py` file. Write inside `main()`. Leave the entry point that calls `main()`. |
| Intermediate | A function with a named job, when the subject teaches that. The test calls the function. Defining Functions still prints from a call. It does not return a value. |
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

A green helper check means the course tools work. It does not grade your exercises.
