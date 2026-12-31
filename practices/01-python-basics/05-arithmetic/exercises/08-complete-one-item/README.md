# 23 — Complete One Item Cost

Arithmetic Operators · Complete the code · Easy

| | |
| --- | --- |
| Subject | Arithmetic Operators |
| Exercise ID | `py.l01.c02` |
| Activity | Complete the code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Finish a program that multiplies price by quantity. |
| Prerequisites | py.l01.e05 |

## Task

The price and the quantity are already read in `exercise.py`. Print the cost of that one item.

## Input

Line 1 is the price. Line 2 is the quantity. Both are whole numbers and are not negative.

`exercise.py` already reads those lines. Do not call `input()` again.

## Output

Print one integer.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
6
4
```

Output:

```text
24
```
### Example 2

Input:

```text
8
0
```

Output:

```text
0
```

## Restrictions

- Cost is price times quantity.

## Edge cases

- A quantity of 0 gives cost 0.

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

- Use * .

</details>

## How to submit

`exercise.py` already reads the input. Replace `raise NotImplementedError` with the missing lines.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/01-python-basics/05-arithmetic/exercises/08-complete-one-item
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../study-guide.md).

---

Previous: [06 — Convert Minutes to Seconds](../03-minutes-to-seconds/README.md) · Next: [20 — Fix an Item Cost](../06-debug-item-cost/README.md)
