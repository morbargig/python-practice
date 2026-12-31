# Predict Print and Return

Parameters and Return · Predict the output · Beginner

| | |
| --- | --- |
| Subject | Parameters and Return |
| Exercise ID | `py.m03.param.p01` |
| Activity | Predict the output |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Predict the printed lines when one function returns and another function prints. |
| Prerequisites | py.m03.defining |

## Task

Read this program. Do not copy it into `exercise.py`. Predict what it prints. Print only that output.

```python
def add(left, right):
    return left + right


def show(text):
    print(text)


def main():
    show("Start")
    total = add(2, 3)
    print(total)


if __name__ == "__main__":
    main()
```

`add(2, 3)` returns a value. `show("Start")` prints a line.

A shorter check, so you can see the shape. It is not the program above.

`show("Hi")` prints `Hi`.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print the same lines the program would print.

## Examples

### Example 1

Input:

The program reads no input.

Output:

Compute the lines by hand. This page does not show the output of the program in the task.

### Example 2

Input:

The program reads no input.

A program that only calls `show("Hi")` prints:

```text
Hi
```

That is not the output of this exercise.

## Restrictions

- Work by hand before you run the shown program.
- Do not copy the shown program into `exercise.py`.
- Do not use a list.
- Do not add a library.

## Edge cases

- `return` does not print `5`.
- `print(total)` prints the returned value.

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

- Write the line from `show` first.
- Then write the line that prints the returned value.

</details>

## Where you write

Edit `exercise.py`. Write the predicted lines inside `main()`. Leave the last lines that call `main()`.

Do not change the file name.

## How to submit

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/02-parameters-and-return/exercises/01-predict-print-and-return
```

A test failure names the check, the expected lines, the printed lines, a hint, and a page to review.

## Common mistakes

- `raise NotImplementedError` is still inside `main()`.
- The returned value is written, and the printed `Start` line is missing.
- `None` is printed because print and return were treated as the same step.

The subject page is [README.md](../../README.md).

---

Previous: Start · Next: [Return a Doubled Number](../02-return-a-doubled-number/README.md)
