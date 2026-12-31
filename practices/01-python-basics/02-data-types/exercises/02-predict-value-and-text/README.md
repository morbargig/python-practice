# Predict a Value and Its Text

Python Basics · Predict the output · Beginner

| | |
| --- | --- |
| Subject | Data Types |
| Exercise ID | `py.m01.dt.p01` |
| Activity | Predict the output |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | See when a value and its text look the same. |
| Prerequisites | py.m01.dt.e01 |

## Task

Read this program. Do not copy it into `exercise.py`. Predict what it prints. Print only that output.

```python
print(4)
print("4")
print(4.0)
print(True)
print("True")
```

## Input

The program reads no input.

Do not call `input()`.

## Output

Print the same lines the program would print. Do not print the program.

Print only the result. Do not return it.

## Examples

No sample output is given for this task. Compute the output by hand.

## Restrictions

- Work by hand before you run the shown program.

## Edge cases

- `4` and `"4"` can look the same. `4.0` keeps the decimal point.
- `True` and `"True"` look the same on the screen. The types are different.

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
python -m pytest practices/01-python-basics/02-data-types/exercises/02-predict-value-and-text
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Print Four Types](../01-print-four-types/README.md) · Next: [Fix a Quoted Number](../04-fix-a-quoted-number/README.md)
