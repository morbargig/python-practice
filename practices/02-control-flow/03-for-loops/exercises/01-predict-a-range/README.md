# Predict a Range

Control Flow · Predict the output · Beginner

| | |
| --- | --- |
| Subject | For Loops |
| Exercise ID | `py.m02.for.p01` |
| Activity | Predict the output |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Predict the values range() visits, including a negative step. |
| Prerequisites | py.m02.cond.e11 |

## Task

Read this program. Predict what it prints.

```python
for number in range(5, 0, -2):
    print(number)
```

`range(start, stop, step)` begins at start. It stops before stop. A negative step walks backward.

Two other ranges, so you can see the shape. They are not the program above.

`range(1, 4)` prints 1, 2, and 3.

`range(2, 7, 2)` prints 2, 4, and 6.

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
5
3
1
```

### Example 2

Input:

The program reads no input.

A program that uses `range(1, 4)` prints:

```text
1
2
3
```

That is not the output of this exercise.

## Restrictions

- Work by hand before you run the shown program.
- Do not use a list.

## Edge cases

- The stop value 0 is not printed.
- The step is -2.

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

- Start at 5.
- Subtract 2 until the next value would pass the stop.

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
python -m pytest practices/02-control-flow/03-for-loops/exercises/01-predict-a-range
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: Start · Next: [Print 1 to N](../02-print-1-to-n/README.md)
