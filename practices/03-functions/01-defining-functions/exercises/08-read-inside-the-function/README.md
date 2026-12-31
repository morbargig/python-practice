# Read Inside the Function

Defining Functions · Write code · Intermediate

| | |
| --- | --- |
| Subject | Defining Functions |
| Exercise ID | `py.m03.def.e04` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Keep the read and the print together inside one function. |
| Prerequisites | py.m03.def.d01 |

## Task

Define `print_double` above `main`. The function reads one integer and prints that integer times 2.

`main` only calls `print_double`. Do not read the integer in `main`. Do not pass the integer into the function.

## Input

Line 1 is an integer. It may be negative.

Call `input()` with no message inside the parentheses.

## Output

Print one integer: the input times 2.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
6
```

Output:

```text
12
```

### Example 2

Input:

```text
-4
```

Output:

```text
-8
```

## Restrictions

- The read and the print both belong to `print_double`.
- Do not pass a value into a function. The parentheses stay empty.
- Do not use a list.
- Do not add a library.
- Do not return a value.

## Edge cases

- 0 prints 0.
- A negative integer prints a negative result.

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

- `int(input())` reads one whole number.
- Multiply by 2, then print.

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
python -m pytest practices/03-functions/01-defining-functions/exercises/08-read-inside-the-function
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Fix the Indented Line](../07-fix-the-indented-line/README.md) · Next: [One Function Calls Another](../09-one-function-calls-another/README.md)
