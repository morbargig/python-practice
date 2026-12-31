# Complete the Last Index

Data Structures · Complete the code · Easy

| | |
| --- | --- |
| Subject | Lists |
| Exercise ID | `py.m04.list.c01` |
| Activity | Complete the code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Use the last index to read the last element. |
| Prerequisites | py.m04.list.t01 |

## Task

The program is already started in `exercise.py`. It reads three integers and stores them in `numbers`. It stores the last index in `last_index`.

The program does not print the last element yet. Write the missing print.

Do not change the line that stores `last_index`.

## Input

Line 1 is the first integer.

Line 2 is the second integer.

Line 3 is the third integer.

`exercise.py` already reads those lines. Do not call `input()` again.

## Output

Print one line: the last element.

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
2
```

### Example 2

Input:

```text
5
5
5
```

Output:

```text
5
```

## Restrictions

- Keep the name `last_index`.
- Print `numbers[last_index]`.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- Three equal values still print the last element.
- The last index is `len(numbers) - 1`.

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

- `last_index` already holds the last position.
- Print the element at that index.

</details>

## Where you write

Edit `exercise.py`. Replace `raise NotImplementedError` with the missing print. Leave the other lines.

## How to submit

The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/04-data-structures/lists/exercises/05-complete-the-last-index
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

## Common mistakes

- `last_index` is printed instead of the element.
- The first element is printed.
- The stored last index line is changed.

The subject page is [README.md](../../README.md).

---

Previous: [Trace a Walk Through a List](../04-trace-a-walk/README.md) · Next: [Fix the Last Element](../06-fix-the-last-element/README.md)
