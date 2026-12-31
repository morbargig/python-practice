# Build a New String Without Spaces

Data Structures · Write code · Advanced

| | |
| --- | --- |
| Subject | Strings |
| Exercise ID | `py.m04.str.e05` |
| Activity | Write code |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Build a new string and leave the original string unchanged. |
| Prerequisites | py.m04.str.e04 |

## Task

Read one line of text. Build a new string that keeps every character except the space character. Print the new string.

The original line stays as it was. Do not print the original line.

## Input

Line 1 is the text. The line may be empty. The line may contain spaces.

Call `input()` with no message inside the parentheses.

## Output

Print one line: the new string without spaces.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
a b c
```

Output:

```text
abc
```

### Example 2

Input:

```text
code
```

Output:

```text
code
```

### Example 3

Input:

```text
a  b
```

Output:

```text
ab
```

## Restrictions

- Build a new string. Start with `""`.
- Add a character with `+` when it is not a space.
- Do not change the original string in place.
- Do not use a list.
- Do not add a library.
- Do not use a string method that removes spaces for you.

## Edge cases

- A line with no spaces prints the same characters.
- A line of only spaces prints an empty line.
- An empty line prints an empty line.
- Two spaces in a row are both left out.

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

- Walk each character.
- Add the character to the new string when it is not `" "`.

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
python -m pytest practices/04-data-structures/strings/exercises/09-build-without-spaces
```

A test failure names the check, the expected lines, the printed lines, a hint, and a page to review.

## Common mistakes

- The original line is printed.
- Spaces stay in the new string.
- The new string starts as a missing value instead of `""`.

The subject page is [README.md](../../README.md).

---

Previous: [Count a Letter](../08-count-a-letter/README.md) · Next: [Explain Index and Character](../10-explain-index-and-character/README.md)
