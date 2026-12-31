# Trace a Walk Through a List

Data Structures · Trace table · Easy

| | |
| --- | --- |
| Subject | Lists |
| Exercise ID | `py.m04.list.t01` |
| Activity | Trace table |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Trace each index and each element in a short list. |
| Prerequisites | py.m04.list.e02 |

## Task

Trace this program by hand. Print one labeled line for each element. Do not copy the program into `exercise.py`.

```python
numbers = [4, 7, 2]
for index in range(len(numbers)):
    print(index, numbers[index])
```

Print one line for each pass, in this order:

```text
index INDEX element ELEMENT
```

Use one space between each part.

A different list can use different numbers. Those lists are not this exercise.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print three labeled lines for the list `[4, 7, 2]`.

## Examples

### Example 1 — this exercise

Input:

The program reads no input.

Output:

Compute the three lines by hand. This page does not show the values for `[4, 7, 2]`.

### Example 2 — a different list

The list `[8, 1]` would use indexes `0` and `1`. That is not this exercise.

## Restrictions

- Use the labels `index` and `element`.
- Print one space between the parts.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- The first index is `0`.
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

- Start at index `0`.
- The element is the value at that index.

</details>

## Where you write

Edit `exercise.py`. Write the three print lines inside `main()`. Leave the last lines that call `main()`.

## How to submit

The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/04-data-structures/lists/exercises/04-trace-a-walk
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

## Common mistakes

- Only the numbers are printed.
- The labels are missing.
- The walk starts at index `1`.

The subject page is [README.md](../../README.md).

---

Previous: [Print the Length](../03-print-the-length/README.md) · Next: [Complete the Last Index](../05-complete-the-last-index/README.md)
