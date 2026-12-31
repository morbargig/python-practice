# Shopping Discount

Control Flow · Write code · Advanced

| | |
| --- | --- |
| Subject | Conditions |
| Exercise ID | `py.m02.cond.e11` |
| Activity | Write code |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Apply a discount only on one side of a boundary. |
| Prerequisites | py.m02.cond.e10 |

## Task

Read a price and a quantity. Both are integers greater than or equal to zero.

The total is price times quantity.

When the total is greater than or equal to 100, the amount to pay is the total minus the total divided by 10 with integer division. Otherwise the amount to pay is the total.

100 gets the discount. 99 does not.

## Input

Line 1 is the price. Line 2 is the quantity.

Call `input()` with no message inside the parentheses.

## Output

Print the amount to pay as one integer.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
30
4
```

Output:

```text
108
```

### Example 2

Input:

```text
20
2
```

Output:

```text
40
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Use `//` for the discount.
- Do not use a loop.

## Edge cases

- 100 pays 90.
- 99 pays 99.
- A zero quantity pays 0.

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

- Multiply first.
- Then test the total against 100.

</details>

## How to submit

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/02-control-flow/02-conditions/exercises/16-shopping-discount
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Leap Year](../15-leap-year/README.md) · Next: End
