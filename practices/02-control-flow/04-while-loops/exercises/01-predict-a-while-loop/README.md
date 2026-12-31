# Predict a While Loop

Control Flow · Predict the output · Easy

| | |
| --- | --- |
| Subject | While Loops |
| Exercise ID | `py.m02.while.p01` |
| Activity | Predict the output |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Predict each pass and the line after the loop. |
| Prerequisites | py.m02.for.w01 |

## Task

Read this program. Predict what it prints.

```python
number = 3
while number > 0:
    print(number)
    number = number - 1
print("Go")
```

The loop prints, then updates `number`. When the condition is False, the loop stops. The last print is outside the loop.

Two other starts, so you can see the shape. They are not the program above.

Start at 1. The program prints 1, then `Go`.

Start at 0. The condition is already False, so the program prints only `Go`.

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
3
2
1
Go
```

### Example 2

Input:

The program reads no input.

A program that starts at 1 prints:

```text
1
Go
```

That is not the output of this exercise.

## Restrictions

- Work by hand before you run the shown program.
- Do not use a list.

## Edge cases

- The update happens after the print.
- `Go` is printed once, after the loop.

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

- Write the value before you subtract.
- Stop when the value is no longer greater than 0.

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
python -m pytest practices/02-control-flow/04-while-loops/exercises/01-predict-a-while-loop
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: Start · Next: [Count Up](../02-count-up/README.md)
