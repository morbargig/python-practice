# Complete the Last Index

Data Structures · Complete the code · Easy

| | |
| --- | --- |
| Subject | Strings |
| Exercise ID | `py.m04.str.c01` |
| Activity | Complete the code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Use the last index to read the last character. |
| Prerequisites | py.m04.str.t01 |

## Task

The program is already started in `exercise.py`. It reads a string with at least one character. It stores the last index in `last_index`.

The program does not print the last character yet. Write the missing print.

Do not change the line that stores `last_index`.

## Input

Line 1 is the string. The string has at least one character.

`exercise.py` already reads that line. Do not call `input()` again.

## Output

Print one line: the last character.

## Examples

### Example 1

Input:

```text
code
```

Output:

```text
e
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

- Keep the name `last_index`.
- Print `word[last_index]`.
- Do not use a list.
- Do not add a library.

## Edge cases

- A one-character string prints that character.
- The last index is `len(word) - 1`.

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

- `last_index` already holds the last position.
- Print the character at that index.

</details>

## Where you write

Edit `exercise.py`. Replace `raise NotImplementedError` with the missing print. Leave the other lines.

## How to submit

The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/04-data-structures/strings/exercises/05-complete-the-last-index
```

A test failure names the check, the expected lines, the printed lines, a hint, and a page to review.

## Common mistakes

- `last_index` is printed instead of the character.
- The first character is printed.
- The stored last index line is changed.

The subject page is [README.md](../../README.md).

---

Previous: [Trace a Walk Through a Word](../04-trace-a-walk/README.md) · Next: [Fix the Last Character](../06-fix-the-last-character/README.md)
