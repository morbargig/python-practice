# 20 — Fix an Item Cost

Arithmetic Operators · Find and fix a bug · Easy

| | |
| --- | --- |
| Subject | Arithmetic Operators |
| Exercise ID | `py.l01.d02` |
| Activity | Find and fix a bug |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Find why two strings cannot be multiplied. |
| Prerequisites | py.l01.c02 |

## Task

This program should read a price and a quantity and print the cost. It stops with an error. The same program is in `buggy.py`.

```python
price = input()
quantity = input()
print(price * quantity)
```

Python cannot multiply two strings. Write a fixed program in `exercise.py`.

## Input

Line 1 is the price. Line 2 is the quantity. Both are whole numbers and are not negative.

Call `input()` with no message inside the parentheses.

## Output

Print one integer. It is price times quantity.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
10
3
```

Output:

```text
30
```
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

## Restrictions

- The cost is price times quantity. Do not use a loop.

## Edge cases

- A quantity of 0 gives cost 0.
- A price of 0 gives cost 0.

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

- Convert both lines before you multiply.

</details>

## Buggy program

Read `buggy.py`. You can run it from this folder:

```bash
python buggy.py
```

Write the fixed program in `exercise.py`. The unfinished `main` raises `NotImplementedError`.

## Test

From the repository root:

```bash
python -m pytest practices/01-python-basics/05-arithmetic/exercises/06-debug-item-cost
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../study-guide.md).

---

Previous: [23 — Complete One Item Cost](../08-complete-one-item/README.md) · Next: [Predict Precedence](../09-predict-precedence/README.md)
