# Defining Functions assessment

Answer in words or in a few lines of code. This page has no answer key. The instructor grades it.

A pytest pass does not answer this page.

## 1. Trace the output

What does this program print? Write the lines in order.

```python
def print_up():
    print("Up")


def print_down():
    print("Down")


def main():
    print_down()
    print_up()
    print_down()


if __name__ == "__main__":
    main()
```

## 2. Find the bug

What is wrong? What does the program print?

```python
def print_done():
    print("Done")


def main():
    print_done


if __name__ == "__main__":
    main()
```

## 3. Complete the line

`print_bell` is already defined. Write the call in `main` that runs it once.

```python
def print_bell():
    print("Ding")
    print("Dong")


def main():
    pass  # write the call here


if __name__ == "__main__":
    main()
```

The call uses the function name and parentheses.

## 4. Explain

Why do the indented lines wait until the call? Use the words define and call. Use short sentences.
