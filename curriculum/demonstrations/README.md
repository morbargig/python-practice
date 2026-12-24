# Instructor demonstrations

These pages are for the instructor. They are not published lessons. They are not student exercises. They do not change a subject status.

| Demonstration | What it shows |
| --- | --- |
| [Parameters and Return](parameters-and-return/README.md) | A parameter, a returned value, and the difference between `print` and `return` |

The published subject is [Parameters and Return](../../practices/03-functions/02-parameters-and-return/README.md). Do not assign this demonstration folder as homework.

## Trace the Calls contract

Exercise `py.m03.def.t01` keeps its published contract in this phase.

Old contract, still in force:

- Print `A`, then `B`, then `A`.
- Store `called` in `main` before each call: `print_a`, then `print_b`, then `print_a`.
- The public test reads those stored values.

Proposed contract, not applied:

- Keep the exercise id.
- Keep the three calls and the printed lines `A`, `B`, `A`.
- Stop requiring the name `called`.
- Check the printed lines only.

The printed letters already show the call order. The name `called` exists so the test can read a stored value. Wait for approval before changing the test or the task.
