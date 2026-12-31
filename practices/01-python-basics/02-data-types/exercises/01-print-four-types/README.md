# Print Four Types

Python Basics · Write code · Beginner

| | |
| --- | --- |
| Subject | Data Types |
| Exercise ID | `py.m01.dt.e01` |
| Activity | Write code |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Print an integer, a float, a string, and a bool. |
| Prerequisites | The Data Types page. |

## Task

Store four values. Then print them, one per line.

- `whole` is the integer `17`.
- `price` is the float `3.5`.
- `name` is the string `Ada`.
- `ready` is the bool `True`.

The check reads those four names.

## Input

This program reads no input.

Do not call `input()`.

## Output

Print four lines:

```text
17
3.5
Ada
True
```

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
(no input)
```

Output:

```text
17
3.5
Ada
True
```

## Restrictions

- Use an integer, a float, a string, and a bool.
- Do not use a condition or a loop.

## Edge cases

- `True` has a capital T. It is not the text `"True"`.
- `Ada` is printed without quote marks.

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
python -m pytest practices/01-python-basics/02-data-types/exercises/01-print-four-types
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [01 — Print a Message](../../../03-input-and-output/exercises/01-print-a-message/README.md) · Next: [Predict a Value and Its Text](../02-predict-value-and-text/README.md)
