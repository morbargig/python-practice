# Factorial

Functions · Write code · Easy

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.e03` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Return a factorial with recursion. |
| Prerequisites | py.m14.rec.e02 |

## Task

Write `factorial` and `main` in `exercise.py`. Keep this signature:

```python
def factorial(n):
```

`factorial` returns `n!`. The factorial of 0 is 1. The factorial of 1 is 1. Use recursion. Do not use a loop. Do not import a library.

Do not print inside `factorial`. Do not read input inside `factorial`.

`main` reads one integer and prints the returned value.

The input `n` is 0 or greater.

## Input

Line 1 is an integer `n`. `n` is 0 or greater.

Call `input()` with no message inside the parentheses.

## Output

Print one line: the returned factorial.

Print and return are different. The function returns. `main` prints.

## Examples

### Example 1

Input:

```text
5
```

Returned value of `factorial(5)`:

```text
120
```

Printed line:

```text
120
```

### Example 2

Input:

```text
0
```

The returned value is `1`. `main` prints `1`.

## Restrictions

- Keep the name `factorial` and the parameter `n`.
- Return the factorial. Do not print inside `factorial`.
- Use recursion. Do not use a loop.
- Do not add a library.

## Edge cases

- `factorial(0)` returns 1.
- `factorial(1)` returns 1.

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

- The base case returns 1 when `n` is 0.
- The recursive case returns `n * factorial(n - 1)`.
- `main` prints the returned value.

</details>

## Where you write

Edit `exercise.py`. Write `factorial` and `main`. Leave the last lines that call `main()`.

## How to submit

The unfinished functions raise `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/03-recursion/exercises/03-factorial
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

A passing test checks the returned value and the printed line. It does not prove that the function used recursion.

## Common mistakes

- The base case returns 0, so every later product becomes 0.
- `factorial` prints the result and returns nothing.
- The program imports a library instead of writing the recursive steps.

The subject page is [README.md](../../README.md).

---

Previous: [Sum to N](../02-recursive-sum-to-n/README.md) · Next: [Count List Elements](../04-count-list-items/README.md)
