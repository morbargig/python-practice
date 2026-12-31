# Fix an Input Prompt

Input and Output · Find and fix a bug · Easy

| | |
| --- | --- |
| Subject | Input and Output |
| Exercise ID | `py.m01.io.d01` |
| Activity | Find and fix a bug |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Call input() with empty parentheses. |
| Prerequisites | py.l01.e02 |

## Task

The program should read one name and print that name. The broken program puts a message inside `input()`. That message is printed too.

Read `buggy.py`. Write the fixed program in `exercise.py`.

## Input

One line. The line is the name.

Call `input()` with no message inside the parentheses.

## Output

Print one line. The line is the name only.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
Ada
```

Output:

```text
Ada
```

## Buggy program

The broken program is in `buggy.py`.

## Restrictions

- Call `input()` with no message inside the parentheses.

## Edge cases

- Do not print `Name:` before the name.

## Steps

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Divide the problem into small steps. An algorithm is those steps.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution in your own words.

## How to submit

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/01-python-basics/03-input-and-output/exercises/07-fix-an-input-prompt
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Read Two Lines](../06-read-two-lines/README.md) · Next: [03 — Add Two Numbers](../../../05-arithmetic/exercises/01-add-two-numbers/README.md)
