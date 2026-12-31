# Word Report

Data Structures · Combined challenge · Challenge

| | |
| --- | --- |
| Subject | Strings |
| Exercise ID | `py.m04.str.m01` |
| Activity | Combined challenge |
| Difficulty | Challenge |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Join length, first character, last character, and a reversed string. |
| Prerequisites | py.m04.str.e06, py.m04.str.w01 |

## Task

Join ideas from this subject.

Read one word. The word has at least one character. Print four lines:

1. The length.
2. The first character.
3. The last character.
4. The reversed word, built as a new string.

## Input

Line 1 is the word. The word has at least one character.

Call `input()` with no message inside the parentheses.

## Output

Print four lines, in the order named in the task.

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
c
e
edoc
```

### Example 2

Input:

```text
a
```

Output:

```text
1
a
a
a
```

### Example 3

Input:

```text
noon
```

Output:

```text
4
n
n
noon
```

## Restrictions

- Print the four lines in the named order.
- Build the reversed word as a new string.
- Do not use a list.
- Do not add a library.
- Do not reverse the word with a slice.

## Edge cases

- A one-character word uses that character as both the first character and the last character.
- A word whose reverse equals the original still prints the reversed line.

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

- Print the length first.
- The last index is `len(word) - 1`.
- Build the reversed word after you print the ends.

</details>

## Where you write

Edit `exercise.py`. Write the program inside `main()`. Leave the last lines that call `main()`.

## How to submit

The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/04-data-structures/strings/exercises/12-word-report
```

A test failure names the check, the expected lines, the printed lines, a hint, and a page to review.

## Common mistakes

- The four lines are printed in a different order.
- The last character uses `len(word)` as the index.
- The original word is printed instead of the reversed word.

The subject page is [README.md](../../README.md).

---

Previous: [Reverse a Word](../11-reverse-a-word/README.md) · Next: End
