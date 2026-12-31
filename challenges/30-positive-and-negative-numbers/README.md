# Positive and Negative Numbers

Combined challenges · Combined challenge · Intermediate

| | |
| --- | --- |
| Subject | Combined challenge |
| Exercise ID | `py.m02.m02` |
| Activity | Combined challenge |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Count two kinds of values until a sentinel. |
| Prerequisites | py.m02.m01 |

## Task

Read integers until you read 0. Print `positive` and how many values were greater than zero. Then print `negative` and how many were less than zero. Do not count 0. Use one `print` for the name and the value. Do not join them with `+`. If the first value is 0, both counts are 0.

## Input

One integer per line. The last integer is 0.

Call `input()` with no message inside the parentheses.

## Output

Print `positive` and the positive count. Then print `negative` and the negative count.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
3
-1
0
```

Output:

```text
positive 1
negative 1
```

### Example 2

Input:

```text
0
```

Output:

```text
positive 0
negative 0
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Use while.
- Do not use for or range().

## Edge cases

- Zero stops the loop and is not counted.
- An immediate zero prints two zeros.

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

- Keep two counters.
- Test greater than zero and less than zero separately.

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
python -m pytest challenges/30-positive-and-negative-numbers
```

A test failure shows the input, the expected output, and the output your program printed.

The module page is [Control Flow](../../practices/02-control-flow/README.md).

---

Previous: [Number Statistics](../29-number-statistics/README.md) · Next: [Divisibility Statistics](../31-divisibility-statistics/README.md)
