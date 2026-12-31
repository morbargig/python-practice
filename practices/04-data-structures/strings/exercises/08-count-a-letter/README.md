# Count a Letter

Data Structures · Write code · Intermediate

| | |
| --- | --- |
| Subject | Strings |
| Exercise ID | `py.m04.str.e04` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Count how many times one letter appears in a string. |
| Prerequisites | py.m04.str.e03, py.m02.cnt.e01 |

## Task

Read one string. Then read one letter. Print how many times that letter appears in the string.

The letter is one character. The count can be `0`. Uppercase and lowercase are different. `A` and `a` are not the same letter.

## Input

Line 1 is the string. The line may be empty.

Line 2 is the letter.

Call `input()` with no message inside the parentheses.

## Output

Print one line: the count.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
banana
a
```

Output:

```text
3
```

### Example 2

Input:

```text
code
z
```

Output:

```text
0
```

### Example 3

Input:

```text
Apple
a
```

Output:

```text
0
```

## Restrictions

- Walk the string with a loop.
- Use a counter. Start the counter at `0` before the loop.
- Compare characters with `==`.
- Do not use a list.
- Do not add a library.
- Do not use a string method that counts for you.

## Edge cases

- A missing letter prints `0`.
- An empty string prints `0`.
- `A` and `a` are different.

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

- Start the counter before the loop.
- Add `1` when the current character equals the letter.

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
python -m pytest practices/04-data-structures/strings/exercises/08-count-a-letter
```

A test failure names the check, the expected lines, the printed lines, a hint, and a page to review.

## Common mistakes

- The counter starts inside the loop.
- Uppercase and lowercase are treated as the same letter.
- The matching characters are printed instead of the count.

The subject page is [README.md](../../README.md).

---

Previous: [Print Each Character](../07-print-each-character/README.md) · Next: [Build a New String Without Spaces](../09-build-without-spaces/README.md)
