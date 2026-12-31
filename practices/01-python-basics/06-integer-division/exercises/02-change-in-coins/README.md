# 10 — Calculate Change Using Coins

Integer Division and Remainder · Write code · Challenge

| | |
| --- | --- |
| Subject | Integer Division and Remainder |
| Exercise ID | `py.l01.e10` |
| Activity | Write code |
| Difficulty | Challenge |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Subtract, then split the change into coins of 10, 5, and 1. |
| Prerequisites | py.l01.e07 and py.l01.t03 |

## Task

Read a price and a payment. Both are whole numbers and are not negative. The payment is greater than or equal to the price. Print how many coins of 10, of 5, and of 1 make the change. Use as many coins of 10 as possible. Then use as many coins of 5 as possible. The rest is coins of 1.

## Input

Line 1 is the price. Line 2 is the payment.

Call `input()` with no message inside the parentheses.

## Output

Print three lines: `tens`, `fives`, and `ones`. Use one `print` for the name and the value. The comma between them adds one space. Do not join them with `+`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
24
50
```

Output:

```text
tens 2
fives 1
ones 1
```
### Example 2

Input:

```text
30
30
```

Output:

```text
tens 0
fives 0
ones 0
```

## Restrictions

- Change is payment minus price.
- Use // and %.
- Do not use a loop.
- Do not use a list.

## Edge cases

- Change 0 prints `tens 0`, `fives 0`, and `ones 0`.
- Change less than 5, such as 4, has ones only.
- Change 8 has one coin of 5 and three coins of 1.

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

- Find the change first.
- The same // and % steps from the seconds exercise work here.
- The group sizes are 10 and then 5, not 3600 and 60.
- A worked diagram is in the study guide.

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
python -m pytest practices/01-python-basics/06-integer-division/exercises/02-change-in-coins
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../study-guide.md).

---

Previous: [26 — Explain the Largest Coin](../10-explain-largest-coin/README.md) · Next: [28 — Cost and Change](../../../../../challenges/28-combined-cost-and-change/README.md)
