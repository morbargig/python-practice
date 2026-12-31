# Functions study guide

The subject pages are the teaching units. This page keeps the same terms and the same order.

| Subject | Status | Page |
| --- | --- | --- |
| Defining Functions | implemented | [01-defining-functions](01-defining-functions/README.md) |
| Parameters and Return | implemented | [02-parameters-and-return](02-parameters-and-return/README.md) |
| Recursion | implemented | [03-recursion](03-recursion/README.md) |
| Default Arguments | planned | Not written yet |
| Keyword Arguments | planned | Not written yet |
| Variable-Length Arguments | planned | Not written yet |
| Variable Scope | planned | Not written yet |

Read this page before the exercises. Defining Functions prints. It does not return a value. It does not pass a value into a function. Parameters and Return is the next published subject. Recursion comes after Parameters and Return, For Loops, While Loops, and Lists. Defining Functions and Parameters and Return do not use a list.

## Nine steps for every problem

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Divide the problem into small steps. An algorithm is those steps.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution.

An edge case is an allowed input at a limit. Zero and a negative count are common edge cases in this subject.

## Defining Functions

A function is a named block of steps. You write the steps once. You call the function each time you need those steps.

Use a function when the same steps would otherwise be copied, or when one job should stay together under one name.

### Define

`def` defines a function. The next word is the function name. The parentheses stay empty in this subject. The indented lines are the steps.

```python
def print_tea():
    print("Tea")
```

Defining `print_tea` does not print `Tea`. Python only stores the steps.

### Call

A call is the function name with parentheses:

```python
print_tea()
```

The call runs the indented lines. `print_tea` without parentheses does not run them.

`main` is where the program starts the calls. Write each function above `main`.

### One worked call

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

`print_order` calls `print_tea`, then prints `Cup`. `main` calls `print_order` twice. The screen is:

```text
Tea
Cup
Tea
Cup
```

Trace:

| Step | What runs | Screen |
| --- | --- | --- |
| 1 | Define `print_tea` | |
| 2 | Define `print_order` | |
| 3 | Define `main` | |
| 4 | Call `main` | |
| 5 | Call `print_order` | |
| 6 | Call `print_tea` | Tea |
| 7 | Print `Cup` | Tea, then Cup |
| 8 | Call `print_order` again | Tea, Cup, Tea, Cup |

The same shape in words:

```text
main
  call print_order
    call print_tea
      print Tea
    print Cup
  call print_order
    call print_tea
      print Tea
    print Cup
```

Run the same program from [examples.py](01-defining-functions/examples.py).

You can step through a shorter call in [Python Tutor](https://pythontutor.com/render.html#code=def%20print_tea%28%29%3A%0A%20%20%20%20print%28%22Tea%22%29%0A%0Aprint%28%22Begin%22%29%0Aprint_tea%28%29%0A&cumulative=false&heapPrimitives=nevernest&mode=edit&origin=opt-frontend.js&py=3&rawInputLstJSON=%5B%5D&textReferences=false).

Python Tutor shows one line at a time. `Begin` prints before the call. `Tea` prints when the call runs.

### Call order

Python runs calls from top to bottom. The order of the `def` lines is not the order of the calls. The order of the calls is the order of the work.

### Keep the steps together

If one job reads a number and prints a result, both steps can live in the function. `main` only calls the function. The function does not take the number in parentheses. It reads the number itself.

A loop you already know can call a function on each pass. The function holds the repeated steps. The loop decides how many calls to make.

### Print and return

Print writes a line on the screen. Return gives a value back from a function. This subject prints. It does not return. The next subject teaches return, and it teaches how to pass a value into a function.

### Common mistakes

- The function is defined and never called. Nothing in that function prints.
- The call has no parentheses. The name alone does not run the steps.
- A print line is not indented under `def`. Python runs it when it reads the file, not when you call the function.
- The same lines are copied into `main` instead of a call.
- A value is placed inside the parentheses. This subject does not do that.
- `return` is used. This subject prints.

## Practice

Follow the study order on the [Functions page](README.md). Start with [Predict Two Calls](01-defining-functions/exercises/01-predict-two-calls/README.md).

Defining Functions does not use a list. It does not pass a value into a function. It does not return a value.

The next published subject is [Parameters and Return](02-parameters-and-return/README.md). Read that subject page before those exercises.
