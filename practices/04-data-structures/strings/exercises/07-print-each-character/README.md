# Print Each Character

Data Structures · Write code · Easy

| | |
| --- | --- |
| Subject | Strings |
| Exercise ID | `py.m04.str.e03` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Walk the characters of a string with a loop. |
| Prerequisites | py.m04.str.d01 |

## Task

Read one string. Print each character on its own line, in order.

If the string is empty, print no lines.

## Input

Line 1 is the string. The line may be empty.

Call `input()` with no message inside the parentheses.

## Output

Print one character per line, or no lines.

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
o
d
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

### Example 3

Input:

An empty line.

Output:

No lines.

## Restrictions

- Use a `for` loop.
- Do not use a list.
- Do not add a library.
- Do not print the whole string on one line.

## Edge cases

- A one-character string prints one line.
- An empty string prints no lines.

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

- A `for` loop can visit each character.
- An empty string has no characters to print.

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
python -m pytest practices/04-data-structures/strings/exercises/07-print-each-character
```

A test failure names the check, the expected lines, the printed lines, a hint, and a page to review.

## Common mistakes

- The whole string is printed on one line.
- The characters are printed in reverse order.
- An empty string prints a blank line.

The subject page is [README.md](../../README.md).

---

Previous: [Fix the Last Character](../06-fix-the-last-character/README.md) · Next: [Count a Letter](../08-count-a-letter/README.md)
