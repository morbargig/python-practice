# Predict Two Calls

Defining Functions · Predict the output · Beginner

| | |
| --- | --- |
| Subject | Defining Functions |
| Exercise ID | `py.m03.def.p01` |
| Activity | Predict the output |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Predict the lines printed by two calls. |
| Prerequisites | py.m02.nested-loops |

## Task

Read this program. Do not copy it into `exercise.py`. Predict what it prints. Print only that output.

```python
def show_bell():
    print("Ding")
    print("Dong")


def main():
    show_bell()
    show_bell()


if __name__ == "__main__":
    main()
```

Defining `show_bell` prints nothing. Each call prints both lines.

Two shorter checks, so you can see the shape. They are not the program above.

One call to `show_bell` prints `Ding` and then `Dong`.

A function that is defined and never called prints nothing. `print("Start")` in `main` still prints `Start`.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print the same lines the program would print.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

The program reads no input.

Output:

```text
Ding
Dong
Ding
Dong
```

### Example 2

Input:

The program reads no input.

A program that calls `show_bell` once prints:

```text
Ding
Dong
```

That is not the output of this exercise.

## Restrictions

- Work by hand before you run the shown program.
- Do not pass a value into a function. The parentheses stay empty.
- Do not use a list.
- Do not add a library.
- Do not return a value.

## Edge cases

- `def` does not print `Ding`.
- The second call prints `Ding` and `Dong` again.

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

- Write the lines of the first call.
- Then write the same lines for the second call.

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
python -m pytest practices/03-functions/01-defining-functions/exercises/01-predict-two-calls
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: Start · Next: [Print a Welcome](../02-print-a-welcome/README.md)
