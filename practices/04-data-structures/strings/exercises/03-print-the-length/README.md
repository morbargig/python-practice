# Print the Length

Data Structures · Write code · Easy

| | |
| --- | --- |
| Subject | Strings |
| Exercise ID | `py.m04.str.e02` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Print how many characters a string has. |
| Prerequisites | py.m04.str.e01 |

## Task

Read one string. Print its length.

The string may be empty. An empty line is a string with length `0`.

## Input

Line 1 is the string. The line may be empty.

Call `input()` with no message inside the parentheses.

## Output

Print one line: the length.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
code
```

Output:

```text
4
```

### Example 2

Input:

```text
a
```

Output:

```text
1
```

### Example 3

Input:

An empty line.

Output:

```text
0
```

## Restrictions

- Use `len()`.
- Do not use a list.
- Do not add a library.

## Edge cases

- A one-character string has length `1`.
- An empty string has length `0`.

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

- `len(word)` is a number.
- An empty string is still a string.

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
python -m pytest practices/04-data-structures/strings/exercises/03-print-the-length
```

A test failure names the check, the expected lines, the printed lines, a hint, and a page to review.

## Common mistakes

- The string is printed instead of the length.
- An empty line is treated as missing input.
- The last index is printed instead of the length.

The subject page is [README.md](../../README.md).

---

Previous: [Print the First Character](../02-print-the-first-character/README.md) · Next: [Trace a Walk Through a Word](../04-trace-a-walk/README.md)
