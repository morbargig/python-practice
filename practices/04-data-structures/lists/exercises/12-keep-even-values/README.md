# Keep Even Values

Data Structures · Write code · Advanced

| | |
| --- | --- |
| Subject | Lists |
| Exercise ID | `py.m04.list.e07` |
| Activity | Write code |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Return a new list of the even values and leave the original list unchanged. |
| Prerequisites | py.m04.list.e04, py.m04.list.e06, py.m03.param.e05 |

## Task

Write `keep_even` and `main` in `exercise.py`. Keep this signature:

```python
def keep_even(numbers):
```

`keep_even` returns a new list with the even values from `numbers`, in the same order. An empty list returns an empty list. Do not change the original list. Do not print inside `keep_even`.

`main` reads N, then N integers, stores them in a list, calls `keep_even`, and prints each value of the returned list on its own line. If the returned list is empty, `main` prints nothing.

Creating a new list is not the same as changing the original list.

## Input

Line 1 is N.

The next N lines are integers.

Call `input()` with no message inside the parentheses.

## Output

Print one line for each even value, in order.

`keep_even` returns a list. `main` prints the values.

## Examples

### Example 1

Input:

```text
5
4
7
2
3
8
```

Returned list of `keep_even([4, 7, 2, 3, 8])`:

```text
[4, 2, 8]
```

Printed lines:

```text
4
2
8
```

### Example 2

Input:

```text
3
1
3
5
```

The returned list is empty. The program prints no lines.

## Restrictions

- Keep the name `keep_even` and the parameter `numbers`.
- Return a new list. Do not print inside `keep_even`.
- Do not change the original list.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- N is 0. Return an empty list.
- No even value. Return an empty list.
- Every value is even. Return the same values in a new list.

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

- Start the new list as `[]`.
- An even value has remainder 0 when divided by 2.
- Add a matching value with `append`.

</details>

## Where you write

Edit `exercise.py`. Write `keep_even` and `main`. Leave the last lines that call `main()`.

## How to submit

The unfinished functions raise `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/04-data-structures/lists/exercises/12-keep-even-values
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

## Common mistakes

- `keep_even` prints the values and returns nothing.
- The original list is changed.
- Odd values are kept.

The subject page is [README.md](../../README.md).

---

Previous: [Explain Value and Index](../11-explain-value-and-index/README.md) · Next: [Return a Count](../13-return-a-count/README.md)
