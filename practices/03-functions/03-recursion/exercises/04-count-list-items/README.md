# Count List Elements

Functions · Write code · Easy

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.e04` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Count list elements with recursion and an index. |
| Prerequisites | py.m14.rec.e03, py.m04.list.e08 |

## Task

Write `count_items` and `main` in `exercise.py`. Keep this signature:

```python
def count_items(values, index=0):
```

`count_items` returns how many elements remain from `index` to the end of `values`. A call with the default index counts the whole list. An empty list returns 0. Use recursion in `count_items`. Do not use a loop in `count_items`.

Do not print inside `count_items`. Do not read input inside `count_items`.

`main` reads N, then N integers, stores them in a list, calls `count_items`, and prints the returned value. `main` may use a loop to read the N integers.

## Input

Line 1 is N.

The next N lines are integers.

Call `input()` with no message inside the parentheses.

## Output

Print one line: the returned count.

Print and return are different. The function returns. `main` prints.

## Examples

### Example 1

Input:

```text
3
5
1
8
```

Returned value of `count_items([5, 1, 8])`:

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
```

The returned value is `0`. `main` prints `0`.

## Restrictions

- Keep the name `count_items` and the parameters `values` and `index`.
- Return the count. Do not print inside `count_items`.
- Use recursion in `count_items`. Do not use a loop in `count_items`.
- `main` may use a loop to read the N integers.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- An empty list returns 0.
- A list with one element returns 1.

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

- The base case is `index == len(values)`.
- The recursive case counts 1 plus the count from `index + 1`.
- `main` prints the returned value.

</details>

## Where you write

Edit `exercise.py`. Write `count_items` and `main`. Leave the last lines that call `main()`.

## How to submit

The unfinished functions raise `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/03-recursion/exercises/04-count-list-items
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

A passing test checks the returned value and the printed line. It does not prove that the function used recursion.

## Common mistakes

- The function uses a loop and never calls itself.
- The index never grows, so the calls do not stop.
- `count_items` prints the count and returns nothing.

The subject page is [README.md](../../README.md).

---

Previous: [Factorial](../03-factorial/README.md) · Next: [Sum List Elements](../05-sum-list-elements/README.md)
