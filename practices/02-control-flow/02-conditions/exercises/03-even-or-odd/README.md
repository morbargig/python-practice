# Even or Odd

Control Flow · Write code · Easy

| | |
| --- | --- |
| Subject | Conditions |
| Exercise ID | `py.m02.cond.e02` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Use the remainder to choose even or odd. |
| Prerequisites | py.m02.cond.e01 |

## Task

Read one integer. Print `Even` when the remainder after division by 2 is 0. Otherwise print `Odd`. Zero is even. A negative even number is even.

## Input

Line 1 is an integer.

Call `input()` with no message inside the parentheses.

## Output

Print `Even` or `Odd`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
4
```

Output:

```text
Even
```

### Example 2

Input:

```text
7
```

Output:

```text
Odd
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Use `%` to test the remainder.
- Do not use a loop.

## Edge cases

- 0 is even.
- -2 is even.
- -3 is odd.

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

- `number % 2` is 0 for an even integer.
- Zero divided by 2 leaves remainder 0.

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
python -m pytest practices/02-control-flow/02-conditions/exercises/03-even-or-odd
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Positive, Negative, or Zero](../02-positive-negative-or-zero/README.md) · Next: [Complete the Else](../04-complete-the-else/README.md)
