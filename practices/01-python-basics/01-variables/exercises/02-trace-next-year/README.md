# 16 — Trace Age Next Year

| | |
| --- | --- |
| Exercise ID | `py.l01.t01` |
| Activity | Trace table |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Write each name and each value for a one-step calculation. |
| Prerequisites | py.l01.e04 |

## Task

Trace this algorithm by hand for age 17.

1. Store 17 in `age`.
2. Store `age + 1` in `next_age`.
3. Print `next_age`.

The form below uses age 4. Your program uses 17. Store the age in `age` and the next age in `next_age`. Print only `next_age`.

```python
age = 4
next_age = age + 1
print(next_age)
```

That program prints `5`. The check reads `age` and `next_age`. You do not call `locals()`.

## Input

There is no input. The age is 17.

Do not call `input()`.

## Output

Print one integer, the next age.

Print only the result. Do not return it.

## Examples

No sample output is given for this task. Compute the output by hand. The task shows the program or the line labels.

## Restrictions

- Use the names `age` and `next_age`.
- Print only the next age.

## Edge cases

- The printed value and `next_age` are the same number in this trace.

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

- Write one line each time a variable gets a value.

## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/01-python-basics/01-variables/exercises/02-trace-next-year
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../README.md).
