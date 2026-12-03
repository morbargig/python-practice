# Control Flow study guide

The subject pages are the teaching units. This page keeps the same terms and the same order.

| Subject | Page |
| --- | --- |
| Comparisons | [01-comparisons](01-comparisons/README.md) |
| Conditions | [02-conditions](02-conditions/README.md) |
| For Loops | [03-for-loops](03-for-loops/README.md) |
| While Loops | [04-while-loops](04-while-loops/README.md) |
| Nested Loops | [05-nested-loops](05-nested-loops/README.md) |
| Basic Counters and Accumulators | [06-basic-counters](06-basic-counters/README.md) |

Read this page before the exercises. The exercises use only the ideas on this page. They do not use functions that return a result, and they do not use lists.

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

An edge case is an allowed input at a limit. Zero, a negative number, and an empty loop are common edge cases.

## Comparisons

A comparison asks a question about two values. The answer is a Boolean: `True` or `False`.

```python
print(5 > 2)
print(5 < 2)
print(4 == 4)
print(4 != 4)
print(3 >= 3)
print(3 <= 2)
```

`>` means greater than. An equal value is not greater. `>=` means greater than or equal to. `==` tests equal values. One `=` stores a value. It does not compare.

This subject prints the Boolean. It does not choose a branch yet. `if` comes in the next subject.

A value inside a range needs two comparisons and `and`. That waits until Conditions.

## Conditions

A condition chooses a branch.

```python
number = -3
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")
```

`if` runs its branch when the test is True. `elif` is tested only when the earlier test is False. `else` runs when every test above it is False. This program prints `Negative`.

`and` is True only when both tests are True. `or` is True when at least one test is True. `not` flips a Boolean.

A boundary needs care. `score >= 60` includes 60. `score > 60` does not.

When one score needs one label, the branches must be mutually exclusive. Separate `if` tests can all match. `elif` stops that.

This subject prints. It does not return.

## For Loops

A `for` loop repeats when you know the values to visit. The loop variable is the value of the current pass.

```python
for number in range(1, 4):
    print(number)
for number in range(3, 0, -1):
    print(number)
```

`range(start, stop)` starts at start and stops before stop. `range(1, 4)` visits 1, 2, and 3. The step is the gap. `range(3, 0, -1)` visits 3, 2, and 1.

A condition inside the loop can skip a print. The loop still visits that value.

This subject does not ask you to keep a running total. A counter that adds values comes later.

## While Loops

A `while` loop repeats while its condition is True. You update the tested value yourself.

```python
number = 1
while number <= 3:
    print(number)
    number = number + 1
```

If `number` never changes, and the condition stays True, the loop is infinite. It does not end.

A sentinel is a value that means stop. In these exercises, 0 often means stop. The sentinel is not one of the processed values.

`break` leaves the loop now. `continue` skips the rest of this pass and tests the condition again. Use them when they make the stop clearer. You can also stop by making the condition false.

`for` fits a known range. `while` fits a stop you discover while the program runs, such as a sentinel.

## Nested Loops

A nested loop has an outer loop and an inner loop. The inner loop runs all of its passes before the outer loop moves on.

```python
for row in range(1, 3):
    line = ""
    for _col in range(1, 4):
        line = line + "*"
    print(line)
```

This prints two rows of three stars. The row changes slowly. The column changes quickly.

The same shape prints coordinates. Row and column are two independent loop variables. Later matrix tasks use that walk. This subject does not use a list or a matrix.

## Basic Counters and Accumulators

A counter remembers how many times something happened. An accumulator remembers a running total or a running product.

```python
total = 0
total = total + 1
total = total + 2
total = total + 3
print(total)
```

`total` starts at 0. After 1, 2, and 3 it stores 6. If you forget the start, the first update has no value to add to.

A maximum is different. Do not start it at 0 when the values can be negative. 0 would look larger than every negative value. Start with the first real value.

```python
largest = -5
if -1 > largest:
    largest = -1
if -3 > largest:
    largest = -3
print(largest)
```

This prints `-1`. The later value `-3` does not replace it.

An average is the sum divided by how many values there are. Read the values one at a time. You do not need a list to keep them.

Print the result. Do not return it.
