# 10 — Calculate Change Using Coins

| | |
| --- | --- |
| Exercise ID | `py.l01.e10` |
| Difficulty | Challenge |
| Learning objective | Subtract, then split the change into coins of 10, 5, and 1. |
| Prerequisites | py.l01.e07 |

## Task

Read a price and a payment. Both are whole numbers and are not negative. The payment is greater than or equal to the price. Print how many coins of 10, of 5, and of 1 make the change. Use as many coins of 10 as possible. Then use as many coins of 5 as possible. The rest is coins of 1.

## Input

Line 1 is the price. Line 2 is the payment.

Call `input()` with no message inside the parentheses.

## Output

Print three lines. Line 1 is the number of coins of 10. Line 2 is the number of coins of 5. Line 3 is the number of coins of 1.

Print only the result.

## Examples

### Example 1

Input:

```text
24
50
```

Output:

```text
2
1
1
```

### Example 2

Input:

```text
30
30
```

Output:

```text
0
0
0
```

## Restrictions

- Change is payment minus price.
- Use // and %.
- Do not use a loop.
- Do not use a list.

## Edge cases

- Change 0. Print 0, then 0, then 0.
- Change less than 5, such as 4. The result is 0, 0, and 4.
- Change less than 10 but not less than 5, such as 8. The result is 0, 1, and 3.

## Steps

1. Read the task.
2. Name the input.
3. Name the output.
4. Write the steps in words before you write code.
5. Write the code inside `main`.
6. Run the examples.
7. Check the edge cases.

## Hints

- Find the change first.
- The same // and % steps from the seconds exercise work here.
- The group sizes are 10 and then 5, not 3600 and 60.

## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
pytest practices/lesson-01/10-change-in-coins
```

The study guide is [study-guide.md](../../../curriculum/modules/py.l01-variables-io/study-guide.md).
