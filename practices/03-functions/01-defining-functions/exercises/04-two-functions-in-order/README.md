# Two Functions in Order

Defining Functions · Write code · Easy

| | |
| --- | --- |
| Subject | Defining Functions |
| Exercise ID | `py.m03.def.e03` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Call two functions in a chosen order. |
| Prerequisites | py.m03.def.e02 |

## Task

Define `print_open` above `main`. It prints `Open`.

Define `print_close` above `main`. It prints `Close`.

From `main`, call `print_open`, then call `print_close`.

The order of the calls is the order of the lines. The order of the `def` lines is not the order of the work.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print `Open`, then `Close`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

The program reads no input.

Output:

```text
Open
Close
```

## Restrictions

- Do not pass a value into a function. The parentheses stay empty.
- Do not use a list.
- Do not add a library.
- Do not return a value.

## Edge cases

- `Close` comes after `Open`.
- Each function prints one line.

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

- Write two functions.
- Call them from top to bottom inside `main`.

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
python -m pytest practices/03-functions/01-defining-functions/exercises/04-two-functions-in-order
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Call a Function Twice](../03-call-a-function-twice/README.md) · Next: [Trace the Calls](../05-trace-the-calls/README.md)
