# NotebookLM source — Conditions

This is the spoken source for one subject. It uses the same ideas as the subject page.

## Purpose

The student learns this subject and can explain the input, the steps, and the printed output.

## Objectives

- Choose one branch with if.
- Add another branch with else.
- Test more than one case with elif.
- Combine tests with and, or, and not.
- Check a boundary, including the equal value.
- Keep branches mutually exclusive when only one label is allowed.

## Explanation

A condition chooses a branch.

```python
number = -3
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")
```

`if` runs its branch when the test is True. `elif` is tested only when the earlier test is False. `else` runs when every test above it is False. This program prints `Negative`.

`and` is True only when both tests are True. `or` is True when at least one test is True. `not` flips a Boolean.

A boundary needs care. `score >= 60` includes 60. `score > 60` does not.

When one score needs one label, the branches must be mutually exclusive. Separate `if` tests can all match. `elif` stops that.

This subject prints. It does not return.

## Check

The student runs pytest for this subject. A green GitHub check does not grade the exercise. No task here is an official exam.
