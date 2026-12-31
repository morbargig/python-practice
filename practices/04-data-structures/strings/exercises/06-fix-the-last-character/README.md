# Fix the Last Character

Data Structures · Find and fix a bug · Intermediate

| | |
| --- | --- |
| Subject | Strings |
| Exercise ID | `py.m04.str.d01` |
| Activity | Find and fix a bug |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Read the last character with the last index. |
| Prerequisites | py.m04.str.c01 |

## Task

Read `buggy.py`. The program should print the last character of a string with at least one character. It stops with an error.

Write the fixed program in `exercise.py`.

## Input

Line 1 is the string. The string has at least one character.

Call `input()` with no message inside the parentheses.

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

- Print the last character.
- Do not use a list.
- Do not add a library.
- Do not use a negative index in this exercise.

## Edge cases

- A one-character string prints that character.
- `len(word)` is not an index in `word`.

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

- Read the index used in `buggy.py`.
- The last index is one less than the length.

</details>

## Where you write

Edit `exercise.py`. Write the fixed program inside `main()`. Leave `buggy.py` as the broken example.

## How to submit

The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/04-data-structures/strings/exercises/06-fix-the-last-character
```

A test failure names the check, the expected lines, the printed lines, a hint, and a page to review.

## Common mistakes

- The length is still used as the index.
- The first character is printed.
- The whole string is printed.

The subject page is [README.md](../../README.md).

---

Previous: [Complete the Last Index](../05-complete-the-last-index/README.md) · Next: [Print Each Character](../07-print-each-character/README.md)
