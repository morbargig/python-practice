# Integer Division and Remainder

Integer Division and Remainder · implemented

Subject id: `py.m01.integer-division`.

Status: implemented.

A teacher can use this subject for one classroom session, combine it with other subjects in one session, or spread it across sessions. The subject id does not change when the teaching order changes.

## Learning objectives

- Use // for how many whole groups fit.
- Use % for what is left.
- Take the last digit with % 10.
- Split tens and ones for a number below 100.
- Take the largest coin first when making change.

## Prerequisites

- [Arithmetic Operators](../05-arithmetic/README.md)

## Learning paths

- Algorithmic exam preparation: required.
- Professional Python development: required.
- Expert algorithms track: required.

## Note

This subject does not use a loop.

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

## Working examples

Run [examples.py](examples.py) from this folder.

The shared notebook is [notebook.ipynb](../notebook.ipynb). It uses different numbers from the exercises.

## Exercises

| ID | Activity | Difficulty | Exercise |
| --- | --- | --- | --- |
| `py.l01.e07` | write-code | Advanced | [Convert Seconds to Hours, Minutes and Seconds](exercises/01-seconds-to-hours/README.md) |
| `py.l01.e10` | write-code | Challenge | [Calculate Change Using Coins](exercises/02-change-in-coins/README.md) |
| `py.l01.p03` | predict-output | Easy | [Predict Three Divisions](exercises/03-predict-three-divisions/README.md) |
| `py.l01.p04` | predict-output | Advanced | [Predict 125 Seconds](exercises/04-predict-125-seconds/README.md) |
| `py.l01.p05` | predict-output | Advanced | [Predict the Coin Lines](exercises/05-predict-change/README.md) |
| `py.l01.t02` | trace-table | Advanced | [Trace 5000 Seconds](exercises/06-trace-5000-seconds/README.md) |
| `py.l01.t03` | trace-table | Challenge | [Trace Change of 54](exercises/07-trace-change/README.md) |
| `py.l01.d03` | debug | Advanced | [Fix the Time Split](exercises/08-debug-hours/README.md) |
| `py.l01.c03` | complete-code | Intermediate | [Complete Groups and Leftover](exercises/09-complete-groups/README.md) |
| `py.l01.w02` | explain | Advanced | [Explain the Largest Coin](exercises/10-explain-largest-coin/README.md) |
| `py.m01.id.e01` | write-code | Easy | [Print the Last Digit](exercises/11-print-the-last-digit/README.md) |
| `py.m01.id.p01` | predict-output | Easy | [Predict Two Digits](exercises/12-predict-two-digits/README.md) |
| `py.m01.id.e02` | write-code | Intermediate | [Split Tens and Ones](exercises/13-split-tens-and-ones/README.md) |

## Materials

| Material | File |
| --- | --- |
| Gamma source | [presentation-outline.md](presentation-outline.md) |
| NotebookLM source | [notebooklm-source.md](notebooklm-source.md) |
| Classroom text | [classroom.md](classroom.md) |
| Combined study guide | [study guide](../study-guide.md) |

## How to work

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Divide the problem into small steps. Design the algorithm.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution.

Print the result. Do not return it. Do not use a loop or a list.
