# Repeat a Block

Defining Functions · Write code · Advanced

| | |
| --- | --- |
| Subject | Defining Functions |
| Exercise ID | `py.m03.def.e06` |
| Activity | Write code |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Call one function once for each value in a count. |
| Prerequisites | py.m03.def.e05 |

## Task

Define `print_stars` above `main`. It prints `***`. It does not read input.

`main` reads one integer, `n`. Call `print_stars` once for each integer from 1 through `n`.

If `n` is less than 1, print no lines. Do not pass `n` into the function. Use a loop you already know.

## Input

Line 1 is an integer.

Call `input()` with no message inside the parentheses.

## Output

Print `***` once on each line, `n` times. Print no lines when `n` is less than 1.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
3
```

Output:

```text
***
***
***
```

### Example 2

Input:

```text
1
```

Output:

```text
***
```

## Restrictions

- `print_stars` prints one line and does not read.
- The loop that counts the calls belongs in `main`.
- Do not pass a value into a function. The parentheses stay empty.
- Do not use a list.
- Do not add a library.
- Do not return a value.

## Edge cases

- `n` equal to 0 prints no lines.
- A negative `n` prints no lines.
- `n` equal to 1 prints one line.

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

- A count of 3 needs three calls.
- Do not put the three stars on one line.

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
python -m pytest practices/03-functions/01-defining-functions/exercises/10-repeat-a-block
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [One Function Calls Another](../09-one-function-calls-another/README.md) · Next: [Explain Define and Call](../11-explain-define-and-call/README.md)
