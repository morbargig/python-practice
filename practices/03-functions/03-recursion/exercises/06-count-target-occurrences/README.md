# Count Target Occurrences

Recursion · Write code · Intermediate

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.e06` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Count a target in a list with recursion and an index. |
| Prerequisites | py.m14.rec.e05 |

## Task

Write `count_target` and `main` in `exercise.py`. Keep this signature:

```python
def count_target(values, target, index=0):
```

`count_target` returns how many elements from `index` to the end equal `target`. A call with the default index counts the whole list. An empty list returns 0. Use recursion in `count_target`. Do not use a loop in `count_target`.

Do not print inside `count_target`. Do not read input inside `count_target`.

`main` reads N, then N integers, then the target. It stores the integers in a list. It calls `count_target` and prints the returned value. `main` may use a loop to read the N integers.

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
4
5
1
5
2
5
```

Returned value of `count_target([5, 1, 5, 2], 5)`:

```text
2
```

Printed line:

```text
2
```

### Example 2

Input:

```text
0
5
```

The returned value is `0`. `main` prints `0`.

## Restrictions

- Keep the name `count_target` and the parameters `values`, `target`, and `index`.
- Return the count. Do not print inside `count_target`.
- Use recursion in `count_target`. Do not use a loop in `count_target`.
- `main` may use a loop to read the N integers.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- An empty list returns 0.
- A missing target returns 0.
- A list where every element equals the target returns the list length.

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
- If `values[index]` equals the target, add 1 to the count from `index + 1`.
- If `values[index]` does not equal the target, return the count from `index + 1`.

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
python -m pytest practices/03-functions/03-recursion/exercises/06-count-target-occurrences
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

A passing test checks the returned value and the printed line. It does not prove that the function used recursion.

## Common mistakes

- The function uses a loop and never calls itself.
- The first match is counted, and the rest of the list is ignored.
- The index never grows.
- `count_target` prints the count and returns nothing.

The subject page is [README.md](../../README.md).

---

Previous: [Sum List Elements](../05-sum-list-elements/README.md) · Next: [Predict Print Before the Call](../07-predict-print-before-the-call/README.md)
