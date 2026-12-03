# NotebookLM source — Type Conversion

This is the spoken source for one subject. It uses the same ideas as the subject page.

## Purpose

The student learns type conversion and can explain the input, the steps, and the printed output.

## Objectives

- See that input() returns a string.
- Turn a numeric string into an integer with int().
- Turn a decimal string into a float with float().
- Turn a number into text with str().
- Tell a joined string from a numeric sum.

## Explanation

`input()` always gives a string. The string `"8"` is not the integer `8`.

```python
print("8" + "3")
print(int("8") + int("3"))
```

The first line prints `83`. The second line prints `11`.

`int()` turns a numeric string into an integer. Convert before you do arithmetic.

You can step through both lines in [Python Tutor](https://pythontutor.com/render.html#code=print%28%228%22%20%2B%20%223%22%29%0Aprint%28int%28%228%22%29%20%2B%20int%28%223%22%29%29%0A&cumulative=false&heapPrimitives=nevernest&mode=edit&origin=opt-frontend.js&py=3&rawInputLstJSON=%5B%5D&textReferences=false).

`float("2.5")` is the float `2.5`. Use `float()` when the text may contain a decimal point. `int()` is for a whole number.

`str(8)` is the string `"8"`. `str(8) + str(3)` is `"83"`. That is text, not the sum 11.

These tasks do not use exception handling.

## Check

The student runs pytest for this subject. A green GitHub check does not grade the exercise. No task here is an official exam.
