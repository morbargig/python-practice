# Recursive Countdown

Recursion · Write code · Beginner

| | |
| --- | --- |
| Exercise ID | `py.m14.rec.e01` |
| Subject | Recursion |
| Activity | Write code |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Print a countdown with a function that calls itself. |
| Prerequisites | py.m03.param.e05, py.m02.cond.e01 |

> [!NOTE]
> Print and return are different. `countdown` prints. It does not return a result.

## Task

Write `countdown` and `main` in `exercise.py`. Keep this signature:

```python
def countdown(n):
```

`countdown` prints a countdown. It does not return a result. Use recursion. Do not use a loop.

If `n` is greater than 0, print `n`, then call `countdown` with `n - 1`. If `n` is 0 or less, print `Done`.

`main` reads one integer and calls `countdown`.

## Input

Line 1 is an integer `n`.

Call `input()` with no message inside the parentheses.

## Output

If `n` is greater than 0, print `n` down to `1`, one number on each line. Then print `Done`.

If `n` is 0 or less, print `Done`.

Print and return are different. This function prints. It does not return a result.

## Examples

### Example 1

Input:

```text
4
```

Output:

```text
4
3
2
1
Done
```

### Example 2

Input:

```text
0
```

Output:

```text
Done
```

## Restrictions

- Keep the name `countdown` and the parameter `n`.
- Print inside `countdown`. Do not return the countdown.
- Use recursion. Do not use a loop.
- Do not add a library.

## Edge cases

- `0` prints `Done`.
- A negative number prints `Done`.
- `1` prints `1`, then `Done`.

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

- The base case is `n` equal to 0 or less. Print `Done`.
- The recursive case prints `n` and then calls `countdown(n - 1)`.
- Each call must use a smaller number.

</details>

## How to submit

Edit `exercise.py`. Write `countdown` and `main`. Leave the last lines that call `main()`.

The unfinished functions raise `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/03-recursion/exercises/01-recursive-countdown
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

A passing test checks the printed lines. It does not prove that the function used recursion.

## Common mistakes

- The function never stops.
- The function calls `countdown(n)` again with the same number.
- The function never prints `Done`.
- `main` prints the numbers, and `countdown` stays empty.

The subject page is [README.md](../../README.md).

---

Previous: Start of Recursion · Next: [Sum to N](../02-recursive-sum-to-n/README.md)
