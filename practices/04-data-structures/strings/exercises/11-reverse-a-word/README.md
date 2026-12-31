# Reverse a Word

Data Structures · Write code · Advanced

| | |
| --- | --- |
| Subject | Strings |
| Exercise ID | `py.m04.str.e06` |
| Activity | Write code |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Build a new string with the characters in reverse order. |
| Prerequisites | py.m04.str.e05 |

## Task

Read one word. Build a new string with the characters in reverse order. Print the new string.

The original word stays as it was.

## Input

Line 1 is the word. The line may be empty.

Call `input()` with no message inside the parentheses.

## Output

Print one line: the reversed word.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
code
```

Output:

```text
edoc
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

An empty line.

## Restrictions

- Build a new string. Start with `""`.
- Walk the original characters. Add them in reverse order.
- Do not use a list.
- Do not add a library.
- Do not reverse the word with a slice.
- Do not use a string method that reverses for you.

## Edge cases

- A one-character word prints that character.
- An empty word prints an empty line.
- A word with two identical ends still reverses the middle.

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

- The last index is `len(word) - 1`.
- Walk from the last index down to `0`.
- Add each character to the new string.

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
python -m pytest practices/04-data-structures/strings/exercises/11-reverse-a-word
```

A test failure names the check, the expected lines, the printed lines, a hint, and a page to review.

## Common mistakes

- The original word is printed.
- The walk starts at the length instead of the last index.
- The characters are printed on separate lines.

The subject page is [README.md](../../README.md).

---

Previous: [Explain Index and Character](../10-explain-index-and-character/README.md) · Next: [Word Report](../12-word-report/README.md)
