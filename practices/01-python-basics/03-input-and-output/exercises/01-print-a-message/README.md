# 01 — Print a Message

Python Basics · Write code · Beginner

| | |
| --- | --- |
| Exercise ID | `py.l01.e01` |
| Subject | Input and output |
| Activity | Write code |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Use print() to show one exact line. |
| Prerequisites | None. Start here. |

> [!NOTE]
> Print and return are different. This program prints the result. It does not return a value.

## Task

Print this line: Hello, Python

## Input

This program reads no input.

Do not call `input()`.

## Output

Print one line. The line is Hello, Python

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
(no input)
```

Output:

```text
Hello, Python
```

## Restrictions

- Use print().
- Do not call input().
- Do not import a library.

## Edge cases

- The comma and the capital letters must match.
- Do not print a second line.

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

- print writes one line and then ends the line.
- The text must be inside quotes.

</details>

## How to submit

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

Keep the file name `exercise.py`.

## Test

From the repository root:

```bash
python -m pytest practices/01-python-basics/03-input-and-output/exercises/01-print-a-message
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../study-guide.md).

---

Previous: Start of Python Basics · Next: [Print Four Types](../../../02-data-types/exercises/01-print-four-types/README.md)
