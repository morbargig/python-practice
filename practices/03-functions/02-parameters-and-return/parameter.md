# New Python Feature — parameter

## Feature

parameter

## Purpose

A parameter is a name in the function definition. A call passes an argument into that name. The function can use the value without reading it again.

## Minimal example

```python
def double(number):
    return number * 2


result = double(4)
print(result)
```

## Expected behavior

`double(4)` stores `4` in the parameter `number`. The function returns `8`. The last line prints `8`.

A second call, `double(0)`, returns `0`.

## Prerequisites

- Defining Functions (`py.m03.defining`)

## Common mistakes

- The call has empty parentheses, so the parameter has no value.
- The argument order does not match the parameter order.
- The function reads input instead of using the parameter, when the task asks for a parameter.

## Documentation

[Defining Functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)

You can watch a call one line at a time in [Python Tutor](https://pythontutor.com/visualize.html#mode=edit).
