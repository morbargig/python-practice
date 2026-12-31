# 17 — Trace 5000 Seconds

Integer Division and Remainder · Trace table · Advanced

| | |
| --- | --- |
| Subject | Integer Division and Remainder |
| Exercise ID | `py.l01.t02` |
| Activity | Trace table |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Record every leftover while splitting 5000 seconds. |
| Prerequisites | The study guide diagram. Do this before py.l01.e07. |

## Task

Trace 5000 seconds by hand.

1. Store 5000 in `total_seconds`.
2. Store the whole hours in `hours`.
3. Store the leftover after the hours in `left`.
4. Store the whole minutes in `minutes`.
5. Store the leftover seconds in `seconds`.

Use the names `total_seconds`, `hours`, `left`, `minutes`, and `seconds`, in that order. Print `hours`, then `minutes`, then `seconds`, one number per line.

For 60 seconds the stored values are 60, 0, 60, 1, and 0. The program prints:

```text
0
1
0
```

Your program uses 5000 seconds. The check reads every name.

## Input

There is no input. The amount is 5000 seconds.

Do not call `input()`.

## Output

Print three lines: hours, minutes, and seconds.

Print only the result. Do not return it.

## Examples

No sample output is given for 5000 seconds. Compute that output by hand. The form above uses 60 seconds.

## Restrictions

- One hour is 3600 seconds. One minute is 60 seconds.
- Minutes and seconds must be from 0 to 59.

## Edge cases

- 5000 is more than one hour and less than two hours.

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

- Do not start the minutes from 5000. Start them from the leftover.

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
python -m pytest practices/01-python-basics/06-integer-division/exercises/06-trace-5000-seconds
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../study-guide.md).

---

Previous: [Split Tens and Ones](../13-split-tens-and-ones/README.md) · Next: [14 — Predict 125 Seconds](../04-predict-125-seconds/README.md)
