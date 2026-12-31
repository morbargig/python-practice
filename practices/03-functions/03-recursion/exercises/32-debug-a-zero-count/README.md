# Debug a Zero Count

Recursion · Find and fix a bug · Advanced

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.d04` |
| Activity | Find and fix a bug |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Find why a recursive zero count is not always correct and write a corrected function. |
| Prerequisites | py.m14.rec.d03 |

## Task

Read `buggy.py`. The same program is shown here.

```python
def count_zeros(values, index):
    if index == len(values):
        return 0
    if values[index] != 0:
        return 1 + count_zeros(values, index + 1)
    return count_zeros(values, index + 1)


def main():
    n = int(input())
    values = []
    count = 0
    while count < n:
        values.append(int(input()))
        count = count + 1
    print(count_zeros(values, 0))


if __name__ == "__main__":
    main()
```

The intended function returns how many elements from `index` to the end equal 0. The first call uses `index` 0. An empty list returns 0.

The shown function runs and returns a number. That number is not always the intended count.

Identify what is wrong, what `count_zeros([0, 4, 0, 1, 5], 0)` returns, what the intended count is, and why. Then write a corrected `count_zeros` and `main`.

Do not print inside `count_zeros`. Use recursion in `count_zeros`. Do not use a loop in `count_zeros`. `main` may use a loop to read the list.

Print and return stay different.

## Input

Line 1 is N.

The next N lines are integers.

Call `input()` with no message inside the parentheses.

## Output

Print one line: the returned zero count.

## Examples

### Example 1

Input:

```text
5
0
4
0
1
5
```

Printed line:

```text
2
```

### Example 2

Input:

```text
0
```

The returned value is `0`. `main` prints `0`.

## Restrictions

- Keep the name `count_zeros` and the parameters `values` and `index`.
- Return the count. Do not print inside `count_zeros`.
- Use recursion in `count_zeros`. Do not use a loop in `count_zeros`.
- `main` may use a loop to read the N integers.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- An empty list returns 0.
- A list with no zeros returns 0.
- A list of only zeros returns the list length.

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

- Trace `count_zeros([0, 4, 0, 1, 5], 0)` by hand.
- Compare that result with the intended count.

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
python -m pytest practices/03-functions/03-recursion/exercises/32-debug-a-zero-count
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

A passing test checks the corrected result. It does not prove that you named the bug in words.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- The corrected function still does not match the intended count.
- A loop is used inside count_zeros.
- Print and return are treated as the same step.

The subject page is [README.md](../../README.md).

---

Previous: [Debug a List Total](../31-debug-a-list-total/README.md) · Next: [Complete the Base Case](../33-complete-the-base-case/README.md)
