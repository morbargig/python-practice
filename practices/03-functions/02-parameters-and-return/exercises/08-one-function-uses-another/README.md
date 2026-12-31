# One Function Uses Another

Parameters and Return · Write code · Intermediate

| | |
| --- | --- |
| Subject | Parameters and Return |
| Exercise ID | `py.m03.param.e04` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Use a value returned by one function inside another function. |
| Prerequisites | py.m03.param.e03 |

## Task

Write two functions in `exercise.py`. Keep these signatures:

```python
def square(number):
```

```python
def sum_of_squares(first, second):
```

`square` returns `number` multiplied by itself.

`sum_of_squares` returns `square(first)` plus `square(second)`.

Do not print inside those functions. `main` already prints the returned value.

## Input

The program reads no input.

Do not call `input()`.

## Output

`sum_of_squares(2, 3)` returns `13`. `main` prints `13`.

The test also checks `square` and other pairs.

## Examples

### Example 1

`square(3)` returns `9`.

`sum_of_squares(2, 3)` returns `13`.

Printed line:

```text
13
```

### Example 2

`square(0)` returns `0`. `sum_of_squares(0, 0)` returns `0`.

### Example 3

`square(-2)` returns `4`. `sum_of_squares(-2, 1)` returns `5`.

## Restrictions

- Keep both function names and their parameters.
- `sum_of_squares` uses the value returned by `square`.
- Return the results. Do not print inside `square` or `sum_of_squares`.
- Do not use a list.
- Do not add a library.

## Edge cases

- A square of `0` is `0`.
- A square of a negative number is positive.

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

- Write `square` first.
- `sum_of_squares` can store each returned square, then return the sum.

</details>

## Where you write

Edit `exercise.py`. Write the bodies of `square` and `sum_of_squares`. Leave `main` as it is.

## How to submit

The unfinished functions raise `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/02-parameters-and-return/exercises/08-one-function-uses-another
```

A test failure names the check, the expected value, the returned value, a hint, and a page to review.

## Common mistakes

- `square` is written, and `sum_of_squares` still raises `NotImplementedError`.
- `sum_of_squares` adds `first` and `second` without squaring them.
- A function prints the result and returns `None`.

The subject page is [README.md](../../README.md).

---

Previous: [Return a Sign Label](../07-return-a-sign-label/README.md) · Next: [Read, Call, and Print](../09-read-call-and-print/README.md)
