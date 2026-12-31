# Read Two Lines

Input and Output · Write code · Easy

| | |
| --- | --- |
| Subject | Input and Output |
| Exercise ID | `py.m01.io.e02` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Read two lines and print each line unchanged. |
| Prerequisites | py.l01.e02 |

## Task

Read a city, then a country. Print the city. Then print the country.

## Input

Two lines. The first line is the city. The second line is the country.

Call `input()` with no message inside the parentheses.

## Output

Print two lines. Copy the city and the country exactly.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
Haifa
Israel
```

Output:

```text
Haifa
Israel
```

## Restrictions

- Call `input()` twice.
- Do not use a condition or a loop.

## Edge cases

- A city can contain a space. `Tel Aviv` is one line.
- The capital letters must match.

## Steps

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Divide the problem into small steps. An algorithm is those steps.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution in your own words.

## How to submit

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/01-python-basics/03-input-and-output/exercises/06-read-two-lines
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Predict a Space](../05-predict-a-space/README.md) · Next: [Fix an Input Prompt](../07-fix-an-input-prompt/README.md)
