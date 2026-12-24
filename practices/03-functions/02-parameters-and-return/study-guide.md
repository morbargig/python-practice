# Parameters and Return study guide

Read this page before the exercises.

## Learning objectives

- Pass a value into a function.
- Return a value from a function.
- Tell print from return.

## Nine steps for every problem

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Design the algorithm. An algorithm is the steps that turn the input into the output.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution in your own words.

## Idea

A parameter lets one function work with different values. Return gives a value back. Print writes a line.

```python
def add(left, right):
    return left + right


result = add(2, 3)
print(result)
```

`left` and `right` are parameters. `2` and `3` are arguments. `add(2, 3)` returns `5`. The last line prints `5`.

If `add` printed `5` and had no `return`, `result` would store `None`.

## Diagram

```text
call add(2, 3)
  left = 2
  right = 3
  return 5
result = 5
print 5
```

## Visual tool

You can paste a short function into [Python Tutor](https://pythontutor.com/visualize.html#mode=edit) and step through the call.

## Practice

Follow the study order on the [subject page](README.md). This subject does not use a list. It does not give a parameter a default value. It does not pass an argument by name.
