# Predict a New Value

Python Basics · Predict the output · Beginner

| | |
| --- | --- |
| Subject | Variables |
| Exercise ID | `py.m01.var.p01` |
| Activity | Predict the output |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | See that a new assignment replaces the old value. |
| Prerequisites | The Variables page. |

## Task

Read this program. Do not copy it into `exercise.py`. Predict what it prints. Print only that output.

```python
name = "Ada"
print(name)
name = "Noa"
print(name)
```

## Input

The program reads no input.

Do not call `input()`.

## Output

Print the same lines the program would print.

Print only the result. Do not return it.

## Examples

No sample output is given for this task. Compute the output by hand.

## Restrictions

- Work by hand before you run the shown program.

## Edge cases

- The second assignment replaces `Ada`. Both lines are still printed.

## Steps

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Divide the problem into small steps. An algorithm is those steps.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution in your own words.

## How to submit

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/01-python-basics/01-variables/exercises/03-predict-a-new-value
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [11 — Predict Two Printed Lines](../../../03-input-and-output/exercises/03-predict-two-lines/README.md) · Next: [02 — Read and Print a Name](../../../03-input-and-output/exercises/02-read-and-print-a-name/README.md)
