# Trace a Walk Through a Word

Data Structures · Trace table · Easy

| | |
| --- | --- |
| Subject | Strings |
| Exercise ID | `py.m04.str.t01` |
| Activity | Trace table |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Trace each index and each character in a short word. |
| Prerequisites | py.m04.str.e02 |

## Task

Trace this program by hand. Print one labeled line for each character. Do not copy the program into `exercise.py`.

```python
word = "cat"
for index in range(len(word)):
    print(index, word[index])
```

Print one line for each pass, in this order:

```text
index INDEX character CHARACTER
```

Use one space between each part.

A different word can use different letters. Those words are not this exercise.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print three labeled lines for the word `cat`.

## Examples

### Example 1 — this exercise

Input:

The program reads no input.

Output:

Compute the three lines by hand. This page does not show the values for `cat`.

### Example 2 — a different word

The word `hi` would use indexes `0` and `1`. That is not this exercise.

## Restrictions

- Use the labels `index` and `character`.
- Print one space between the parts.
- Do not use a list.
- Do not add a library.

## Edge cases

- The first index is `0`.
- The last index of `cat` is `2`.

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
- The character is the letter at that index.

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
python -m pytest practices/04-data-structures/strings/exercises/04-trace-a-walk
```

A test failure names the check, the expected lines, the printed lines, a hint, and a page to review.

## Common mistakes

- Only the letters are printed.
- The labels are missing.
- The walk starts at index `1`.

The subject page is [README.md](../../README.md).

---

Previous: [Print the Length](../03-print-the-length/README.md) · Next: [Complete the Last Index](../05-complete-the-last-index/README.md)
