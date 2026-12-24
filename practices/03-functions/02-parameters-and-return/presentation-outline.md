# Gamma source — Parameters and Return

Paste this outline into Gamma. One heading is one slide. Speaker notes are the bullets. Use at most 10 slides.

## Slide 1 — Parameters and Return

- Pass a value into a function.
- Return a value from a function.
- Tell print from return.

## Slide 2 — Why this subject exists

- One function can work with different values.
- The caller can keep the returned value.
- A printed line is only on the screen.

## Slide 3 — Parameter and argument

- A parameter is a name in `def`.
- An argument is the value in the call.
- `add(2, 3)` stores `2` in `left` and `3` in `right`.
- The order of the arguments matches the order of the parameters.

## Slide 4 — Return

- `return` gives a value back.
- The caller can store that value.
- `return` does not write a line by itself.
- `add(2, 3)` returns `5`.

## Slide 5 — Print and return

- Print writes a line on the screen.
- Print gives back `None`.
- A function that prints the sum and has no `return` gives back `None`.
- A returned value stays unused until the caller prints it or stores it.

## Slide 6 — Several test cases

- One call is not enough.
- Check `2` and `3`. Check `0` and `0`. Check a negative value.
- The public test calls the function. It compares the returned value.

## Slide 7 — A common mistake

- The function prints the answer.
- The test expected `5`.
- The test got `None`.
- The fix is to return the value.

## Slide 8 — Read, call, and print

- `main` can read the input.
- `main` passes those values into the function.
- The function returns the result.
- `main` prints the returned value.

## Slide 9 — Practice

- Use the nine steps.
- Trace the call by hand.
- Run pytest on one exercise folder.
- A lesson check is not an official exam.
- Default arguments come later.
