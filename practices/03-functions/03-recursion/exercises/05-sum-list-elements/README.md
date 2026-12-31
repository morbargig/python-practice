# Sum List Elements

Recursion · Write code · Intermediate

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.e05` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Add list elements with recursion and an index. |
| Prerequisites | py.m14.rec.e04 |

## Task

Write `sum_list` and `main` in `exercise.py`. Keep this signature:

```python
def sum_list(values, index=0):
```

`sum_list` returns the sum of the elements from `index` to the end of `values`. A call with the default index sums the whole list. An empty list returns 0. Use recursion in `sum_list`. Do not use a loop in `sum_list`. Do not use `sum`.

Do not print inside `sum_list`. Do not read input inside `sum_list`.

`main` reads N, then N integers, stores them in a list, calls `sum_list`, and prints the returned value. `main` may use a loop to read the N integers.

## Input

Line 1 is N.

The next N lines are integers.

Call `input()` with no message inside the parentheses.

## Output

Print one line: the returned sum.

Print and return are different. The function returns. `main` prints.

## Examples

### Example 1

Input:

```text
3
4
7
2
```

Returned value of `sum_list([4, 7, 2])`:

```text
13
```

Printed line:

```text
13
```

### Example 2

Input:

```text
0
```

The returned value is `0`. `main` prints `0`.

## Restrictions

- Keep the name `sum_list` and the parameters `values` and `index`.
- Return the sum. Do not print inside `sum_list`.
- Use recursion in `sum_list`. Do not use a loop in `sum_list`. Do not use `sum`.
- `main` may use a loop to read the N integers.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- An empty list returns 0.
- A list can contain a negative number.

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

- The base case is `index == len(values)`. The sum is 0.
- The recursive case adds `values[index]` to the sum from `index + 1`.
- `main` prints the returned value.

</details>

## Where you write

Edit `exercise.py`. Write `sum_list` and `main`. Leave the last lines that call `main()`.

## How to submit

The unfinished functions raise `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/03-recursion/exercises/05-sum-list-elements
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

A passing test checks the returned value and the printed line. It does not prove that the function used recursion.

## Common mistakes

- The function uses `sum` and never calls itself.
- A negative element is skipped.
- The index never grows.
- `sum_list` prints the sum and returns nothing.

The subject page is [README.md](../../README.md).

---

Previous: [Count List Elements](../04-count-list-items/README.md) · Next: [Count Target Occurrences](../06-count-target-occurrences/README.md)
