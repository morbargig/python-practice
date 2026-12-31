# NotebookLM source — Defining Functions

This is the spoken source for one subject. Use the same ideas as the lesson.

## Purpose

The student can name a block of steps, call that block, and keep the steps of one job together. The student can say what prints, and in what order.

## Objectives

- Name a block of steps.
- Call that block.
- Keep the steps of the function together.

## Explanation

A function is a named block of steps. You define it once. You call it when those steps should run.

`def` starts the definition. The next word is the function name. In this subject the parentheses are empty. The indented lines are the steps.

Defining the function stores the steps. It does not run them. A call is the name with parentheses. The call runs the indented lines.

`main` is the place that starts the calls. Each function is written above `main`.

A second call runs the same steps again. The lines are not copied. Python runs the calls from top to bottom. The order of the definitions is not the order of the work.

A function can call another function. The caller waits until that call finishes.

If one job reads a number and prints a result, both steps can live in the function. The function reads the number itself. It does not take the number in parentheses.

A loop can call a function on each pass. The function holds the repeated steps. The loop decides how many calls to make.

Print writes a line on the screen. Return gives a value back from a function. This subject prints. It does not return. Passing a value into a function is a later subject.

## Worked example

```python
def print_tea():
    print("Tea")


def print_order():
    print_tea()
    print("Cup")


def main():
    print_order()
    print_order()


if __name__ == "__main__":
    main()
```

The screen shows Tea, Cup, Tea, Cup. The first call prints Tea and then Cup. The second call does the same work again.

A shorter program prints Begin before the call, then Tea:

```python
def print_tea():
    print("Tea")

print("Begin")
print_tea()
```

`def` itself prints nothing. Begin prints first. Tea prints when `print_tea()` runs.

## Misconceptions

- Defining the function prints its lines. It does not. Only a call runs them.
- One definition can run only once. A second call runs the steps again.
- A line that is not indented still belongs to the function. It does not. Python runs that line when it reads the file.
- The name without parentheses runs the function. It does not. The call needs parentheses.
- Print gives a number back to the caller. Print writes a line. Giving a value back is a later subject.
- The parentheses should already hold a value. This subject keeps them empty.

## Check

Ask what a program prints when a function is called twice. Ask what it prints when the function is defined and never called. Ask which line runs when it is not indented under `def`.

A correct check matches the printed lines, including the order. It does not ask for a list. It does not ask the student to pass a value into the function.
