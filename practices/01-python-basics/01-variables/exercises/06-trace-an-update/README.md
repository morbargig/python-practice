# Trace an Update

| | |
| --- | --- |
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

The form below uses a different score. Your trace uses 10.

```text
score = 1
score = 6
print = 6
```

## Input

There is no input. The score is 10.

Do not call `input()`.

## Output

Print three lines. Use the same labels as the form.

Print only the result. Do not return it.

## Examples

No sample output is given for this task. Compute the output by hand.

## Restrictions

- Print both values of `score`.

## Edge cases

- The second `score` line is 15, not 10.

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
python -m pytest practices/01-python-basics/01-variables/exercises/06-trace-an-update
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).
