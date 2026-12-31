# Explain a Helper Function

Recursion · Explain the algorithm · Challenge

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.w06` |
| Activity | Explain the algorithm |
| Difficulty | Challenge |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Explain the role of a helper total in a recursive digit walk. |
| Prerequisites | py.m14.rec.w05 |

## Task

Read this function. Do not change it.

```python
def start(n):
    return helper(n, 0)


def helper(n, total):
    if n == 0:
        return total
    digit = n % 10
    if digit % 2 == 0:
        return helper(n // 10, total + digit)
    return helper(n // 10, total)
```

Print the structured lines named on this page. Then answer the quiz.

Print and return stay different. A returned value is not printed unless you print it.

## Quiz

### q1

What is the role of `total`?

- `A`: It keeps the sum of the even digits seen so far
- `B`: It counts how many recursive calls have run
- `C`: It stores the last digit only
- `D`: It stores `n` itself

Choose exactly one option.

### q2

Why does `start` pass 0 as the first total?

- `A`: The sum starts at 0 before any even digit is added
- `B`: 0 means the number has no digits
- `C`: The helper returns False when the total is 0
- `D`: 0 is the first even digit of every number

Choose exactly one option.

### q3

What does `start(n)` return in general?

- `A`: How many even digits `n` has
- `B`: The sum of the even digits of `n`
- `C`: The sum of all digits of `n`
- `D`: True when every digit is even

Choose exactly one option.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print the structured lines from `exercise.py`. Save the quiz choices in `answers.json`.

## Examples

### Example 1 — this exercise

Input:

The program reads no input.

Output:

Compute the structured lines by hand. This page does not show those lines.

## Restrictions

- Work by hand before you run the shown function.
- Keep the structured labels named on this page.
- Do not add a library.

## Edge cases

- Read the base case before you trace a call.

## Steps

1. Read the problem.
2. Identify the input.
3. Identify the output.
4. Design the algorithm.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution.

## Where you write

Edit `exercise.py`. Write the structured print lines inside `main()`. Leave the last lines that call `main()`.

## How to answer

1. Read the supplied Python code, if the page shows code.
2. Study each question in `quiz.json` and on this page.
3. Choose the correct answer.
4. Start the quiz and choose the answers in the window.
5. Run the test.
6. Review the feedback.
7. Retry when an answer is incorrect.

Leave a value as `null` until you choose. A single-choice or true-false answer is one option id, such as `"A"` or `"T"`. A multiple-select answer is a list of option ids, such as `["A", "C"]`. Order does not matter.

Do not write a program just to report a choice.

## Start the quiz

From the repository root:

```bash
python scripts/run_quiz.py practices/03-functions/03-recursion/exercises/24-explain-a-helper-function
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest practices/03-functions/03-recursion/exercises/24-explain-a-helper-function
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/03-recursion/exercises/24-explain-a-helper-function
```

On Windows you can also use:

```bash
python3 -m pytest practices/03-functions/03-recursion/exercises/24-explain-a-helper-function
```

Pytest checks the structured printed lines and the quiz answers.

These public tests store the expected lines and choices so they can check the result. A person who reads the test file can see those values. They are not hidden.

The subject page is [README.md](../../README.md).

---

Previous: [Explain a List Walk Function](../23-explain-a-list-walk-function/README.md) · Next: [Identify the Base Case](../25-identify-the-base-case/README.md)
