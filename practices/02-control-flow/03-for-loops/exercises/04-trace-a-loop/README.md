# Trace a Loop

Control Flow · Trace table · Easy

| | |
| --- | --- |
| Subject | For Loops |
| Exercise ID | `py.m02.for.t01` |
| Activity | Trace table |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Write the loop variable and the printed value on each pass. |
| Prerequisites | py.m02.for.e02 |

## Task

Trace this loop by hand.

```python
for number in range(1, 4):
    print(number)
```

Use the name `number`. Print `number` on each pass. The check reads each value stored in `number`.

A shorter loop, `range(1, 3)`, has this trace:

```text
1
2
```

Your trace uses `range(1, 4)`.

## Input

There is no input.

Do not call `input()`.

## Output

Print one number per pass.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

The program reads no input.

Output:

```text
1
2
3
```

## Restrictions

- Print the trace. Do not print only the final number.
- Do not use a list.

## Edge cases

- 4 is the stop value. It is not a pass.
- The loop variable changes before each print.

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

- Start the variable at 1.
- Add 1 for each new pass.
- Stop before 4.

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
python -m pytest practices/02-control-flow/03-for-loops/exercises/04-trace-a-loop
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Print N to 1](../03-print-n-to-1/README.md) · Next: [Complete a Range](../05-complete-a-range/README.md)
