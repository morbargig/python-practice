# Trace a Two-Step Cost

| | |
| --- | --- |
| Exercise ID | `py.m01.ar.t01` |
| Activity | Trace table |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Trace a price, a count, and their product. |
| Prerequisites | py.l01.e05 |

## Task

Trace this algorithm by hand.

1. Store 8 in `price`.
2. Store 3 in `count`.
3. Store `price * count` in `cost`.

The form below uses different numbers. Your trace uses 8 and 3.

```text
price = 2
count = 2
cost = 4
```

## Input

There is no input.

Do not call `input()`.

## Output

Print three lines. Use the same labels as the form.

Print only the result. Do not return it.

## Examples

No sample output is given for this task. Compute the output by hand.

## Restrictions

- Print each name when it gets a value.

## Edge cases

- `cost` is 24, not 8 or 3.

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

## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/01-python-basics/05-arithmetic/exercises/11-trace-a-two-step-cost
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).
