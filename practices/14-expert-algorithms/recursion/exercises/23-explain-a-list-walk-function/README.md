# Explain a List Walk Function

| | |
| --- | --- |
| Exercise ID | `py.m14.rec.w05` |
| Activity | Explain the algorithm |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Explain what a recursive list walk returns. |
| Prerequisites | py.m14.rec.w04 |

## Task

Read this function. Do not change it. The name does not tell you the purpose.

```python
def analyze(values, index):
    if index + 1 >= len(values):
        return 0
    if values[index] == values[index + 1]:
        return 1 + analyze(values, index + 1)
    return analyze(values, index + 1)
```

The first call uses `index` 0.

Choose one purpose. Exactly one choice is correct.

1. It returns how many elements appear at least twice in the list.
2. It returns how many pairs of adjacent elements are equal.
3. It returns how many pairs of adjacent elements are different.
4. It returns the length of the list.

Then trace these calls:

- `analyze([2, 2, 2, 5, 5], 0)`
- `analyze([1, 2, 3], 0)`
- `analyze([], 0)`

Print four lines, in this form:

```text
choice NUMBER
first VALUE
second VALUE
empty VALUE
```

Then explain, in `answer.md`, why `[2, 2, 2]` can add more than 1.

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

Trace `analyze([7, 8], 0)` by hand. That call is not the structured answer.

## Restrictions

- Work by hand before you run the shown function.
- Keep the structured labels named on this page.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- The list can be empty.
- A list can have one element.
- A value is not an index.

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

- Read each condition that can return without a recursive call.
- Trace each listed call by hand.

## Where you write

Edit `exercise.py`. Write the structured print lines inside `main()`. Leave the last lines that call `main()`.

Edit `answer.md`. Keep the line `Answer:`. Replace the placeholder sentence.

## Starter

The unfinished function raises `NotImplementedError`. The explanation still has the placeholder.

## Test

From the repository root:

```bash
python -m pytest practices/14-expert-algorithms/recursion/exercises/23-explain-a-list-walk-function
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

Pytest checks the structured printed lines. Pytest only checks that the explanation placeholder is gone. Your instructor reads the words.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- The choice number is missing.
- A traced value is missing.
- The explanation placeholder is still in answer.md.

The subject page is [README.md](../../README.md).
