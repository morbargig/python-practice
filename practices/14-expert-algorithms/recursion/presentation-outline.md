# Gamma source — Recursion

Paste [gamma-handoff.md](gamma-handoff.md) into Gamma. Build exactly 10 slides, in this order. Use the same code and outputs as [lesson-contract.md](lesson-contract.md).

## Slide 1 — What is recursion?

- A recursive function calls itself.
- `countdown(3)` prints 3, 2, 1, Done.

## Slide 2 — Base case and recursive case

- The base case stops the calls.
- The recursive case uses a smaller input.

## Slide 3 — Recursive countdown calls

- Trace `countdown(3)`.
- The base case prints `Done`.

## Slide 4 — Recursive summation and returning values

- `sum_to_n(3)` returns 6.
- Print and return stay different.

## Slide 5 — Factorial trace table

- `factorial(4)` returns 24.
- The factorial of 0 is 1.

## Slide 6 — Recursion with lists

- `sum_list(values, index=0)` walks the list by index.
- `sum_list([4, 7, 2])` returns 13.

## Slide 7 — Common recursion mistakes

- No base case.
- The input does not get smaller.
- Print and return are mixed up.
- Factorial uses 0 as the base-case value.

## Slide 8 — Recursion versus loops and Big-O

- These first functions take O(n) time and O(n) auxiliary space.
- A simple loop can use O(1) extra space.

## Slide 9 — Original MAHAT 97103-style quiz

- `mystery(246)` returns 12.
- Trace a helper, trace a list walk, write a recursive function.
- Unofficial practice. No public answer key.

## Slide 10 — Summary and GitHub homework

- Six exercises, in order.
- Same outputs: 3, 2, 1, Done, then 6, 24, 13, and 12.
