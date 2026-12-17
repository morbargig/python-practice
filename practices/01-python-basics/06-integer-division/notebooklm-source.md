# NotebookLM source — Integer Division and Remainder

This is the spoken source for one subject. It uses the same ideas as the subject page.

## Purpose

The student learns integer division and remainder and can explain the input, the steps, and the printed output.

## Objectives

- Use // for how many whole groups fit.
- Use % for what is left.
- Take the last digit with % 10.
- Split tens and ones for a number below 100.
- Take the largest coin first when making change.

## Explanation

`//` answers how many whole groups fit. `%` answers what is left.

| Sign | Meaning | Example | Result |
| --- | --- | --- | --- |
| `//` | how many whole groups | `7 // 2` | `3` |
| `%` | what is left | `7 % 2` | `1` |

`/` is not the same as `//`.

One minute is 60 seconds. One hour is 3600 seconds.

```text
4000 seconds
hours   = 4000 // 3600 = 1
left    = 4000 %  3600 = 400
minutes =  400 //   60 = 6
seconds =  400 %    60 = 40
Output:
hours 1
minutes 6
seconds 40
```

Start the minutes from the leftover, not from 4000.

Coins of 10, 5, and 1 use the same two signs. Take the largest coin first. For price 37 and payment 80, the change is 43, then 4 coins of 10, 0 coins of 5, and 3 coins of 1. This uses no loop.

You can step through the three division signs in [Python Tutor](https://pythontutor.com/render.html#code=print%287%20%2F%202%29%0Aprint%287%20%2F%2F%202%29%0Aprint%287%20%25%202%29%0A&cumulative=false&heapPrimitives=nevernest&mode=edit&origin=opt-frontend.js&py=3&rawInputLstJSON=%5B%5D&textReferences=false).

The last digit of a non-negative whole number is `number % 10`. The other digits are `number // 10`.

For 83, `83 // 10` is 8 and `83 % 10` is 3. A number below 10 has 0 tens. This uses no loop.

## Check

The student runs pytest for this subject. A green GitHub check does not grade the exercise. No task here is an official exam.
