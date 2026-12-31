# Add Two Values

Parameters and Return · Write code · Easy

| | |
| --- | --- |
| Subject | Parameters and Return |
| Exercise ID | `py.m03.param.e02` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Return the sum of two parameters. |
| Prerequisites | py.m03.param.e01 |

## Task

Write `add` in `exercise.py`. Keep this signature:

```python
def add(left, right):
```

`add` returns `left` plus `right`.

Do not print inside `add`. `main` already prints the returned value.

## Input

The program reads no input.

Do not call `input()`.

## Output

`add(2, 3)` returns `5`. `main` prints `5`.

The test also calls `add(0, 0)` and `add(-1, 4)`.

## Examples

### Example 1

Returned value of `add(2, 3)`:

```text
5
```

Printed line:

```text
5
```

### Example 2

`add(0, 0)` returns `0`.

### Example 3

`add(-1, 4)` returns `3`.

## Restrictions

- Keep the name `add` and the parameters `left` and `right`.
- Return the result. Do not print inside `add`.
- Do not use a list.
- Do not add a library.
- Do not give a parameter a default value.

## Edge cases

- Two zeros return `0`.
- A negative value can still make a positive sum.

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

- Use both parameters.
- Return the sum. Do not print it inside `add`.

</details>

## Where you write

Edit `exercise.py`. Write the body of `add`. Leave `main` as it is. Leave the last lines that call `main()`.

Do not rename `add`, `left`, or `right`.

## How to submit

The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/02-parameters-and-return/exercises/03-add-two-values
```

A test failure names the check, the expected value, the returned value, a hint, and a page to review.

## Common mistakes

- Only one parameter is used.
- `add` prints the sum and returns `None`.
- The function always returns `5`.

The subject page is [README.md](../../README.md).

---

Previous: [Return a Doubled Number](../02-return-a-doubled-number/README.md) · Next: [Trace a Returned Sum](../04-trace-a-returned-sum/README.md)
