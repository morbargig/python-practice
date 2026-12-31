# Trace an Index Walk

Functions · Trace table · Intermediate

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.t03` |
| Activity | Trace table |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Trace a recursive list walk that uses an index. |
| Prerequisites | py.m14.rec.t02 |

## Task

Read this program. Do not copy it into `exercise.py`.

```python
def count_pos(values, index):
    if index == len(values):
        return 0
    if values[index] > 0:
        return 1 + count_pos(values, index + 1)
    return count_pos(values, index + 1)


print(count_pos([3, -1, 0, 5], 0))
```

Trace `count_pos([3, -1, 0, 5], 0)` by hand. Print one labeled line for each call, in **return order**.

The base case returns first. The first call returns last.

Use this table:

| Return | index | element | Base case? | Returned value |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |

Print one line for each row, in this form:

```text
return NUMBER index INDEX element ELEMENT base YES_OR_NO returned RESULT
```

On the base-case row, write `element none`. Use `yes` or `no`. Use one space between each part.

`0` is not greater than `0`. A value is not an index.

Print and return stay different. If the program prints a returned value, print that value. Do not print the word `return` unless the trace form asks for that label.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print five labeled lines in return order.

## Examples

### Example 1 — this exercise

Input:

The program reads no input.

Output:

Compute the lines by hand. This page does not show the output of the program in the task.

### Example 2 — a different call

`count_pos([], 0)` returns `0`. That is not this exercise.

## Restrictions

- Work by hand before you run the shown program.
- Do not copy the shown program into `exercise.py`.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- An empty list returns 0 at index 0.
- `0` is not greater than `0`.
- `-1` is not greater than `0`.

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

- The first call uses index 0.
- The base case is `index == len(values)`.
- Write the returned value of each call in return order.

</details>

## Where you write

Edit `exercise.py`. Write the labeled trace lines inside `main()`. Leave the last lines that call `main()`.

Do not copy the shown program into `exercise.py`.

## How to submit

The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/03-recursion/exercises/17-trace-an-index-walk
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

A passing test checks the printed lines. Work by hand before you run the shown program.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- The rows are written in call order.
- `0` is counted as greater than 0.
- The base-case element is written as a list value.

The subject page is [README.md](../../README.md).

---

Previous: [Trace Returned Values](../16-trace-returned-values/README.md) · Next: [Trace Two Cooperating Functions](../18-trace-two-cooperating-functions/README.md)
