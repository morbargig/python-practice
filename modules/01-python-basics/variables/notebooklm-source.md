# NotebookLM source — Variables

This is the spoken source for one subject. It uses the same ideas as the subject page.

## Purpose

The student learns variables and can explain the input, the steps, and the printed output.

## Objectives

- Store a value under a name.
- Choose a name that says what the value is.
- Replace a stored value by assigning again.
- Keep more than one value.
- Trace a value before and after it changes.

## Explanation

A variable has a name and a value.

```python
age = 17
print(age + 1)
```

`age` is the name. `17` is the value. The program prints `18`.

The original value stays 17. The printed value is a new result. This subject prints. It does not return.

You can step through the same lines in [Python Tutor](https://pythontutor.com/render.html#code=age%20%3D%2017%0Aprint%28age%20%2B%201%29%0A&cumulative=false&heapPrimitives=nevernest&mode=edit&origin=opt-frontend.js&py=3&rawInputLstJSON=%5B%5D&textReferences=false).

A later line can replace the value. `score = 10` stores 10. Then `score = score + 5` stores 15. The name stays `score`.

Choose a name that says what the value is. `score` is clearer than `s`.

Two names can keep two values at the same time. You can print one name more than once. The second print reads the value that is stored now.

## Check

The student runs pytest for this subject. A green GitHub check does not grade the exercise. No task here is an official exam.
