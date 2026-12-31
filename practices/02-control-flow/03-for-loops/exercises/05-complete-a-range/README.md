# Complete a Range

Control Flow · Complete the code · Easy

| | |
| --- | --- |
| Subject | For Loops |
| Exercise ID | `py.m02.for.c01` |
| Activity | Complete the code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Fill a range so the stop value is included. |
| Prerequisites | py.m02.for.t01 |

## Task

Read N and print 1 through N. N is included. If N is less than 1, print no lines.

```python
limit = int(input())
for number in range(1, ???):
    print(number)
```

Replace `???` so the loop prints 1 through N. The starter only reads N.

## Input

Line 1 is N.

`exercise.py` already reads that line. Do not call `input()` again.

## Output

Print one integer per line, or no lines.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
3
```

Output:

```text
1
2
3
```

### Example 2

Input:

```text
0
```

Output:

Print no lines.

## Restrictions

- Do not use a list.
- Do not add a library.
- Use for and range().
- Do not use while.

## Edge cases

- The stop must be one past N.
- An empty range prints nothing.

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

- The second value in `range` is not printed.
- Add 1 to N.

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
python -m pytest practices/02-control-flow/03-for-loops/exercises/05-complete-a-range
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Trace a Loop](../04-trace-a-loop/README.md) · Next: [Fix the Stop Value](../06-fix-the-stop-value/README.md)
