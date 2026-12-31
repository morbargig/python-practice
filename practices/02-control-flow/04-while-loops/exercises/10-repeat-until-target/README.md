# Repeat Until the Target

Control Flow · Write code · Intermediate

| | |
| --- | --- |
| Subject | While Loops |
| Exercise ID | `py.m02.while.e06` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Compare each new input with a target value. |
| Prerequisites | py.m02.while.e05 |

## Task

The first integer is the target. Then read more integers. Print `No` for each integer that is not the target. Print `Yes` for the target and stop. Do not read past the target.

## Input

Line 1 is the target. Each later line is another integer. The target appears again.

Call `input()` with no message inside the parentheses.

## Output

Print `No` or `Yes` for each guess, and stop at `Yes`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
5
1
5
```

Output:

```text
No
Yes
```

### Example 2

Input:

```text
3
3
```

Output:

```text
Yes
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Use while.
- Do not use for or range().

## Edge cases

- The first guess may already be the target.
- Equal means Yes.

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

- Store the target before the loop.
- A different guess prints No and must be replaced by a new read.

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
python -m pytest practices/02-control-flow/04-while-loops/exercises/10-repeat-until-target
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Read Until Valid](../09-read-until-valid/README.md) · Next: [Convert a Counted Loop](../11-convert-a-counted-loop/README.md)
