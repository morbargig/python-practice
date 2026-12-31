# Largest of Two

Control Flow · Write code · Easy

| | |
| --- | --- |
| Subject | Conditions |
| Exercise ID | `py.m02.cond.e03` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Print the larger of two integers. |
| Prerequisites | py.m02.cond.c01 |

## Task

Read two integers. Print the larger value. If they are equal, print that value once.

## Input

Line 1 is the first integer. Line 2 is the second integer.

Call `input()` with no message inside the parentheses.

## Output

Print one integer.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
3
9
```

Output:

```text
9
```

### Example 2

Input:

```text
4
4
```

Output:

```text
4
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Do not use max().
- Do not use a loop.

## Edge cases

- Equal values print that number once.
- The larger of two negatives is the one closer to zero.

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

- Compare the two names.
- One branch prints the first. The other prints the second.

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
python -m pytest practices/02-control-flow/02-conditions/exercises/05-largest-of-two
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Complete the Else](../04-complete-the-else/README.md) · Next: [Smallest of Two](../06-smallest-of-two/README.md)
