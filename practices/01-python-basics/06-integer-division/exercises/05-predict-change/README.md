# 15 — Predict the Coin Lines

Integer Division and Remainder · Predict the output · Advanced

| | |
| --- | --- |
| Subject | Integer Division and Remainder |
| Exercise ID | `py.l01.p05` |
| Activity | Predict the output |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Predict change and the three coin counts from a shown program. |
| Prerequisites | The study guide diagram for coins. |

## Task

Read this program. The price and the payment are not the worked example. Predict the four lines.

```python
price = 16
payment = 50
change = payment - price
tens = change // 10
left = change % 10
fives = left // 5
ones = left % 5
print("change", change)
print("tens", tens)
print("fives", fives)
print("ones", ones)
```

## Input

The program reads no input.

Do not call `input()`.

## Output

Print the four lines the program prints: `change`, `tens`, `fives`, and `ones`.

Print only the result. Do not return it.

## Examples

No sample output is given for this task. Compute the output by hand. The task shows the program or the line labels.

## Restrictions

- Use the largest coin first. Do not copy the program into exercise.py.

## Edge cases

- The leftover after the coins of 10 is less than 5, so the coins of 5 are 0.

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

- Subtract first. Then split the change.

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
python -m pytest practices/01-python-basics/06-integer-division/exercises/05-predict-change
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../study-guide.md).

---

Previous: [09 — Calculate an Average](../../../05-arithmetic/exercises/05-calculate-an-average/README.md) · Next: [18 — Trace Change of 54](../07-trace-change/README.md)
