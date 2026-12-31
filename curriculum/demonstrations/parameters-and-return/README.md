# Parameters and Return — instructor demonstration

This folder is not a lesson. The published subject is [Parameters and Return](../../../practices/03-functions/02-parameters-and-return/README.md). There is no exercise id here, and there is no starter.

Students in Defining Functions define a function and call it. The call has empty parentheses. The function prints. It does not take a value, and it does not return a value.

This demonstration is the next idea, shown only to the instructor.

## print and return

`print` writes a line on the screen. The call gives back `None`.

`return` gives a value back from the function. It does not write a line by itself.

```python
def add(left, right):
    return left + right


def show(text):
    print(text)
```

`add(2, 3)` gives back `5`. Nothing is printed.

`show("Hello")` prints `Hello` and gives back `None`.

## What the check does

[test_return_value.py](test_return_value.py) calls `add` with several inputs and compares the returned value. It also runs a function that prints the sum and returns nothing. That call fails the check, because the returned value is `None` and the expected value is `5`.

The failure shows the expected value and the actual value. It does not print a solution for a published exercise. There is no published exercise for this subject.

Run it from the repository root:

```bash
python -m pytest curriculum/demonstrations/parameters-and-return -q
```

## Files

| File | Role |
| --- | --- |
| [demo.py](demo.py) | The two functions |
| [test_return_value.py](test_return_value.py) | The checks |
| [return-value.md](return-value.md) | The new Python feature page for `return` |

The feature page follows [the template](../../templates/new-python-feature.md). The published subject asks students to use `return`.

Defining Functions is still the published subject: [Defining Functions](../../../practices/03-functions/01-defining-functions/README.md).
