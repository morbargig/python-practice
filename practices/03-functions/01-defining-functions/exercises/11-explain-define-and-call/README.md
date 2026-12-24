# Explain Define and Call

| | |
| --- | --- |
| Exercise ID | `py.m03.def.w01` |
| Activity | Explain the algorithm |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Explain why def stores the steps and a call runs them. |
| Prerequisites | py.m03.def.e06 |

## Task

Explain why the indented lines do not run when you define the function. Explain why they run when you call the function.

Use this program. Do not run it first.

```python
def print_note():
    print("Note")


def main():
    print("Start")
    print_note()


if __name__ == "__main__":
    main()
```

The program prints `Start`, then `Note`. If `main` never calls `print_note`, the program prints `Start` only.

Write the explanation in `answer.md`. Replace `Write your explanation here.` Pytest does not grade the words.

## Input

There is no program input.

Do not call `input()`.

## Output

Write the explanation under `Answer:` in `answer.md`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

The program reads no input.

Output:

```text
Start
Note
```

### Example 2

Input:

The program reads no input.

Output:

```text
Start
```

## Restrictions

- Use short sentences.
- Use the words define and call.
- Say that print writes a line.

## Edge cases

- Defining `print_note` is not a call.
- A missing call does not print `Note`.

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

- `def` stores the steps.
- The parentheses on the call run those steps.

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/01-defining-functions/exercises/11-explain-define-and-call
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).
