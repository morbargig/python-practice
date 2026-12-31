# Return a Sign Label

Parameters and Return · Write code · Intermediate

| | |
| --- | --- |
| Subject | Parameters and Return |
| Exercise ID | `py.m03.param.e03` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Return one label from a condition. |
| Prerequisites | py.m03.param.d01 |

## Task

Write `sign_label` in `exercise.py`. Keep this signature:

```python
def sign_label(number):
```

- If `number` is greater than 0, return `Positive`.
- If `number` is less than 0, return `Negative`.
- If `number` is 0, return `Zero`.

Greater than does not include 0. Less than does not include 0.

Do not print inside `sign_label`. `main` already prints the returned value.

## Input

The program reads no input.

Do not call `input()`.

## Output

`sign_label(4)` returns `Positive`. `main` prints `Positive`.

The test also calls `sign_label(-2)` and `sign_label(0)`.

## Examples

### Example 1

Returned value of `sign_label(4)`:

```text
Positive
```

Printed line:

```text
Positive
```

### Example 2

`sign_label(-2)` returns `Negative`.

### Example 3

`sign_label(0)` returns `Zero`.

## Restrictions

- Keep the name `sign_label` and the parameter `number`.
- Return the label. Do not print inside `sign_label`.
- Do not use a list.
- Do not add a library.

## Edge cases

- `0` returns `Zero`.
- A negative number returns `Negative`.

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

- Test greater than 0 first, or test 0 first. Keep the three cases separate.
- Return the text. Do not print it inside the function.

</details>

## Where you write

Edit `exercise.py`. Write the body of `sign_label`. Leave `main` as it is.

## How to submit

The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/02-parameters-and-return/exercises/07-return-a-sign-label
```

A test failure names the check, the expected value, the returned value, a hint, and a page to review.

## Common mistakes

- `0` is labeled `Positive` because greater than or equal to was used.
- The label is printed and not returned.
- The returned text does not match `Positive`, `Negative`, or `Zero`.

The subject page is [README.md](../../README.md).

---

Previous: [Fix Print Instead of Return](../06-fix-print-instead-of-return/README.md) · Next: [One Function Uses Another](../08-one-function-uses-another/README.md)
