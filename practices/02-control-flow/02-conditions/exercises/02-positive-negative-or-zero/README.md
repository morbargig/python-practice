# Positive, Negative, or Zero

Control Flow · Write code · Easy

| | |
| --- | --- |
| Subject | Conditions |
| Exercise ID | `py.m02.cond.e01` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Choose one of three labels with if, elif, and else. |
| Prerequisites | py.m02.cond.p01 |

## Task

Read one integer. Print `Positive` when it is greater than zero. Print `Negative` when it is less than zero. Print `Zero` when it is zero. Print only one label.

## Input

Line 1 is an integer.

Call `input()` with no message inside the parentheses.

## Output

Print one word: `Positive`, `Negative`, or `Zero`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
4
```

Output:

```text
Positive
```

### Example 2

Input:

```text
-4
```

Output:

```text
Negative
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Print only one of the three words.

## Edge cases

- 0 has its own label.
- Only one label is printed.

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

- Use `elif` for the second test.
- The last case can be `else`.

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
python -m pytest practices/02-control-flow/02-conditions/exercises/02-positive-negative-or-zero
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Predict One Branch](../01-predict-one-branch/README.md) · Next: [Even or Odd](../03-even-or-odd/README.md)
