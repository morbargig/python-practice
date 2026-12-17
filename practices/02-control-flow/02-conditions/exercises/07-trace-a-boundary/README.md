# Trace a Boundary

| | |
| --- | --- |
| Exercise ID | `py.m02.cond.t01` |
| Activity | Trace table |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Trace a condition when the value is equal to the boundary. |
| Prerequisites | py.m02.cond.e04 |

## Task

Trace this program for score 60.

```python
score = 60
if score >= 60:
    label = "Pass"
else:
    label = "Fail"
print(label)
```

Print a line for `score`, a line for `label`, and a line for the printed word.

A score of 40 uses the other branch:

```text
score = 40
label = Fail
print = Fail
```

## Input

There is no input. The score is 60.

Do not call `input()`.

## Output

Print three lines. Use the labels `score`, `label`, and `print`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

The program reads no input.

Output:

```text
score = 40
label = Fail
print = Fail
```

### Example 2

Input:

The program reads no input.

Output:

```text
score = 75
label = Pass
print = Pass
```

## Restrictions

- Print the trace. Do not print only the final word.
- Do not use a list.

## Edge cases

- 60 is included by `>=`.
- The else branch does not run.

## Steps

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Design the algorithm. An algorithm is the steps that turn the input into the output.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution in your own words.

## Hints

- Test `60 >= 60` first.
- That test is True, so the label is Pass.

## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/02-control-flow/02-conditions/exercises/07-trace-a-boundary
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).
