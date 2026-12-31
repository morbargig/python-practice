# Fix a Quoted Number

Python Basics · Find and fix a bug · Easy

| | |
| --- | --- |
| Subject | Data Types |
| Exercise ID | `py.m01.dt.d01` |
| Activity | Find and fix a bug |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Tell the text 3 from the integer 3. |
| Prerequisites | py.m01.dt.p01 |

## Task

The program should print `4`. It keeps `3` as text, then tries to add `1`.

Read `buggy.py`. Write the fixed program in `exercise.py`. Keep the name `count`. Store the integer `3` in `count`. The check reads `count`.

## Input

This program reads no input.

Do not call `input()`.

## Output

Print one line. The line is `4`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
(no input)
```

Output:

```text
4
```

## Buggy program

The broken program is in `buggy.py`. The quotes make `3` text. Text plus a number is not the integer sum.

## Restrictions

- Do not use a condition or a loop.

## Edge cases

- The stored value must be the integer `3`, not the string `"3"`.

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
python -m pytest practices/01-python-basics/02-data-types/exercises/04-fix-a-quoted-number
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Predict a Value and Its Text](../02-predict-value-and-text/README.md) · Next: [11 — Predict Two Printed Lines](../../../03-input-and-output/exercises/03-predict-two-lines/README.md)
