# Call the Right Message

Combined challenges · Combined challenge · Challenge

| | |
| --- | --- |
| Subject | Combined challenge |
| Exercise ID | `py.m03.def.m01` |
| Activity | Combined challenge |
| Difficulty | Challenge |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Choose a function with a condition, then call it a counted number of times. |
| Prerequisites | py.m03.def.w01 |

## Task

Join functions you can define with a condition and a counted loop.

Define these functions above `main`. The parentheses stay empty.

- `print_start` prints `Start`.
- `print_yes` prints `Yes`.
- `print_no` prints `No`.
- `print_answer` reads one integer. If the integer is greater than 0, it calls `print_yes`. Otherwise it calls `print_no`.

`main` does this:

1. Call `print_start` once.
2. Read how many answers to handle.
3. Call `print_answer` once for each answer.

If the count is less than 1, call `print_start` and print nothing else.

Greater than does not include 0. An answer of 0 prints `No`.

## Input

Line 1 is how many answers. Each later line is one answer, an integer.

Call `input()` with no message inside the parentheses.

## Output

Print `Start`. Then print `Yes` or `No` for each answer.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
2
4
-3
```

Output:

```text
Start
Yes
No
```

### Example 2

Input:

```text
0
```

Output:

```text
Start
```

## Restrictions

- Do not pass a value into a function. The parentheses stay empty.
- `print_answer` reads the answer and chooses the call.
- Do not use a list.
- Do not add a library.
- Do not return a value.

## Edge cases

- A count of 0 prints `Start` only.
- An answer of 0 prints `No`.
- A negative answer prints `No`.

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

- Write the four functions before `main`.
- The condition belongs inside `print_answer`.
- The loop that counts the calls belongs in `main`.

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
python -m pytest challenges/35-call-the-right-message
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [Defining Functions](../../practices/03-functions/01-defining-functions/README.md).

The module page is [Functions](../../practices/03-functions/README.md).

---

Previous: [Combined Loop Challenge](../34-combined-loop-challenge/README.md) · Next: [Expert Algorithms](../../practices/14-expert-algorithms/README.md)
