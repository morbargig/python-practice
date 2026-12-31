# Trace the Counter

Control Flow · Trace table · Easy

| | |
| --- | --- |
| Subject | While Loops |
| Exercise ID | `py.m02.while.t01` |
| Activity | Trace table |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Show the counter after the update that ends the loop. |
| Prerequisites | py.m02.while.e02 |

## Task

Trace this loop. Include the update that makes the condition false.

```python
number = 1
while number <= 3:
    print(number)
    number = number + 1
```

Use the name `number`. Print each value the loop prints. The last stored value makes the condition false, so do not print it. The check still reads that last value.

A loop that stops at 2 looks like this:

```text
1
2
```

## Input

There is no input.

Do not call `input()`.

## Output

Print the values the loop prints, one per line. Do not print the last stored value.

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

- Print the values the loop prints.
- Store the last update in `number`. Do not print that value.
- Do not use a list.

## Edge cases

- The last stored value makes the condition false.
- That value is not printed.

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

- The print uses the value before the update.
- The next line stores the new value.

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
python -m pytest practices/02-control-flow/04-while-loops/exercises/04-trace-the-counter
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Countdown](../03-countdown/README.md) · Next: [Complete the Condition](../05-complete-the-condition/README.md)
