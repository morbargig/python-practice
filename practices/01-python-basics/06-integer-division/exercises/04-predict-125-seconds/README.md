# 14 — Predict 125 Seconds

Integer Division and Remainder · Predict the output · Advanced

| | |
| --- | --- |
| Subject | Integer Division and Remainder |
| Exercise ID | `py.l01.p04` |
| Activity | Predict the output |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Predict a time split that is not the worked example. |
| Prerequisites | The study guide diagram for hours, minutes, and seconds. |

## Task

Read this program. The numbers are not the 4000 second example. Predict the printed lines.

```python
seconds = 125
hours = seconds // 3600
left = seconds % 3600
minutes = left // 60
rest = left % 60
print("hours", hours)
print("minutes", minutes)
print("seconds", rest)
```

## Input

The program reads no input.

Do not call `input()`.

## Output

Print the three lines the program prints.

Print only the result. Do not return it.

## Examples

No sample output is given for this task. Compute the output by hand. The task shows the program or the line labels.

## Restrictions

- Trace each step by hand. Do not copy the program into exercise.py.

## Edge cases

- 125 is less than one hour, so the hours are 0.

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

- Write the leftover after the hours step before you find the minutes.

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
python -m pytest practices/01-python-basics/06-integer-division/exercises/04-predict-125-seconds
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../study-guide.md).

---

Previous: [17 — Trace 5000 Seconds](../06-trace-5000-seconds/README.md) · Next: [07 — Convert Seconds to Hours, Minutes and Seconds](../01-seconds-to-hours/README.md)
