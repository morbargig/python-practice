# Trace the Calls

Defining Functions · Trace table · Easy

| | |
| --- | --- |
| Subject | Defining Functions |
| Exercise ID | `py.m03.def.t01` |
| Activity | Trace table |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Store each call name and print the line that call prints. |
| Prerequisites | py.m03.def.e03 |

## Task

Trace this program by hand. Use the name `called`. Print the line from each call. The check reads each value stored in `called`. Do not call `locals()`.

```python
def print_a():
    print("A")


def print_b():
    print("B")


def main():
    called = "print_a"
    print_a()
    called = "print_b"
    print_b()
    called = "print_a"
    print_a()


if __name__ == "__main__":
    main()
```

Your program uses all three calls. It prints `A`, then `B`, then `A`.

A different program can print a different sequence. Those programs are not this exercise. They are here so you can predict a call before you write the required trace.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print one line for each call: `A`, then `B`, then `A`.

Print only the result. Do not return it.

## Examples

### Example 1 — this exercise

Input:

The program reads no input.

Output:

```text
A
B
A
```

This is the required output. The first call prints `A`, the second call prints `B`, and the third call prints `A`.

### Example 2 — a different program

Input:

The program reads no input.

A program that calls only `print_a` prints:

```text
A
```

That is not the output of this exercise.

### Example 3 — another different program

Input:

The program reads no input.

A program that calls `print_b` twice prints:

```text
B
B
```

That is not the output of this exercise.

## Restrictions

- Print each call's line. Do not print only the last line.
- Store `called` in `main` before each call.
- Do not pass a value into a function. The parentheses stay empty.
- Do not use a list.
- Do not add a library.
- Do not return a value.

## Edge cases

- The second value stored in `called` is `print_b`.
- The third value stored in `called` is `print_a`.

## Steps

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Design the algorithm. An algorithm is the steps that turn the input into the output.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution in your own words.

## Hints

<details>
<summary>Show a hint</summary>

- Store `called` before the call.
- The function prints the letter. `main` stores the name.

</details>

## Where you write

Open `exercise.py` in this folder.

1. Define `print_a` and `print_b` above `main`. A definition does not run the function.
2. Inside `main`, remove `raise NotImplementedError`.
3. Store `called`, then call the function. Do that before each call in the task.

Leave the last lines that call `main()`.

This exercise does not use the student-region check, because the function definitions sit above `main`.

## How to submit

The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

On Windows, macOS, and Linux, use the Python you installed for this course. In Google Colab, paste the file into a notebook cell and call `main()`.

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/01-defining-functions/exercises/05-trace-the-calls
```

The public test checks the printed lines, then the values stored in `called`, in order.

While the starter is unfinished, the failure looks like this:

```text
Checked: the printed lines A, B, and A, and the name called before each call
Result: failed.

The exercise is not finished. Write your program inside main().

Hint: Define each function above main, then call it. A definition does not run the function. Store called before each call.
Review: Defining a function writes the steps. A call runs them. Read the Defining Functions page and trace the three calls by hand.
```

After you write the program, a wrong result shows an Expected block and a Got block. Compare those two blocks. The hint does not tell you the cause.

A passing test checks this trace. It does not grade the reflection below. It does not prove that every restriction was followed.

## Common mistakes

- `raise NotImplementedError` is still inside `main()`.
- The functions are defined and never called.
- The calls run in a different order, so the printed lines are different.
- Only the last line is printed.

## Reflection

Pytest does not read these answers. Write them for your instructor.

1. What runs when Python reads `def print_a()`, before any call?
2. Which call prints the second line?

Read [Defining Functions](../../README.md) before you try again. The module page is [Functions](../../../README.md).

---

Previous: [Two Functions in Order](../04-two-functions-in-order/README.md) · Next: [Add the Call](../06-add-the-call/README.md)
