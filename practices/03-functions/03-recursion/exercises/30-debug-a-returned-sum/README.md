# Debug a Returned Sum

Functions · Find and fix a bug · Intermediate

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.d02` |
| Activity | Find and fix a bug |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Find why a recursive sum is not correct for every input and write a corrected function. |
| Prerequisites | py.m14.rec.d01 |

## Task

Read `buggy.py`. The same program is shown here.

```python
def add_to(n):
    if n == 0:
        return 0
    n + add_to(n - 1)


def main():
    n = int(input())
    print(add_to(n))


if __name__ == "__main__":
    main()
```

The intended function returns the sum of the integers from 1 to `n`. The domain is an integer `n` greater than or equal to 0. `add_to(0)` should return 0.

The shown function is not correct for every input in that domain.

Identify what is wrong, what happens for `add_to(0)`, `add_to(1)`, and `add_to(2)`, and why those results are different. Then write a corrected `add_to` and `main`.

Do not print inside `add_to`. Use recursion. Do not use a loop.

Print and return stay different.

## Input

Line 1 is an integer `n` greater than or equal to 0.

Call `input()` with no message inside the parentheses.

## Output

Print one line: the returned sum.

## Examples

### Example 1

Input:

```text
3
```

Returned value of `add_to(3)`:

```text
6
```

Printed line:

```text
6
```

### Example 2

Input:

```text
0
```

The returned value is `0`. `main` prints `0`.

## Restrictions

- Keep the name `add_to` and the parameter `n`.
- Return the sum. Do not print inside `add_to`.
- Use recursion. Do not use a loop.
- Do not add a library.

## Edge cases

- `add_to(0)` returns 0.
- `add_to(1)` returns 1.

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

- Trace `add_to(0)`, `add_to(1)`, and `add_to(2)` by hand.
- Read each line of `add_to`.

</details>

## Buggy program

Read `buggy.py`. You can run it from this folder:

```bash
python buggy.py
```

A run can stop with an error, or it can finish with a wrong result. Read the task before you assume which one happens.

## Where you write

Edit `exercise.py`. Write the corrected function and `main`. Leave the last lines that call `main()`.

## How to submit

The unfinished functions raise `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/03-recursion/exercises/30-debug-a-returned-sum
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

A passing test checks the corrected result. It does not prove that you named the bug in words.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- The corrected function still does not match the intended result.
- The function prints the sum and returns nothing.
- Print and return are treated as the same step.

The subject page is [README.md](../../README.md).

---

Previous: [Debug a Countdown](../29-debug-a-countdown/README.md) · Next: [Debug a List Total](../31-debug-a-list-total/README.md)
