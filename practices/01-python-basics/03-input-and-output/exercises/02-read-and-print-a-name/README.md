# 02 — Read and Print a Name

Input and Output · Write code · Beginner

| | |
| --- | --- |
| Subject | Input and Output |
| Exercise ID | `py.l01.e02` |
| Activity | Write code |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Read one string with input() and print it in a sentence. |
| Prerequisites | py.l01.e01 |

## Task

Read one name from one line. Print Hello, and then the name. Put a comma and one space after Hello.

## Input

One line. The line is the name. The name has no extra spaces.

Call `input()` with no message inside the parentheses.

## Output

One line in this form: Hello, Ada

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
Ada
```

Output:

```text
Hello, Ada
```
### Example 2

Input:

```text
Noa
```

Output:

```text
Hello, Noa
```

## Restrictions

- Call input() with no message inside the parentheses.
- Do not convert the name to a number.
- Do not import a library.
- Do not join the text with +. Use one print with two values.

## Edge cases

- A name can be one letter, such as A. The output is Hello, A
- Keep the comma and the space.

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

- input() gives you a string.
- Print `Hello,` and the name in one print. The comma between those two values adds one space.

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
python -m pytest practices/01-python-basics/03-input-and-output/exercises/02-read-and-print-a-name
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../study-guide.md).

---

Previous: [Predict a New Value](../../../01-variables/exercises/03-predict-a-new-value/README.md) · Next: [Print Two Values](../04-print-two-values/README.md)
