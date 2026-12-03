# 06 — Convert Minutes to Seconds

| | |
| --- | --- |
| Exercise ID | `py.l01.e06` |
| Difficulty | Intermediate |
| Learning objective | Multiply a time amount by 60. |
| Prerequisites | py.l01.e05 |

## Task

Read a number of minutes. The number is a whole number and is not negative. Print the same time in seconds.

## Input

One line. The line is the number of minutes.

Call `input()` with no message inside the parentheses.

## Output

Print one integer. It is the number of seconds.

Print only the result.

## Examples

### Example 1

Input:

```text
2
```

Output:

```text
120
```

### Example 2

Input:

```text
0
```

Output:

```text
0
```

## Restrictions

- One minute is 60 seconds.
- Do not use a loop.
- Do not import a time library.

## Edge cases

- 0 minutes is 0 seconds.
- 90 minutes is 5400 seconds.

## Steps

1. Read the task.
2. Name the input.
3. Name the output.
4. Write the steps in words before you write code.
5. Write the code inside `main`.
6. Run the examples.
7. Check the edge cases.

## Hints

- Multiply the minutes by 60.

## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
pytest practices/lesson-01/06-minutes-to-seconds
```

The study guide is [study-guide.md](../../../curriculum/modules/py.l01-variables-io/study-guide.md).
