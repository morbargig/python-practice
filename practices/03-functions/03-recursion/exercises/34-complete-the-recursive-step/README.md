# Complete the Recursive Step

Recursion · Complete the code · Intermediate

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.c02` |
| Activity | Complete the code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Write the missing recursive expression that adds 3 on each call. |
| Prerequisites | py.m14.rec.c01 |

## Task

`triple_sum` is already started in `exercise.py`. The base case is already written. The recursive return is missing.

The domain is an integer `n` greater than or equal to 0. `triple_sum(n)` returns 3 added `n` times. `triple_sum(0)` returns 0. `triple_sum(4)` returns 12.

Write the missing recursive return. Do not change the base case. Do not change `main`.

Use recursion. Do not use a loop. Do not use `*` .

Print and return stay different. The function returns a value. `main` prints that value.

## Input

Line 1 is an integer `n` greater than or equal to 0.

Call `input()` with no message inside the parentheses.

## Output

Print one line: the returned value.

## Examples

### Example 1

Input:

```text
4
```

Returned value of `triple_sum(4)`:

```text
12
```

Printed line:

```text
12
```

### Example 2

`triple_sum(0)` returns `0`. `triple_sum(1)` returns `3`.

## Restrictions

- Keep the base case.
- Return the result. Do not print inside `triple_sum`.
- Use recursion. Do not use a loop.
- Do not use `*`.
- Do not add a library.

## Edge cases

- `0` returns 0.
- `1` returns 3.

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

- Each recursive call should add one more 3.
- The next call uses a smaller n.

</details>

## Where you write

Edit `exercise.py`. Replace `raise NotImplementedError` with the recursive return. Keep the base case.

## How to submit

The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/03-recursion/exercises/34-complete-the-recursive-step
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

A passing test checks the returned value and the printed line. It does not prove that the function used recursion.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- The recursive return is still missing.
- The function uses `*` and does not call itself.
- The next call uses the same n.

The subject page is [README.md](../../README.md).

---

Previous: [Complete the Base Case](../33-complete-the-base-case/README.md) · Next: [Fix the Helper Count](../35-fix-the-helper-count/README.md)
