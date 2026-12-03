# 07 — Convert Seconds to Hours, Minutes and Seconds

| | |
| --- | --- |
| Exercise ID | `py.l01.e07` |
| Difficulty | Exam Level |
| Learning objective | Use // and % to split one amount into larger units. |
| Prerequisites | py.l01.e06 and the study guide section on // and %. |

## Task

Read a number of seconds. The number is a whole number and is not negative. Print the same time as hours, minutes, and seconds.

## Input

One line. The line is the total number of seconds.

Call `input()` with no message inside the parentheses.

## Output

Print three integers on one line. Separate them with one space. The order is hours, then minutes, then seconds. Minutes and seconds are from 0 to 59.

Print only the result.

## Examples

### Example 1

Input:

```text
0
```

Output:

```text
0 0 0
```

### Example 2

Input:

```text
3723
```

Output:

```text
1 2 3
```

## Restrictions

- One hour is 3600 seconds. One minute is 60 seconds.
- // divides and keeps the whole number of groups.
- % keeps what is left.
- Do not use a loop.
- Do not import a time library.

## Edge cases

- Less than one minute, such as 59. The result is 0 0 59.
- An exact hour, such as 3600. The result is 1 0 0.

## Steps

1. Read the task.
2. Name the input.
3. Name the output.
4. Write the steps in words before you write code.
5. Write the code inside `main`.
6. Run the examples.
7. Check the edge cases.

## Hints

- First find how many whole hours fit into the seconds.
- Use the leftover seconds to find the minutes.
- The last leftover is the seconds that remain.

## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
pytest practices/lesson-01/07-seconds-to-hours
```

The study guide is [study-guide.md](../../../curriculum/modules/py.l01-variables-io/study-guide.md).
