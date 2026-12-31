# Read a Decimal

Type Conversion · Write code · Easy

| | |
| --- | --- |
| Subject | Type Conversion |
| Exercise ID | `py.m01.tc.e01` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Turn a decimal string into a float and add 1. |
| Prerequisites | py.l01.d01 |

## Task

Read one price. The price may have a decimal point. Add 1 and print the result.

## Input

One line. The line is the price.

Call `input()` with no message inside the parentheses.

## Output

Print one number. It is the price plus 1.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
2.5
```

Output:

```text
3.5
```

### Example 2

Input:

```text
0
```

Output:

```text
1.0
```

## Restrictions

- Use `float()`.
- Do not use a condition or a loop.
- Do not use exception handling.

## Edge cases

- `0` becomes `1.0`.
- A whole number such as `2` is still read with `float()`.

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
python -m pytest practices/01-python-basics/04-type-conversion/exercises/04-read-a-decimal
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [19 — Fix a Joined Sum](../02-debug-joined-text/README.md) · Next: [Fix a Decimal Conversion](../06-fix-a-decimal/README.md)
