# 14 — Predict 125 Seconds

| | |
| --- | --- |
| Exercise ID | `py.l01.p04` |
| Activity | Predict the output |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Predict a time split that is not the worked example. |
| Prerequisites | The study guide diagram for hours, minutes, and seconds. |

## Task

Read this program. The numbers are not the 4000 second example. Predict the printed line.

```python
seconds = 125
hours = seconds // 3600
left = seconds % 3600
minutes = left // 60
rest = left % 60
print(hours, minutes, rest)
```

## Input

The program reads no input.

Do not call `input()`.

## Output

Print one line of three integers separated by one space.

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

- Write the leftover after the hours step before you find the minutes.

## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
pytest practices/lesson-01/14-predict-125-seconds
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../curriculum/modules/py.l01-variables-io/study-guide.md).
