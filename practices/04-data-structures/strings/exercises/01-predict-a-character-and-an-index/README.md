# Predict a Character and an Index

Data Structures · Predict the output · Beginner

| | |
| --- | --- |
| Subject | Strings |
| Exercise ID | `py.m04.str.p01` |
| Activity | Predict the output |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Predict the printed character, length, and last character. |
| Prerequisites | py.m02.for.e01, py.m01.tc.e01 |

## Task

Read this program. Do not copy it into `exercise.py`. Predict what it prints. Print only that output.

```python
word = "code"
print(word[0])
print(len(word))
print(word[3])
```

`word[0]` is a character. `0` is an index.

A shorter check, so you can see the shape. It is not the program above.

```python
print("a"[0])
```

That program prints `a`.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print the same lines the program would print.

## Examples

### Example 1

Input:

The program reads no input.

Output:

Compute the lines by hand. This page does not show the output of the program in the task.

### Example 2

Input:

The program reads no input.

A program that only prints `"a"[0]` prints:

```text
a
```

That is not the output of this exercise.

## Restrictions

- Work by hand before you run the shown program.
- Do not copy the shown program into `exercise.py`.
- Do not use a list.
- Do not add a library.

## Edge cases

- The first index is `0`, not `1`.
- The last index of `"code"` is `3`.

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

- Write the first character first.
- Then write the length.
- Then write the character at index `3`.

</details>

## Where you write

Edit `exercise.py`. Write the predicted lines inside `main()`. Leave the last lines that call `main()`.

Do not change the file name.

## How to submit

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/04-data-structures/strings/exercises/01-predict-a-character-and-an-index
```

A test failure names the check, the expected lines, the printed lines, a hint, and a page to review.

## Common mistakes

- `raise NotImplementedError` is still inside `main()`.
- The indexes are printed instead of the characters.
- The first character is taken from index `1`.

The subject page is [README.md](../../README.md).

---

Previous: Start · Next: [Print the First Character](../02-print-the-first-character/README.md)
