# Increasing Input

Combined challenges · Combined challenge · Advanced

| | |
| --- | --- |
| Subject | Combined challenge |
| Exercise ID | `py.m02.m04` |
| Activity | Combined challenge |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Compare each value with the previous value. |
| Prerequisites | py.m02.m03 |

## Task

Read N, then N integers. N is at least 1. Print `Yes` when each integer is greater than the one before it. Print `No` otherwise. One integer is `Yes`. Equal values are `No`. Do not store the integers in a list.

## Input

Line 1 is N. The next N lines are integers.

Call `input()` with no message inside the parentheses.

## Output

Print `Yes` or `No`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
3
1
2
3
```

Output:

```text
Yes
```

### Example 2

Input:

```text
3
1
3
2
```

Output:

```text
No
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Keep only the previous value.

## Edge cases

- One value has no earlier value, so it is Yes.
- Equal neighbors are No.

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

- Store the first integer.
- Compare each new integer with the stored one, then replace the stored one.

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
python -m pytest challenges/32-increasing-input
```

A test failure shows the input, the expected output, and the output your program printed.

The module page is [Control Flow](../../practices/02-control-flow/README.md).

---

Previous: [Divisibility Statistics](../31-divisibility-statistics/README.md) · Next: [Number Pattern](../33-number-pattern/README.md)
