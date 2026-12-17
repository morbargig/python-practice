# Explain One Label

| | |
| --- | --- |
| Exercise ID | `py.m02.cond.w01` |
| Activity | Explain the algorithm |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Explain why overlapping conditions print too many labels. |
| Prerequisites | py.m02.cond.e09 |

## Task

A score of 90 is greater than or equal to 90, 75, and 60.

Explain why separate `if` tests can print three labels, and why `elif` prints one label.

Use score 90 and score 59.

Write the explanation in `answer.md`. Replace `Write your explanation here.` Pytest does not grade the words.

## Input

There is no program input.

Do not call `input()`.

## Output

Write the explanation under `Answer:` in `answer.md`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

The program reads no input.

Output:

```text
90 is one label: Excellent
```

### Example 2

Input:

The program reads no input.

Output:

```text
59 is one label: Fail
```

## Restrictions

- Use short sentences.
- Use the words condition and branch.

## Edge cases

- 90 meets more than one `>=` test.
- 59 meets none of the pass tests.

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

- Say what `elif` skips.
- One score needs one branch.

## Test

From the repository root:

```bash
python -m pytest practices/02-control-flow/02-conditions/exercises/14-explain-one-label
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).
