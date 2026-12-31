# Print the First Element

Data Structures · Write code · Beginner

| | |
| --- | --- |
| Subject | Lists |
| Exercise ID | `py.m04.list.e01` |
| Activity | Write code |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Create a list and read the first element. |
| Prerequisites | py.m04.list.p01 |

## Task

Read three integers, one on each line. Store them in a list. Print the first element.

## Input

Line 1 is the first integer.

Line 2 is the second integer.

Line 3 is the third integer.

Call `input()` with no message inside the parentheses.

## Output

Print one line: the first element.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
4
7
2
```

Output:

```text
4
```

### Example 2

Input:

```text
9
9
9
```

Output:

```text
9
```

## Restrictions

- Store the three integers in a list.
- Use index `0`.
- Do not add a library.
- Do not print the whole list.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- Three equal values still print the first element.
- A negative first integer prints that negative value.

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

- Convert each line with `int()`.
- The first index is `0`.

</details>

## Where you write

Edit `exercise.py`. Write the program inside `main()`. Leave the last lines that call `main()`.

## How to submit

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/04-data-structures/lists/exercises/02-print-the-first-element
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

## Common mistakes

- The whole list is printed.
- Index `1` is used.
- The index `0` is printed instead of the element.

The subject page is [README.md](../../README.md).

---

Previous: [Predict an Element and an Index](../01-predict-an-element-and-an-index/README.md) · Next: [Print the Length](../03-print-the-length/README.md)
