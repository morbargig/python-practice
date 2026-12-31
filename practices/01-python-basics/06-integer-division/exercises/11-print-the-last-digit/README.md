# Print the Last Digit

Integer Division and Remainder · Write code · Easy

| | |
| --- | --- |
| Subject | Integer Division and Remainder |
| Exercise ID | `py.m01.id.e01` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Use % 10 to take the last digit. |
| Prerequisites | py.l01.c03 |

## Task

Read one whole number. The number is not negative. Print its last digit.

## Input

One line. The line is the number.

Call `input()` with no message inside the parentheses.

## Output

Print one integer. It is the last digit.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
83
```

Output:

```text
3
```

### Example 2

Input:

```text
10
```

Output:

```text
0
```

## Restrictions

- Use `%`.
- Do not use a condition or a loop.

## Edge cases

- `7` has last digit 7.
- `0` has last digit 0.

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
python -m pytest practices/01-python-basics/06-integer-division/exercises/11-print-the-last-digit
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [24 — Complete Groups and Leftover](../09-complete-groups/README.md) · Next: [Predict Two Digits](../12-predict-two-digits/README.md)
