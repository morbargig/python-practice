# Predict One Branch

Control Flow · Predict the output · Beginner

| | |
| --- | --- |
| Subject | Conditions |
| Exercise ID | `py.m02.cond.p01` |
| Activity | Predict the output |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Predict which branch runs for a boundary value. |
| Prerequisites | py.m02.cmp.w01 |

## Task

Read this program. Predict what it prints.

```python
score = 59
if score >= 60:
    print("Pass")
else:
    print("Fail")
print("Done")
```

`if` chooses the first branch. `else` runs when that test is False. The last `print` is outside the branches, so it always runs.

Two other scores, so you can see the shape. They are not the program above.

Score 60 prints `Pass`, then `Done`.

Score 80 prints `Pass`, then `Done`.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print the same lines the program would print.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

The program reads no input.

Output:

```text
Fail
Done
```

### Example 2

Input:

The program reads no input.

A program with score 60 prints:

```text
Pass
Done
```

That is not the output of this exercise.

## Restrictions

- Work by hand before you run the shown program.
- Do not use a list.

## Edge cases

- 59 is not greater than or equal to 60.
- `Done` is printed after the branch.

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

- Test `59 >= 60` before you choose a branch.
- A print after the whole `if` still runs.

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
python -m pytest practices/02-control-flow/02-conditions/exercises/01-predict-one-branch
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: Start · Next: [Positive, Negative, or Zero](../02-positive-negative-or-zero/README.md)
