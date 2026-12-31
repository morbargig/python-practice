# Print the First Character

Data Structures · Write code · Beginner

| | |
| --- | --- |
| Subject | Strings |
| Exercise ID | `py.m04.str.e01` |
| Activity | Write code |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Read the first character of a string. |
| Prerequisites | py.m04.str.p01 |

## Task

Read one string. The string has at least one character. Print the first character.

## Input

Line 1 is the string.

Call `input()` with no message inside the parentheses.

## Output

Print one line: the first character.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
code
```

Output:

```text
c
```

### Example 2

Input:

```text
a
```

Output:

```text
a
```

## Restrictions

- Use index `0`.
- Do not use a list.
- Do not add a library.
- Do not print the whole string.

## Edge cases

- A one-character string prints that character.
- A string that starts with a digit prints that digit character.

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

- The first index is `0`.
- `word[0]` is a character.

</details>

## Where you write

Edit `exercise.py`. Write the program inside `main()`. Leave the last lines that call `main()`.

## How to submit

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/04-data-structures/strings/exercises/02-print-the-first-character
```

A test failure names the check, the expected lines, the printed lines, a hint, and a page to review.

## Common mistakes

- The whole string is printed.
- Index `1` is used.
- The index `0` is printed instead of the character.

The subject page is [README.md](../../README.md).

---

Previous: [Predict a Character and an Index](../01-predict-a-character-and-an-index/README.md) · Next: [Print the Length](../03-print-the-length/README.md)
