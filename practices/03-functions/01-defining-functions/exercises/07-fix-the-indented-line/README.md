# Fix the Indented Line

Defining Functions · Find and fix a bug · Intermediate

| | |
| --- | --- |
| Subject | Defining Functions |
| Exercise ID | `py.m03.def.d01` |
| Activity | Find and fix a bug |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Put both printed lines inside the function. |
| Prerequisites | py.m03.def.c01 |

## Task

`print_steps` should print `Ready` and then `Go` when `main` calls it.

Read `buggy.py`. One print line is not indented under `def`, so it runs when Python reads the file.

Write the fixed program in `exercise.py`. `main` calls `print_steps` once.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print `Ready`, then `Go`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

The program reads no input.

Output:

```text
Ready
Go
```

## Restrictions

- Both lines belong to `print_steps`.
- Do not pass a value into a function. The parentheses stay empty.
- Do not use a list.
- Do not add a library.
- Do not return a value.

## Edge cases

- `Go` must not print before the call.
- One call prints both lines, in that order.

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

- Indent the line that should wait for the call.
- A line at the left margin is not part of the function.

</details>

## How to submit

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/01-defining-functions/exercises/07-fix-the-indented-line
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Add the Call](../06-add-the-call/README.md) · Next: [Read Inside the Function](../08-read-inside-the-function/README.md)
