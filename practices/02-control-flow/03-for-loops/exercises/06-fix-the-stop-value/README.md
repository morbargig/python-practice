# Fix the Stop Value

Control Flow · Find and fix a bug · Easy

| | |
| --- | --- |
| Subject | For Loops |
| Exercise ID | `py.m02.for.d01` |
| Activity | Find and fix a bug |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Include the last integer of a counted loop. |
| Prerequisites | py.m02.for.c01 |

## Task

Read N. Print 1 through N, including N. If N is less than 1, print no lines. The program in `buggy.py` stops too early.

Read `buggy.py`. Write the fixed program in `exercise.py`.

## Input

Line 1 is N.

Call `input()` with no message inside the parentheses.

## Output

Print one integer per line, or no lines.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
1
```

Output:

```text
1
```

### Example 2

Input:

```text
4
```

Output:

```text
1
2
3
4
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Use for and range().
- Do not use while.

## Edge cases

- N equal to 1 must print 1.
- The stop value of range is not printed.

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

- Look at the second value passed to `range`.
- N has to be a visited value.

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
python -m pytest practices/02-control-flow/03-for-loops/exercises/06-fix-the-stop-value
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Complete a Range](../05-complete-a-range/README.md) · Next: [Print Even Numbers](../07-print-even-numbers/README.md)
