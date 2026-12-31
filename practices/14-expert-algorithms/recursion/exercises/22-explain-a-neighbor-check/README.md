# Explain a Neighbor Check

| | |
| --- | --- |
| Exercise ID | `py.m14.rec.w04` |
| Activity | Explain the algorithm |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Explain a recursive Boolean function that compares neighbors. |
| Prerequisites | py.m14.rec.w03 |

## Task

Read this function. Do not change it. The name does not tell you the purpose.

```python
def check(values, index):
    if index + 1 >= len(values):
        return True
    if values[index] > values[index + 1]:
        return False
    return check(values, index + 1)
```

The first call uses `index` 0.

Choose one purpose. Exactly one choice is correct.

1. It returns `True` when every element is strictly greater than the next element.
2. It returns `True` when no element is greater than the next element.
3. It returns `True` when the list is empty.
4. It returns `True` when every pair of neighbors is different.

Then trace these calls:

- `check([1, 2, 2, 4], 0)`
- `check([1, 3, 2], 0)`
- `check([], 0)`

Print four lines, in this form:

```text
choice NUMBER
first True_OR_False
second True_OR_False
empty True_OR_False
```

Write `True` or `False`. Do not write the text in quotes.

Then explain, in `answer.md`, which inputs cause `True` and which inputs cause `False`. Use the words greater than and equal.

Print and return stay different. A returned value is not printed unless you print it.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print the four structured lines. Write the explanation in `answer.md`.

Write the explanation under `Answer:` in `answer.md`.

## Examples

### Example 1 — this exercise

Input:

The program reads no input.

Output:

Compute the structured lines by hand. This page does not show those lines.

### Example 2 — a different call

`check([2, 1], 0)` returns `False`. That call is not the structured answer.

## Restrictions

- Work by hand before you run the shown function.
- Keep the structured labels named on this page.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- An empty list returns `True`.
- A list with one element returns `True`.
- Two equal neighbors do not make the function return `False`.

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

- The function returns `False` only when one element is greater than the next element.
- Equal neighbors continue the walk.

## Where you write

Edit `exercise.py`. Write the structured print lines inside `main()`. Leave the last lines that call `main()`.

Edit `answer.md`. Keep the line `Answer:`. Replace the placeholder sentence.

## Starter

The unfinished function raises `NotImplementedError`. The explanation still has the placeholder.

## Test

From the repository root:

```bash
python -m pytest practices/14-expert-algorithms/recursion/exercises/22-explain-a-neighbor-check
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

Pytest checks the structured printed lines. Pytest only checks that the explanation placeholder is gone. Your instructor reads the words.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- Equal neighbors are treated as a False case.
- The Boolean values are printed as text with quotes.
- The explanation placeholder is still in answer.md.

The subject page is [README.md](../../README.md).
