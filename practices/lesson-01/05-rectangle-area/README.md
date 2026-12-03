# 05 — Calculate Rectangle Area

| | |
| --- | --- |
| Exercise ID | `py.l01.e05` |
| Difficulty | Intermediate |
| Learning objective | Multiply two integers from input. |
| Prerequisites | py.l01.e03 |

## Task

Read the length and the width of a rectangle. Both are whole numbers and are not negative. Print the area.

## Input

Line 1 is the length. Line 2 is the width.

Call `input()` with no message inside the parentheses.

## Output

Print one integer. The area is length times width.

Print only the result.

## Examples

### Example 1

Input:

```text
4
6
```

Output:

```text
24
```

### Example 2

Input:

```text
7
1
```

Output:

```text
7
```

## Restrictions

- Use * for multiplication.
- Do not use a list or a loop.

## Edge cases

- A side can be 0. The area is then 0.

## Steps

1. Read the task.
2. Name the input.
3. Name the output.
4. Write the steps in words before you write code.
5. Write the code inside `main`.
6. Run the examples.
7. Check the edge cases.

## Hints

- Area means length times width.

## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
pytest practices/lesson-01/05-rectangle-area
```

The study guide is [study-guide.md](../../../curriculum/modules/py.l01-variables-io/study-guide.md).
