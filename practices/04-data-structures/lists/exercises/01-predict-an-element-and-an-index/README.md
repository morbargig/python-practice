# Predict an Element and an Index

Data Structures · Predict the output · Beginner

| | |
| --- | --- |
| Subject | Lists |
| Exercise ID | `py.m04.list.p01` |
| Activity | Predict the output |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Predict the printed element, length, and last element. |
| Prerequisites | py.m02.for.e01, py.m02.cnt.e01, py.m03.param.e01 |

## Task

Read this program. Do not copy it into `exercise.py`. Predict what it prints. Print only that output.

```python
numbers = [4, 7, 2]
print(numbers[0])
print(len(numbers))
print(numbers[2])
```

`numbers[0]` is an element. `0` is an index.

A shorter check, so you can see the shape. It is not the program above.

```python
print([9][0])
```

That program prints `9`.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print the same lines the program would print.

## Examples

### Example 1

Input:

The program reads no input.

Output:

Compute the lines by hand. This page does not show the output of the program in the task.

### Example 2

Input:

The program reads no input.

A program that only prints `[9][0]` prints:

```text
9
```

That is not the output of this exercise.

## Restrictions

- Work by hand before you run the shown program.
- Do not copy the shown program into `exercise.py`.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- The first index is `0`, not `1`.
- The last index of a list with 3 elements is `2`.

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

- Write the first element first.
- Then write the length.
- Then write the element at index `2`.

</details>

## Where you write

Edit `exercise.py`. Write the predicted lines inside `main()`. Leave the last lines that call `main()`.

Do not change the file name.

## How to submit

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/04-data-structures/lists/exercises/01-predict-an-element-and-an-index
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

## Common mistakes

- `raise NotImplementedError` is still inside `main()`.
- The indexes are printed instead of the elements.
- The first element is taken from index `1`.

The subject page is [README.md](../../README.md).

---

Previous: Start · Next: [Print the First Element](../02-print-the-first-element/README.md)
