# 03 — Add Two Numbers

| | |
| --- | --- |
| Exercise ID | `py.l01.e03` |
| Difficulty | Easy |
| Learning objective | Convert input to integers and add the values. |
| Prerequisites | py.l01.e02 |

## Task

Read two integers. Each integer is on its own line. Print their sum.

## Input

Line 1 is the first integer. Line 2 is the second integer. A value may be negative or zero.

Call `input()` with no message inside the parentheses.

## Output

Print the sum as one integer.

Print only the result.

## Examples

### Example 1

Input:

```text
8
3
```

Output:

```text
11
```

### Example 2

Input:

```text
-2
5
```

Output:

```text
3
```

## Restrictions

- Use int() on each line from input().
- Do not use a list.
- Do not use a loop.
- Do not use sum().

## Edge cases

- 0 and 0. The sum is 0.
- -4 and -6. The sum is -10.

## Steps

1. Read the task.
2. Name the input.
3. Name the output.
4. Write the steps in words before you write code.
5. Write the code inside `main`.
6. Run the examples.
7. Check the edge cases.

## Hints

- input() returns a string. int() turns that string into an integer.
- The string "8" plus the string "3" is "83". The integer 8 plus the integer 3 is 11.

## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
pytest practices/lesson-01/03-add-two-numbers
```

The study guide is [study-guide.md](../../../curriculum/modules/py.l01-variables-io/study-guide.md).
