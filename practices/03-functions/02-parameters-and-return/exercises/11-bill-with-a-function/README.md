# Bill with a Function

Parameters and Return · Combined challenge · Challenge

| | |
| --- | --- |
| Subject | Parameters and Return |
| Exercise ID | `py.m03.param.m01` |
| Activity | Combined challenge |
| Difficulty | Challenge |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Join input, a function with two parameters, a returned bill, and a printed line. |
| Prerequisites | py.m03.param.e05, py.m03.param.w01 |

## Task

Join ideas from this subject.

Write `bill` and `main` in `exercise.py`. Keep this signature:

```python
def bill(price, quantity):
```

`bill` returns `price` multiplied by `quantity`. Do not print inside `bill`. Do not read input inside `bill`.

`main` reads the price, then the quantity. Both values are integers. `main` calls `bill` and prints the returned value.

Call `input()` with no message inside the parentheses.

A bill is the total cost. A quantity of 0 makes a bill of 0.

## Input

Line 1 is the price.

Line 2 is the quantity.

## Output

Print one line: the bill.

## Examples

### Example 1

Input:

```text
4
3
```

Output:

```text
12
```

`bill(4, 3)` returns `12`.

### Example 2

Input:

```text
5
0
```

Output:

```text
0
```

### Example 3

Input:

```text
7
1
```

Output:

```text
7
```

## Restrictions

- Keep the name `bill` and the parameters `price` and `quantity`.
- `bill` returns the product. It does not print and it does not call `input()`.
- `main` reads the input, calls `bill`, and prints the returned value.
- Do not use a list.
- Do not add a library.
- Do not give a parameter a default value.

## Edge cases

- A quantity of 0 prints `0`.
- A quantity of 1 prints the price.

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

- Convert each input line with `int()`.
- Pass the price first and the quantity second.

</details>

## Where you write

Edit `exercise.py`. Write `bill` and `main`. Leave the last lines that call `main()`.

## How to submit

The unfinished functions raise `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/02-parameters-and-return/exercises/11-bill-with-a-function
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

## Common mistakes

- The price and the quantity are swapped. The product can still match, but the call should follow the two input lines.
- `bill` prints the product and returns `None`.
- A quantity of 0 is treated as a missing value.

The subject page is [README.md](../../README.md).

---

Previous: [Explain Print and Return](../10-explain-print-and-return/README.md) · Next: End
