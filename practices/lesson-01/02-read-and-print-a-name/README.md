# 02 — Read and Print a Name

| | |
| --- | --- |
| Exercise ID | `py.l01.e02` |
| Difficulty | Beginner |
| Learning objective | Read one string with input() and print it in a sentence. |
| Prerequisites | py.l01.e01 |

## Task

Read one name from one line. Print Hello, and then the name. Put a comma and one space after Hello.

## Input

One line. The line is the name. The name has no extra spaces.

Call `input()` with no message inside the parentheses.

## Output

One line in this form: Hello, Ada

Print only the result.

## Examples

### Example 1

Input:

```text
Ada
```

Output:

```text
Hello, Ada
```

### Example 2

Input:

```text
Noa
```

Output:

```text
Hello, Noa
```

## Restrictions

- Call input() with no message inside the parentheses.
- Do not convert the name to a number.
- Do not import a library.

## Edge cases

- A name can be one letter, such as A. The output is Hello, A
- Keep the comma and the space.

## Steps

1. Read the task.
2. Name the input.
3. Name the output.
4. Write the steps in words before you write code.
5. Write the code inside `main`.
6. Run the examples.
7. Check the edge cases.

## Hints

- input() gives you a string.
- You can join two strings with +.

## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
pytest practices/lesson-01/02-read-and-print-a-name
```

The study guide is [study-guide.md](../../../curriculum/modules/py.l01-variables-io/study-guide.md).
