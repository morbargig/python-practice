# 28 — Cost and Change

Combined challenges · Combined challenge · Challenge

| | |
| --- | --- |
| Subject | Combined challenge |
| Exercise ID | `py.l01.m02` |
| Activity | Combined challenge |
| Difficulty | Challenge |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Find a cost, then split the change into coins. |
| Prerequisites | py.l01.e08 and py.l01.e10 |

## Task

A shopper buys one item and pays. Read the price, the quantity, and the payment. The payment is greater than or equal to the cost. Print the cost. Then print the coins of 10, of 5, and of 1 that make the change. Use as many coins of 10 as possible, then coins of 5, then coins of 1.

## Input

Line 1 is the price. Line 2 is the quantity. Line 3 is the payment. Every value is a whole number and is not negative.

Call `input()` with no message inside the parentheses.

## Output

Print four lines: `cost`, `tens`, `fives`, and `ones`. Use one `print` for the name and the value. The comma between them adds one space. Do not join them with `+`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
10
2
50
```

Output:

```text
cost 20
tens 3
fives 0
ones 0
```
### Example 2

Input:

```text
7
1
7
```

Output:

```text
cost 7
tens 0
fives 0
ones 0
```

## Restrictions

- Cost is price times quantity.
- Change is payment minus cost.
- Do not use a loop or a list.

## Edge cases

- Quantity 0 and payment 0. The cost is 0 and every coin count is 0.
- Price 3, quantity 3, payment 20. The cost is 9 and the change is 11.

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

- Find the cost before the change.
- Then use the same coin steps as the coin exercise.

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
python -m pytest challenges/28-combined-cost-and-change
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../practices/01-python-basics/study-guide.md).

---

Previous: [10 — Calculate Change Using Coins](../../practices/01-python-basics/06-integer-division/exercises/02-change-in-coins/README.md) · Next: End
