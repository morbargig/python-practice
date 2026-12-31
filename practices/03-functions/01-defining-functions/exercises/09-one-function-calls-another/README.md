# One Function Calls Another

Defining Functions · Write code · Intermediate

| | |
| --- | --- |
| Subject | Defining Functions |
| Exercise ID | `py.m03.def.e05` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Call one function from inside another function. |
| Prerequisites | py.m03.def.e04 |

## Task

Define `print_label` above `main`. It prints `Label`.

Define `print_card` above `main`. It calls `print_label`, then prints `Name`.

`main` calls only `print_card`. Do not call `print_label` from `main`.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print `Label`, then `Name`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

The program reads no input.

Output:

```text
Label
Name
```

## Restrictions

- `print_card` makes the call to `print_label`.
- Do not pass a value into a function. The parentheses stay empty.
- Do not use a list.
- Do not add a library.
- Do not return a value.

## Edge cases

- `Name` comes after `Label`.
- `main` does not print either word itself.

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

- A function can call another function.
- The caller waits until that call finishes.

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
python -m pytest practices/03-functions/01-defining-functions/exercises/09-one-function-calls-another
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Read Inside the Function](../08-read-inside-the-function/README.md) · Next: [Repeat a Block](../10-repeat-a-block/README.md)
