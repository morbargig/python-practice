# 07 — Convert Seconds to Hours, Minutes and Seconds

Integer Division and Remainder · Write code · Advanced

| | |
| --- | --- |
| Subject | Integer Division and Remainder |
| Exercise ID | `py.l01.e07` |
| Activity | Write code |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Use // and % to split one amount into larger units. |
| Prerequisites | py.l01.e06 and py.l01.c03 |

## Task

Read a number of seconds. The number is a whole number and is not negative. Print the same time as hours, minutes, and seconds.

## Input

One line. The line is the total number of seconds.

Call `input()` with no message inside the parentheses.

## Output

Print three lines: `hours`, `minutes`, and `seconds`. Use one `print` for the name and the value. Store those results in `hours`, `minutes`, and `seconds`. The check reads those names. Minutes and seconds are from 0 to 59.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
0
```

Output:

```text
hours 0
minutes 0
seconds 0
```
### Example 2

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

## Restrictions

- One hour is 3600 seconds. One minute is 60 seconds.
- // divides and keeps the whole number of groups.
- % keeps what is left.
- Do not use a loop.
- Do not import a time library.

## Edge cases

- Less than one minute, such as 59. The minutes are 0 and the seconds are 59.
- An exact hour, such as 3600. The minutes and the seconds are 0.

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

- First find how many whole hours fit into the seconds.
- Use the leftover seconds to find the minutes.
- The last leftover is the seconds that remain.
- A worked diagram is in the study guide.

</details>

## How to submit

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/01-python-basics/06-integer-division/exercises/01-seconds-to-hours
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../study-guide.md).

---

Previous: [14 — Predict 125 Seconds](../04-predict-125-seconds/README.md) · Next: [21 — Fix the Time Split](../08-debug-hours/README.md)
