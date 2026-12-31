# Add Then Multiply

Arithmetic Operators · Write code · Intermediate

| | |
| --- | --- |
| Subject | Arithmetic Operators |
| Exercise ID | `py.m01.ar.e01` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Use parentheses so addition happens before multiplication. |
| Prerequisites | py.m01.ar.p01 |

## Task

Read three whole numbers. Add the first and the second. Then multiply by the third. Print that result.

## Input

Three lines. Each line is one whole number.

Call `input()` with no message inside the parentheses.

## Output

Print one integer.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
2
3
4
```

Output:

```text
20
```

### Example 2

Input:

```text
0
5
2
```

Output:

```text
10
```

## Restrictions

- Add first, then multiply. Parentheses make that order clear.
- Do not use a condition or a loop.

## Edge cases

- `2 + 3 * 4` is 14. This task wants `(2 + 3) * 4`, which is 20.
- A negative number is allowed.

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
python -m pytest practices/01-python-basics/05-arithmetic/exercises/10-add-then-multiply
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Predict Precedence](../09-predict-precedence/README.md) · Next: [Trace a Two-Step Cost](../11-trace-a-two-step-cost/README.md)
