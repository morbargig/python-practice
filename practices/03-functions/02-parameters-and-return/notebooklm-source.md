# NotebookLM source — Parameters and Return

This is the spoken source for one subject. Use the same ideas as the lesson.

## Purpose

The student can pass a value into a function, return a value from a function, and tell print from return.

## Objectives

- Pass a value into a function.
- Return a value from a function.
- Tell print from return.

## Explanation

Defining Functions used empty parentheses. This subject puts a value in the call.

A parameter is a name in the definition. An argument is the value in the call. In `def add(left, right)`, `left` and `right` are parameters. In `add(2, 3)`, `2` and `3` are arguments.

Return gives a value back from the function. The caller can store that value or print it. Return does not write a line by itself.

Print writes a line on the screen. The value that print gives back is None. A function that prints the sum and has no return gives back None.

A public test can call the function with several inputs and compare each returned value. One matching call is not a full check.

Main can read input, pass those values into a function, and print the returned result. The function itself returns. It does not have to print.

This subject does not use a list. It does not give a parameter a default value. It does not pass an argument by name.

## Worked example

```python
def add(left, right):
    return left + right


def show(text):
    print(text)


def main():
    show("Start")
    total = add(2, 3)
    print(total)
    print(add(0, 0))
```

The screen shows Start, then 5, then 0. The call add(2, 3) returns 5. The call add(0, 0) returns 0. Show prints Start and gives back None.

## Misconceptions

- Print and return are the same step. They are different. Print writes a line. Return gives a value back.
- A printed answer is enough for a return check. The check reads the returned value. A missing return gives None.
- Empty parentheses still work when the function has a parameter. The call must pass the argument.
- The function should always print. When the task asks for a returned value, the function returns. Main prints when the task asks for a printed line.
- One test call proves every input. Several cases are needed, including zero.

## Check

Ask what add(2, 3) returns. Ask what a function returns when it only prints the sum. Ask what the screen shows when main prints the returned value.

A correct check matches the returned values, including zero and a negative number. When the program also prints, the printed lines must match too.
