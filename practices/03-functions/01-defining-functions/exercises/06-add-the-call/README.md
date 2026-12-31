# Add the Call

Defining Functions · Complete the code · Easy

| | |
| --- | --- |
| Subject | Defining Functions |
| Exercise ID | `py.m03.def.c01` |
| Activity | Complete the code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Call a function that is already defined. |
| Prerequisites | py.m03.def.t01 |

## Task

`print_ready` is already defined in `exercise.py`. It prints `Ready`, then `Set`.

`main` does not call it yet. Add one call in `main`.

Do not change the lines inside `print_ready`.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print `Ready`, then `Set`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

The program reads no input.

Output:

```text
Ready
Set
```

## Restrictions

- Do not copy the print lines into `main`.
- Do not pass a value into a function. The parentheses stay empty.
- Do not use a list.
- Do not add a library.
- Do not return a value.

## Edge cases

- A definition without a call prints nothing.
- One call prints both lines.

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

- The call is the function name and parentheses.
- Put the call where `main` raises `NotImplementedError`.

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
python -m pytest practices/03-functions/01-defining-functions/exercises/06-add-the-call
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Trace the Calls](../05-trace-the-calls/README.md) · Next: [Fix the Indented Line](../07-fix-the-indented-line/README.md)
