# Predict a Running Total

Basic Counters and Accumulators · Predict the output · Easy

| | |
| --- | --- |
| Subject | Basic Counters and Accumulators |
| Exercise ID | `py.m02.cnt.p01` |
| Activity | Predict the output |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Predict an accumulator that starts at zero. |
| Prerequisites | py.m02.nest.w01 |

## Task

Read this program. Predict what it prints.

```python
total = 0
for number in range(1, 4):
    total = total + number
print(total)
```

`total` starts at 0. Each pass adds the loop variable.

Two smaller totals, so you can see the update. They are not the program above.

Adding 1 and then 2 stores 3.

Adding 4 and then 1 stores 5.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print the same line the program would print.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

The program reads no input.

Output:

```text
6
```

### Example 2

Input:

The program reads no input.

A program that adds 1 and then 2 prints:

```text
3
```

That is not the output of this exercise.

## Restrictions

- Work by hand before you run the shown program.
- Do not use sum().
- Do not use a list.

## Edge cases

- The start value is 0.
- The printed value is the last total.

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

- Write the total after each addition.
- Start at 0. Add 1, then 2, then 3.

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
python -m pytest practices/02-control-flow/06-basic-counters/exercises/01-predict-a-running-total
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: Start · Next: [Print with a Counter](../02-print-with-a-counter/README.md)
