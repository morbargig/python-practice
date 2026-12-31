# 21 — Fix the Time Split

Integer Division and Remainder · Find and fix a bug · Advanced

| | |
| --- | --- |
| Subject | Integer Division and Remainder |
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
print("hours", hours)
print("minutes", minutes)
print("seconds", seconds)
```

For 3723 seconds the hours and the minutes are wrong, because `/` keeps a fraction. The seconds line can already be an integer. The bug is `/` where the task needs `//`. Write a fixed program in `exercise.py`.

## Input

One line. The line is a whole number of seconds and is not negative.

Call `input()` with no message inside the parentheses.

## Output

Print three lines: `hours`, `minutes`, and `seconds`. Use one `print` for the name and the value. Do not join them with `+`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
3723
```

Output:

```text
hours 1
minutes 2
seconds 3
```
### Example 2

Input:

```text
4000
```

Output:

```text
hours 1
minutes 6
seconds 40
```

## Restrictions

- One hour is 3600 seconds. One minute is 60 seconds.
- Do not use a loop.

## Edge cases

- 3600 seconds has 1 hour and 0 minutes.
- 59 seconds has 0 hours and 0 minutes.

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

<details>
<summary>Show a hint</summary>

- Look at `/` and `//`. Whole groups need `//`.

</details>

## Buggy program

Read `buggy.py`. You can run it from this folder:

```bash
python buggy.py
```

Write the fixed program in `exercise.py`. The unfinished `main` raises `NotImplementedError`.

## Test

From the repository root:

```bash
python -m pytest practices/01-python-basics/06-integer-division/exercises/08-debug-hours
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../study-guide.md).

---

Previous: [07 — Convert Seconds to Hours, Minutes and Seconds](../01-seconds-to-hours/README.md) · Next: [09 — Calculate an Average](../../../05-arithmetic/exercises/05-calculate-an-average/README.md)
