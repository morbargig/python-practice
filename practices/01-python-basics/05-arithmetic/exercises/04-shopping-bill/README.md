# 08 — Calculate a Shopping Bill

Arithmetic Operators · Write code · Intermediate

| | |
| --- | --- |
| Subject | Arithmetic Operators |
| Exercise ID | `py.l01.e08` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Multiply each price by its quantity, then add the two costs. |
| Prerequisites | py.l01.e05 and py.l01.c02 |

## Task

A shopper buys two items. Read the price and the quantity of each item. Print the total cost.

## Input

Four lines. Line 1 is the price of item 1. Line 2 is the quantity of item 1. Line 3 is the price of item 2. Line 4 is the quantity of item 2. Every value is a whole number and is not negative.

Call `input()` with no message inside the parentheses.

## Output

Print one integer. It is the total cost.

Print only the result. Do not return it.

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

- The cost of one item is price times quantity.
- Do not use a list or a loop.
- Do not use sum().

## Edge cases

- A quantity can be 0. That item adds 0 to the bill.
- A price can be 0.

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

- Find the cost of item 1.
- Find the cost of item 2.
- Add those two costs.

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
python -m pytest practices/01-python-basics/05-arithmetic/exercises/04-shopping-bill
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../study-guide.md).

---

Previous: [Trace a Two-Step Cost](../11-trace-a-two-step-cost/README.md) · Next: [13 — Predict Three Divisions](../../../06-integer-division/exercises/03-predict-three-divisions/README.md)
