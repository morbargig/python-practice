# Divisibility Statistics

Combined challenges · Combined challenge · Intermediate

| | |
| --- | --- |
| Subject | Combined challenge |
| Exercise ID | `py.m02.m03` |
| Activity | Combined challenge |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Count and add the values in a range that share a divisor. |
| Prerequisites | py.m02.m02 |

## Task

Read start, stop, and a divisor. The divisor is not zero. Look at every integer from start through stop. Print `count` and how many are divisible by the divisor. Then print `sum` and their sum. Use one `print` for the name and the value. Do not join them with `+`. If start is greater than stop, both results are 0. Include 0 when it is in the range and divisible.

## Input

Line 1 is start. Line 2 is stop. Line 3 is the divisor.

Call `input()` with no message inside the parentheses.

## Output

Print `count` and the count. Then print `sum` and the sum.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
1
10
3
```

Output:

```text
count 3
sum 18
```

### Example 2

Input:

```text
5
1
1
```

Output:

```text
count 0
sum 0
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Do not use sum(), min(), or max().
- Do not use math.

## Edge cases

- A reversed range is empty.
- The sum of no values is 0.
- Negative multiples are included.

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

- Use one counter and one total.
- Add the integer only when the remainder is 0.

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
python -m pytest challenges/31-divisibility-statistics
```

A test failure shows the input, the expected output, and the output your program printed.

The module page is [Control Flow](../../practices/02-control-flow/README.md).

---

Previous: [Positive and Negative Numbers](../30-positive-and-negative-numbers/README.md) · Next: [Increasing Input](../32-increasing-input/README.md)
