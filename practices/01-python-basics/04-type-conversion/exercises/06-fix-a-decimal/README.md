# Fix a Decimal Conversion

Type Conversion · Find and fix a bug · Intermediate

| | |
| --- | --- |
| Subject | Type Conversion |
| Exercise ID | `py.m01.tc.d01` |
| Activity | Find and fix a bug |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Use float() for a decimal string. |
| Prerequisites | py.m01.tc.e01 |

## Task

The program should read a decimal price and print that price. The broken program uses `int()`.

Read `buggy.py`. Write the fixed program in `exercise.py`.

## Input

One line. The line is the price.

Call `input()` with no message inside the parentheses.

## Output

Print the price as a float.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
2.5
```

Output:

```text
2.5
```

## Buggy program

The broken program is in `buggy.py`. `int()` is for a whole number.

## Restrictions

- Use `float()`.
- Do not use exception handling.

## Edge cases

- A whole number such as `3` prints as `3.0`.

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
python -m pytest practices/01-python-basics/04-type-conversion/exercises/06-fix-a-decimal
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Read a Decimal](../04-read-a-decimal/README.md) · Next: [Complete Text from a Number](../07-complete-text-from-a-number/README.md)
