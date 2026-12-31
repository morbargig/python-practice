# Debug a List Total

Functions · Find and fix a bug · Intermediate

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.d03` |
| Activity | Find and fix a bug |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Find why a recursive list total is not correct for every list and write a corrected function. |
| Prerequisites | py.m14.rec.d02 |

## Task

Read `buggy.py`. The same program is shown here.

```python
def total(values, index):
    if index == len(values):
        return 0
    return values[index] + total(values, index)


def main():
    n = int(input())
    values = []
    count = 0
    while count < n:
        values.append(int(input()))
        count = count + 1
    print(total(values, 0))


if __name__ == "__main__":
    main()
```

The intended function returns the sum of the list from `index` to the end. The first call uses `index` 0. An empty list returns 0.

The shown function is not correct for every list.

Identify what is wrong, what happens for an empty list, what happens for a nonempty list, and why. Then write a corrected `total` and `main`.

Do not print inside `total`. Use recursion in `total`. Do not use a loop in `total`. `main` may use a loop to read the list.

Print and return stay different.

## Input

Line 1 is N.

The next N lines are integers.

Call `input()` with no message inside the parentheses.

## Output

Print one line: the returned sum.

## Examples

### Example 1

Input:

```text
3
4
1
5
```

Returned value of `total([4, 1, 5], 0)`:

```text
10
```

Printed line:

```text
10
```

### Example 2

Input:

```text
0
```

The returned value is `0`. `main` prints `0`.

## Restrictions

- Keep the name `total` and the parameters `values` and `index`.
- Return the sum. Do not print inside `total`.
- Use recursion in `total`. Do not use a loop in `total`.
- `main` may use a loop to read the N integers.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- An empty list returns 0.
- A list with one element returns that element.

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

- Trace an empty list and a nonempty list by hand.
- Read each argument of the recursive call.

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
python -m pytest practices/03-functions/03-recursion/exercises/31-debug-a-list-total
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

A passing test checks the corrected result. It does not prove that you named the bug in words.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- The corrected function still does not match the intended result.
- The empty-list case is changed, and a nonempty list still fails.
- A loop is used inside total.

The subject page is [README.md](../../README.md).

---

Previous: [Debug a Returned Sum](../30-debug-a-returned-sum/README.md) · Next: [Debug a Zero Count](../32-debug-a-zero-count/README.md)
