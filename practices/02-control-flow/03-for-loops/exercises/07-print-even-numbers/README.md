# Print Even Numbers

Control Flow · Write code · Easy

| | |
| --- | --- |
| Subject | For Loops |
| Exercise ID | `py.m02.for.e03` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Visit even integers with a step. |
| Prerequisites | py.m02.for.d01 |

## Task

Read N. Print the even integers from 1 through N, one per line. 1 is not even. If there is no even integer in that range, print no lines.

## Input

Line 1 is N.

Call `input()` with no message inside the parentheses.

## Output

Print one even integer per line, or no lines.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
7
```

Output:

```text
2
4
6
```

### Example 2

Input:

```text
2
```

Output:

```text
2
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Use for and range().
- Do not use while.

## Edge cases

- 1 prints no lines.
- 2 prints only 2.
- N itself is printed when it is even.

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

- Start at 2.
- Step by 2.
- Stop after N.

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
python -m pytest practices/02-control-flow/03-for-loops/exercises/07-print-even-numbers
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Fix the Stop Value](../06-fix-the-stop-value/README.md) · Next: [Print Odd Numbers](../08-print-odd-numbers/README.md)
