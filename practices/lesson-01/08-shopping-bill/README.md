# 08 — Calculate a Shopping Bill

| | |
| --- | --- |
| Exercise ID | `py.l01.e08` |
| Difficulty | Exam Level |
| Learning objective | Multiply each price by its quantity, then add the two costs. |
| Prerequisites | py.l01.e05 |

## Task

A shopper buys two items. Read the price and the quantity of each item. Print the total cost.

## Input

Four lines. Line 1 is the price of item 1. Line 2 is the quantity of item 1. Line 3 is the price of item 2. Line 4 is the quantity of item 2. Every value is a whole number and is not negative.

Call `input()` with no message inside the parentheses.

## Output

Print one integer. It is the total cost.

Print only the result.

## Examples

### Example 1

Input:

```text
10
2
3
4
```

Output:

```text
32
```

### Example 2

Input:

```text
5
0
4
1
```

Output:

```text
4
```

## Restrictions

- Cost of one item is price times quantity.
- Do not use a list or a loop.
- Do not use sum().

## Edge cases

- A quantity can be 0. That item adds 0 to the bill.
- A price can be 0.

## Steps

1. Read the task.
2. Name the input.
3. Name the output.
4. Write the steps in words before you write code.
5. Write the code inside `main`.
6. Run the examples.
7. Check the edge cases.

## Hints

- Find the cost of item 1.
- Find the cost of item 2.
- Add those two costs.

## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
pytest practices/lesson-01/08-shopping-bill
```

The study guide is [study-guide.md](../../../curriculum/modules/py.l01-variables-io/study-guide.md).
