# Trace a Returned Sum

Parameters and Return · Trace table · Easy

| | |
| --- | --- |
| Subject | Parameters and Return |
| Exercise ID | `py.m03.param.t01` |
| Activity | Trace table |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Trace the parameters and the returned sum. |
| Prerequisites | py.m03.param.e02 |

## Task

Trace this program by hand. Print four labeled lines. Do not copy the program into `exercise.py`.

```python
def add(left, right):
    total = left + right
    return total


def main():
    result = add(2, 5)
    print(result)


if __name__ == "__main__":
    main()
```

Print one line for each name, in this order:

```text
left VALUE
right VALUE
total VALUE
returned VALUE
```

A different call can use different numbers. Those calls are not this exercise.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print four labeled lines for the call `add(2, 5)`.

## Examples

### Example 1 — this exercise

Input:

The program reads no input.

Output:

Compute the four lines by hand. This page does not show the values for `add(2, 5)`.

### Example 2 — a different call

`add(1, 1)` would use `left 1` and `right 1`. That is not this exercise.

## Restrictions

- Use the labels `left`, `right`, `total`, and `returned`.
- Print one space between the label and the value.
- Do not use a list.
- Do not add a library.

## Edge cases

- `total` and `returned` hold the same sum.
- The call uses `2` and `5`, not `1` and `1`.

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

- `left` stores the first argument.
- `returned` is the value that `add` gives back.

</details>

## Where you write

Edit `exercise.py`. Write the four print lines inside `main()`. Leave the last lines that call `main()`.

## How to submit

The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/02-parameters-and-return/exercises/04-trace-a-returned-sum
```

A test failure names the check, the expected lines, the printed lines, a hint, and a page to review.

## Common mistakes

- Only the final sum is printed.
- The labels are missing.
- The values from the different call `add(1, 1)` are printed.

The subject page is [README.md](../../README.md).

---

Previous: [Add Two Values](../03-add-two-values/README.md) · Next: [Complete the Return](../05-complete-the-return/README.md)
