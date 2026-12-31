# Trace an Update

Python Basics · Trace table · Easy

| | |
| --- | --- |
| Subject | Variables |
| Exercise ID | `py.m01.var.t01` |
| Activity | Trace table |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Trace a variable before and after it changes. |
| Prerequisites | py.m01.var.e01 |

## Task

Trace this algorithm by hand for score 10.

1. Store 10 in `score`.
2. Store `score + 5` back in `score`.
3. Print `score`.

The form below uses score 1. Your program uses 10. Store both values in `score`. Print the score after the update.

```python
score = 1
score = score + 5
print(score)
```

That program prints `6`. The check reads `score` before the update and after it.

## Input

There is no input. The score is 10.

Do not call `input()`.

## Output

Print one integer, the score after the update.

Print only the result. Do not return it.

## Examples

No sample output is given for this task. Compute the output by hand.

## Restrictions

- Store both values in `score`. Print only the score after the update.

## Edge cases

- Print the score after it changes. Do not print only the first score.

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
python -m pytest practices/01-python-basics/01-variables/exercises/06-trace-an-update
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [16 — Trace Age Next Year](../02-trace-next-year/README.md) · Next: [Trace Four Names](../../../02-data-types/exercises/03-trace-four-names/README.md)
