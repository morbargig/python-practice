# Return a Count

Data Structures · Write code · Advanced

| | |
| --- | --- |
| Subject | Lists |
| Exercise ID | `py.m04.list.e08` |
| Activity | Write code |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Pass a list into a function and return a count. |
| Prerequisites | py.m04.list.e04, py.m03.param.e05 |

## Task

Write `count_target` and `main` in `exercise.py`. Keep this signature:

```python
def count_target(numbers, target):
```

`count_target` returns how many elements equal `target`. Do not print inside `count_target`. Do not read input inside `count_target`.

`main` reads N, then N integers, then the target. It stores the integers in a list. It calls `count_target` and prints the returned value.

## Input

Line 1 is N.

The next N lines are integers.

The next line is the target.

Call `input()` with no message inside the parentheses.

## Output

Print one line: the returned count.

Print and return are different. The function returns. `main` prints.

## Examples

### Example 1

Input:

```text
5
4
7
4
2
4
4
```

Returned value of `count_target([4, 7, 4, 2, 4], 4)`:

```text
3
```

Printed line:

```text
3
```

### Example 2

Input:

```text
0
5
```

The returned value is `0`. `main` prints `0`.

## Restrictions

- Keep the name `count_target` and the parameters `numbers` and `target`.
- Return the count. Do not print inside `count_target`.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- An empty list returns 0.
- A missing target returns 0.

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

- The parameter `numbers` already holds the list.
- Return the counter after the loop.

</details>

## Where you write

Edit `exercise.py`. Write `count_target` and `main`. Leave the last lines that call `main()`.

## How to submit

The unfinished functions raise `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/04-data-structures/lists/exercises/13-return-a-count
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

## Common mistakes

- `count_target` prints the count and returns nothing.
- `main` does not print the returned value.
- The function ignores the list parameter.

The subject page is [README.md](../../README.md).

---

Previous: [Keep Even Values](../12-keep-even-values/README.md) · Next: [Sum of Even Values](../14-sum-of-even-values/README.md)
