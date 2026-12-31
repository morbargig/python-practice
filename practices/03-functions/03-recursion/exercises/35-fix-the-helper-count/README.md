# Fix the Helper Count

Functions · Complete the code · Intermediate

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.c03` |
| Activity | Complete the code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Correct a recursive helper that should count negative elements. |
| Prerequisites | py.m14.rec.c02 |

## Task

`start` and `helper` are already started in `exercise.py`. `start` is correct. `helper` is unfinished.

The intended helper returns how many elements from `index` to the end are less than 0. `0` is not less than 0. An empty rest of the list returns 0.

The unfinished helper is not the answer. Write the corrected helper. Keep `start`. Do not change `main`.

Use recursion in `helper`. Do not use a loop in `helper`.

Print and return stay different. The function returns a value. `main` prints that value.

## Input

Line 1 is N.

The next N lines are integers.

Call `input()` with no message inside the parentheses.

## Output

Print one line: the returned value.

## Examples

### Example 1

Input:

```text
3
3
-1
0
```

Returned value of `start([3, -1, 0])`:

```text
1
```

Printed line:

```text
1
```

### Example 2

An empty list returns `0`. `start([-1, -2])` returns `2`.

## Restrictions

- Keep the name `start` and the name `helper`.
- Keep the parameters `values` and `index` on `helper`.
- Return the count. Do not print inside `helper`.
- Use recursion in `helper`. Do not use a loop in `helper`.
- `main` may use a loop to read the N integers.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- An empty list returns 0.
- `0` is not counted.
- A list with no negative values returns 0.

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

- Stop when the index equals the length.
- Add 1 only when the current element is less than 0.

</details>

## Where you write

Edit `exercise.py`. Write `helper`. Keep `start` and `main`.

## How to submit

The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/03-recursion/exercises/35-fix-the-helper-count
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

A passing test checks the returned value and the printed line. It does not prove that the function used recursion.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- 0 is counted as negative.
- The helper counts values that are not negative.
- The index never grows.

The subject page is [README.md](../../README.md).

---

Previous: [Complete the Recursive Step](../34-complete-the-recursive-step/README.md) · Next: [Write from a Trace](../36-write-from-a-trace/README.md)
