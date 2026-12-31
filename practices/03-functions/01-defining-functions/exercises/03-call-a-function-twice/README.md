# Call a Function Twice

Defining Functions · Write code · Easy

| | |
| --- | --- |
| Subject | Defining Functions |
| Exercise ID | `py.m03.def.e02` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Run the same function a second time without copying its lines. |
| Prerequisites | py.m03.def.e01 |

## Task

Define `print_mark` above `main`. The function prints `*`.

Call `print_mark` twice from `main`.

Do not write the print line twice inside the function. One definition is enough.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print two lines. Each line is `*`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

The program reads no input.

Output:

```text
*
*
```

## Restrictions

- Do not pass a value into a function. The parentheses stay empty.
- Do not use a list.
- Do not add a library.
- Do not return a value.

## Edge cases

- Two calls print two lines.
- One call would print only one line. This task needs two calls.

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

- Call the function on one line.
- Call it again on the next line.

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
python -m pytest practices/03-functions/01-defining-functions/exercises/03-call-a-function-twice
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Print a Welcome](../02-print-a-welcome/README.md) · Next: [Two Functions in Order](../04-two-functions-in-order/README.md)
