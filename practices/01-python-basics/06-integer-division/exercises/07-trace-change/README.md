# 18 — Trace Change of 54

Integer Division and Remainder · Trace table · Challenge

| | |
| --- | --- |
| Subject | Integer Division and Remainder |
| Exercise ID | `py.l01.t03` |
| Activity | Trace table |
| Difficulty | Challenge |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Record the change and each coin step. |
| Prerequisites | The study guide coin diagram. Do this before py.l01.e10. |

## Task

The price is 46. The payment is 100. Trace the change by hand.

1. Store the price and the payment.
2. Store the change.
3. Store the coins of 10 and the leftover.
4. Store the coins of 5.
5. Store the coins of 1.

Use the names `price`, `payment`, `change`, `tens`, `left`, `fives`, and `ones`, in that order. Print the three coin counts: `tens`, then `fives`, then `ones`.

When the price and the payment are both 10, every later value is 0. The program prints:

```text
0
0
0
```

Your program uses price 46 and payment 100. The check reads every name.

## Input

There is no input. Use price 46 and payment 100.

Do not call `input()`.

## Output

Print three lines: the coins of 10, of 5, and of 1.

Print only the result. Do not return it.

## Examples

No sample output is given for price 46 and payment 100. Compute that output by hand. The form above uses a change of 0.

## Restrictions

- Use as many coins of 10 as possible before coins of 5.

## Edge cases

- The leftover after the coins of 10 is less than 5.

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

- Change is payment minus price. Then use // and %.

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
python -m pytest practices/01-python-basics/06-integer-division/exercises/07-trace-change
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../study-guide.md).

---

Previous: [15 — Predict the Coin Lines](../05-predict-change/README.md) · Next: [26 — Explain the Largest Coin](../10-explain-largest-coin/README.md)
