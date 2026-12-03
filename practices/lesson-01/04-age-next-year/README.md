# 04 — Calculate Age Next Year

| | |
| --- | --- |
| Exercise ID | `py.l01.e04` |
| Difficulty | Easy |
| Learning objective | Read one integer and add 1. |
| Prerequisites | py.l01.e03 |

## Task

Read one age. The age is a whole number and is not negative. Print the age next year.

## Input

One line. The line is the age.

Call `input()` with no message inside the parentheses.

## Output

Print one integer. It is the age plus 1.

Print only the result.

## Examples

### Example 1

Input:

```text
17
```

Output:

```text
18
```

### Example 2

Input:

```text
0
```

Output:

```text
1
```

## Restrictions

- Use int().
- Do not use a list or a loop.

## Edge cases

- Age 0 is valid. Next year is 1.
- Age 64. Next year is 65.

## Steps

1. Read the task.
2. Name the input.
3. Name the output.
4. Write the steps in words before you write code.
5. Write the code inside `main`.
6. Run the examples.
7. Check the edge cases.

## Hints

- Next year means add 1.

## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
pytest practices/lesson-01/04-age-next-year
```

The study guide is [study-guide.md](../../../curriculum/modules/py.l01-variables-io/study-guide.md).
