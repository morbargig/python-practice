# 17 — Trace 5000 Seconds

| | |
| --- | --- |
| Exercise ID | `py.l01.t02` |
| Activity | Trace table |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Record every leftover while splitting 5000 seconds. |
| Prerequisites | The study guide diagram. Do this before py.l01.e07. |

## Task

Trace 5000 seconds by hand.

1. Store 5000 in `total_seconds`.
2. Store the whole hours in `hours`.
3. Store the leftover after the hours in `left`.
4. Store the whole minutes in `minutes`.
5. Store the leftover seconds in `seconds`.

This form uses 60 seconds. Your trace uses 5000 seconds.

```text
total_seconds = 60
hours = 0
left = 60
minutes = 1
seconds = 0
```

## Input

There is no input. The amount is 5000 seconds.

Do not call `input()`.

## Output

Print five lines with those labels.

Print only the result. Do not return it.

## Examples

No sample output is given for this task. Compute the output by hand. The task shows the program or the line labels.

## Restrictions

- One hour is 3600 seconds. One minute is 60 seconds.
- Minutes and seconds must be from 0 to 59.

## Edge cases

- 5000 is more than one hour and less than two hours.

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

- Do not start the minutes from 5000. Start them from the leftover.

## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
pytest practices/lesson-01/17-trace-5000-seconds
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../curriculum/modules/py.l01-variables-io/study-guide.md).
