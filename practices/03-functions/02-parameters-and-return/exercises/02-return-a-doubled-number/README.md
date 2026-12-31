# Return a Doubled Number

Parameters and Return · Write code · Beginner

| | |
| --- | --- |
| Subject | Parameters and Return |
| Exercise ID | `py.m03.param.e01` |
| Activity | Write code |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Return a value from a function that has one parameter. |
| Prerequisites | py.m03.param.p01 |

## Task

Write `double` in `exercise.py`. Keep this signature:

```python
def double(number):
```

`double` returns `number` multiplied by 2.

Do not print inside `double`. `main` already prints the returned value.

## Input

The program reads no input.

Do not call `input()`.

## Output

`double(4)` returns `8`. `main` prints `8`.

The test also calls `double(0)` and `double(-3)`.

## Examples

### Example 1

Input:

The program reads no input.

Returned value of `double(4)`:

```text
8
```

Printed line:

```text
8
```

### Example 2

`double(0)` returns `0`.

### Example 3

`double(-3)` returns `-6`.

## Restrictions

- Keep the name `double` and the parameter `number`.
- Return the result. Do not print inside `double`.
- Do not use a list.
- Do not add a library.
- Do not give the parameter a default value.

## Edge cases

- `0` returns `0`.
- A negative number returns a negative result.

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

- The parameter already holds the argument.
- `return` gives the value back. It does not print.

</details>

## Where you write

Edit `exercise.py`.

1. Write the body of `double`. Remove `raise NotImplementedError`.
2. Leave `main` as it is. It already calls `double(4)` and prints the result.
3. Leave the last lines that call `main()`.

Do not change the file name. Do not rename `double`.

## How to submit

The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/02-parameters-and-return/exercises/02-return-a-doubled-number
```

A test failure names the check, the expected value, the returned value, a hint, and a page to review.

## Common mistakes

- `raise NotImplementedError` is still inside `double`.
- `double` prints `8` and returns nothing. The test then gets `None`.
- The function ignores `number` and always returns `8`.

The subject page is [README.md](../../README.md).

---

Previous: [Predict Print and Return](../01-predict-print-and-return/README.md) · Next: [Add Two Values](../03-add-two-values/README.md)
