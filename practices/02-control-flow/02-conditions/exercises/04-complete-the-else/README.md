# Complete the Else

Control Flow · Complete the code · Easy

| | |
| --- | --- |
| Subject | Conditions |
| Exercise ID | `py.m02.cond.c01` |
| Activity | Complete the code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Add the branch that runs when the test is false. |
| Prerequisites | py.m02.cond.e02 |

## Task

Read one integer. If it is less than zero, print `Negative`. Otherwise print `Not negative`.

Zero is not negative.

```python
number = int(input())
if number < 0:
    print("Negative")
```

The starter already reads `number`. Write the `if` branch and the `else` branch.

## Input

Line 1 is an integer.

`exercise.py` already reads that line. Do not call `input()` again.

## Output

Print `Negative` or `Not negative`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
-1
```

Output:

```text
Negative
```

### Example 2

Input:

```text
0
```

Output:

```text
Not negative
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Do not use a loop.

## Edge cases

- 0 uses the else branch.
- A positive number uses the else branch.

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

- `else` runs when the `if` test is False.
- Zero is not less than zero.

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
python -m pytest practices/02-control-flow/02-conditions/exercises/04-complete-the-else
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Even or Odd](../03-even-or-odd/README.md) · Next: [Largest of Two](../05-largest-of-two/README.md)
