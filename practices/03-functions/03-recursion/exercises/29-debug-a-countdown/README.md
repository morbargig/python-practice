# Debug a Countdown

Functions · Find and fix a bug · Easy

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.d01` |
| Activity | Find and fix a bug |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Find why a recursive countdown does not stop and write a corrected function. |
| Prerequisites | py.m14.rec.p12 |

## Task

Read `buggy.py`. The same program is shown here.

```python
def down(n):
    print(n)
    down(n - 1)


def main():
    n = int(input())
    down(n)


if __name__ == "__main__":
    main()
```

The intended program reads an integer `n` greater than or equal to 0. It should print `n` down to `1`, one number on each line. If `n` is 0, it should print nothing.

The shown function does not stop.

Identify what is wrong, what happens when the code runs, and why. Then write a corrected `down` and `main`.

`down` prints. It does not return a result. Use recursion. Do not use a loop.

Print and return stay different.

## Input

Line 1 is an integer `n` greater than or equal to 0.

Call `input()` with no message inside the parentheses.

## Output

If `n` is greater than 0, print `n` down to `1`. If `n` is 0, print nothing.

## Examples

### Example 1

Input:

```text
3
```

Output:

```text
3
2
1
```

### Example 2

Input:

```text
0
```

The program prints no line.

## Restrictions

- Keep the name `down` and the parameter `n`.
- Print inside `down`. Do not return the countdown.
- Use recursion. Do not use a loop.
- Do not add a library.

## Edge cases

- `0` prints nothing.
- `1` prints `1`.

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

- Trace `down(3)` by hand.
- The corrected function still prints.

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
python -m pytest practices/03-functions/03-recursion/exercises/29-debug-a-countdown
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

A passing test checks the corrected result. It does not prove that you named the bug in words.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- The corrected function still does not match the intended output.
- A loop is used instead of recursion.
- Print and return are treated as the same step.

The subject page is [README.md](../../README.md).

---

Previous: [Compare Two Recursive Functions](../28-compare-two-recursive-functions/README.md) · Next: [Debug a Returned Sum](../30-debug-a-returned-sum/README.md)
