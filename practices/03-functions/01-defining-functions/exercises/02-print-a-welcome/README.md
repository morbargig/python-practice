# Print a Welcome

Defining Functions · Write code · Beginner

| | |
| --- | --- |
| Subject | Defining Functions |
| Exercise ID | `py.m03.def.e01` |
| Activity | Write code |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Define one function and call it once. |
| Prerequisites | py.m03.def.p01 |

## Task

Define `print_welcome` above `main`. The function prints `Welcome`.

Call `print_welcome` once from `main`.

Do not print `Welcome` from `main`. The call does that work.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print one line: `Welcome`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

The program reads no input.

Output:

```text
Welcome
```

## Restrictions

- Do not pass a value into a function. The parentheses stay empty.
- Do not use a list.
- Do not add a library.
- Do not return a value.

## Edge cases

- The function is defined and also called.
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

- `def` names the function.
- The call needs parentheses.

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
python -m pytest practices/03-functions/01-defining-functions/exercises/02-print-a-welcome
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Predict Two Calls](../01-predict-two-calls/README.md) · Next: [Call a Function Twice](../03-call-a-function-twice/README.md)
