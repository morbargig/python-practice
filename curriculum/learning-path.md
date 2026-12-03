# Learning path

Finish a lesson before the next one. Inside Lesson 01, finish the exercises from 01 to 10.

| ID | Lesson | Needs | Status |
| --- | --- | --- | --- |
| py.l01 | Variables, input, and output | None | Published |
| py.l02 | Arithmetic and operators | py.l01 | Planned |
| py.l03 | Conditions | py.l02 | Planned |
| py.l04 | For loops | py.l03 | Planned |
| py.l05 | While loops | py.l04 | Planned |
| py.l06 | Nested loops | py.l04 | Planned |
| py.l07 | Functions | py.l01 through py.l06 | Planned |
| py.l08 | Number and digit algorithms | py.l07 | Planned |
| py.l09 | Mathematical algorithms | py.l04, py.l07 | Planned |
| py.l10 | Counters and accumulators | py.l04, py.l05, py.l07 | Planned |
| py.l11 | Strings | py.l08 | Planned |
| py.l12 | List fundamentals | py.l07, py.l10 | Planned |
| py.l13 | List traversal and neighbors | py.l12 | Planned |
| py.l14 | Searching algorithms | py.l12, py.l13 | Planned |
| py.l15 | Sorting algorithms | py.l13, py.l14 | Planned |
| py.l16 | Advanced list manipulation | py.l12 through py.l15 | Planned |
| py.l17 | Sequences and subarrays | py.l13 | Planned |
| py.l18 | Time and space complexity | py.l06, py.l16 | Planned |
| py.l19 | Two pointers | py.l13, py.l18 | Planned |
| py.l20 | Sliding window | py.l17, py.l18 | Planned |
| py.l21 | Prefix and suffix algorithms | py.l12, py.l18 | Planned |
| py.l22 | Matrix fundamentals | py.l06, py.l12 | Planned |
| py.l23 | Advanced matrix algorithms | py.l22 | Planned |
| py.l24 | Grid traversal | py.l14, py.l20, py.l22 | Planned |

The expert modules `py.x01` through `py.x08` come after this path. They are not required for the exam lessons.

Details: [metadata/curriculum.json](metadata/curriculum.json).

## Concept order inside a lesson

The lesson order above stays fixed. Inside a later lesson, teach the smaller idea before the larger algorithm.

- Count elements before a frequency task.
- Compare adjacent elements before finding peaks.
- Find a fixed-size sum before a faster sliding window.
- Read one row before walking a whole matrix.
- Find the cells that share a side before counting islands.
- Teach an iterative waiting list before DFS or BFS. Recursion stays on the expert track until the instructor moves it.

Two source-map orders need a teaching order that is not the file order. Do not change the source ids. When the lesson is written, teach in this order:

- In py.l12, teach the index and the count exercises before the sum of even values and the count above the average.
- In py.l13, teach adjacent differences before peak counts. The file lists `src.logic.23` before `src.lists.11`.

`src.matrix.30` already says to teach a waiting list in Lesson 24 before counting islands. Keep that note.

`proposedDifficulty` value Exam Level in the source map is not an official exam label. Review it before that lesson is written.
