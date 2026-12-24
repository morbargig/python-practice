# Parameters and Return assessment

Answer in words or in a few lines of code. This page has no answer key. The instructor grades it.

A pytest pass does not answer this page.

## 1. Trace the output

What does this program print? What does `add(4, 1)` return?

```python
def add(left, right):
    return left + right


def main():
    print("Go")
    print(add(4, 1))


if __name__ == "__main__":
    main()
```

## 2. Find the bug

What is wrong? What does `double(5)` return?

```python
def double(number):
    print(number * 2)
```

## 3. Complete the line

`add` already stores the sum. Write the missing line.

```python
def add(left, right):
    total = left + right
    # write the missing line
```

## 4. Explain

Why can a function print a number and still give back `None`? Use the words print and return. Use short sentences.
