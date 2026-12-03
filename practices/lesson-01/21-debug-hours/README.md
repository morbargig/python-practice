# 21 — Fix the Time Split

| | |
| --- | --- |
| Exercise ID | `py.l01.d03` |
| Activity | Find and fix a bug |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Replace float division where the task needs whole groups. |
| Prerequisites | py.l01.e07 |

## Task

This program should print hours, minutes, and seconds as integers. The minutes and the seconds must be from 0 to 59. The same program is in `buggy.py`.

```python
total = int(input())
hours = total / 3600
left = total % 3600
minutes = left / 60
seconds = left % 60
print(hours, minutes, seconds)
```

For 3723 seconds it does not print `1 2 3`. Write a fixed program in `exercise.py`.

## Input

One line. The line is a whole number of seconds and is not negative.

Call `input()` with no message inside the parentheses.

## Output

Print hours, minutes, and seconds on one line, separated by one space.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
3723
```

Output:

```text
1 2 3
```
### Example 2

Input:

```text
4000
```

Output:

```text
1 6 40
```

## Restrictions

- One hour is 3600 seconds. One minute is 60 seconds.
- Do not use a loop.

## Edge cases

- 3600 seconds is 1 0 0.
- 59 seconds is 0 0 59.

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

- Look at `/` and `//`. Whole groups need `//`.

## Buggy program

Read `buggy.py`. You can run it from this folder:

```bash
python buggy.py
```

Write the fixed program in `exercise.py`. The unfinished `main` raises `NotImplementedError`.

## Test

From the repository root:

```bash
pytest practices/lesson-01/21-debug-hours
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../curriculum/modules/py.l01-variables-io/study-guide.md).
