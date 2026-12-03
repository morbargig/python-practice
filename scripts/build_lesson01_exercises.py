"""Create the Lesson 01 exercise folders and sync Lesson 01 metadata.

This replaces exercise.py, README.md, and test_exercise.py.
It also replaces answer.md and buggy.py when an activity uses them.
Do not run it after a student has written code.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LESSON = ROOT / "practices" / "lesson-01"

ACTIVITY_LABEL = {
    "write-code": "Write code",
    "predict-output": "Predict the output",
    "trace-table": "Trace table",
    "debug": "Find and fix a bug",
    "complete-code": "Complete the code",
    "explain": "Explain the algorithm",
    "combined": "Combined challenge",
}

CODE_STEPS = """## Steps

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Design the algorithm. An algorithm is the steps that turn the input into the output.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution in your own words.
"""

EXPLAIN_STEPS = """## Steps

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Design the algorithm. An algorithm is the steps that turn the input into the output.
5. Trace the algorithm by hand.
6. Write the explanation under Answer: in `answer.md`.
7. Read the explanation again.
8. Check the edge cases named in the task.
9. Explain the solution in your own words.
"""

EXERCISES = [
    {
        "n": "01",
        "slug": "print-a-message",
        "id": "py.l01.e01",
        "title": "Print a Message",
        "activity": "write-code",
        "difficulty": "Beginner",
        "examReadiness": "intro-practice",
        "objectives": "Use print() to show one exact line.",
        "prerequisites": "None. Start here.",
        "reads_input": False,
        "task": "Print this line: Hello, Python",
        "input": "This program reads no input.",
        "output": "Print one line. The line is Hello, Python",
        "examples": [(None, "Hello, Python")],
        "restrictions": [
            "Use print().",
            "Do not call input().",
            "Do not import a library.",
        ],
        "edges": [
            "The comma and the capital letters must match.",
            "Do not print a second line.",
        ],
        "hints": [
            "print writes one line and then ends the line.",
            "The text must be inside quotes.",
        ],
        "tests": [
            ("test_prints_the_message", "", "Hello, Python\n"),
            ("test_prints_only_that_line", "", "Hello, Python\n"),
        ],
    },
    {
        "n": "02",
        "slug": "read-and-print-a-name",
        "id": "py.l01.e02",
        "title": "Read and Print a Name",
        "activity": "write-code",
        "difficulty": "Beginner",
        "examReadiness": "intro-practice",
        "objectives": "Read one string with input() and print it in a sentence.",
        "prerequisites": "py.l01.e01",
        "reads_input": True,
        "task": "Read one name from one line. Print Hello, and then the name. Put a comma and one space after Hello.",
        "input": "One line. The line is the name. The name has no extra spaces.",
        "output": "One line in this form: Hello, Ada",
        "examples": [("Ada", "Hello, Ada"), ("Noa", "Hello, Noa")],
        "restrictions": [
            "Call input() with no message inside the parentheses.",
            "Do not convert the name to a number.",
            "Do not import a library.",
        ],
        "edges": [
            "A name can be one letter, such as A. The output is Hello, A",
            "Keep the comma and the space.",
        ],
        "hints": [
            "input() gives you a string.",
            "You can join two strings with +.",
        ],
        "tests": [
            ("test_ada", "Ada\n", "Hello, Ada\n"),
            ("test_noa", "Noa\n", "Hello, Noa\n"),
            ("test_one_letter", "A\n", "Hello, A\n"),
        ],
    },
    {
        "n": "03",
        "slug": "add-two-numbers",
        "id": "py.l01.e03",
        "title": "Add Two Numbers",
        "activity": "write-code",
        "difficulty": "Easy",
        "examReadiness": "intro-practice",
        "objectives": "Convert input to integers and add the values.",
        "prerequisites": "py.l01.e02",
        "reads_input": True,
        "task": "Read two integers. Each integer is on its own line. Print their sum.",
        "input": "Line 1 is the first integer. Line 2 is the second integer. A value may be negative or zero.",
        "output": "Print the sum as one integer.",
        "examples": [("8\n3", "11"), ("-2\n5", "3")],
        "restrictions": [
            "Use int() on each line from input().",
            "Do not use a list.",
            "Do not use a loop.",
            "Do not use sum().",
        ],
        "edges": [
            "0 and 0. The sum is 0.",
            "-4 and -6. The sum is -10.",
        ],
        "hints": [
            "input() gives you a string. int() turns that string into an integer.",
            "The string \"8\" plus the string \"3\" is \"83\". The integer 8 plus the integer 3 is 11.",
        ],
        "tests": [
            ("test_positive", "8\n3\n", "11\n"),
            ("test_negative_and_positive", "-2\n5\n", "3\n"),
            ("test_zeros", "0\n0\n", "0\n"),
            ("test_two_negatives", "-4\n-6\n", "-10\n"),
        ],
    },
    {
        "n": "04",
        "slug": "age-next-year",
        "id": "py.l01.e04",
        "title": "Calculate Age Next Year",
        "activity": "write-code",
        "difficulty": "Easy",
        "examReadiness": "intro-practice",
        "objectives": "Read one integer and add 1.",
        "prerequisites": "py.l01.e03",
        "reads_input": True,
        "task": "Read one age. The age is a whole number and is not negative. Print the age next year.",
        "input": "One line. The line is the age.",
        "output": "Print one integer. It is the age plus 1.",
        "examples": [("17", "18"), ("0", "1")],
        "restrictions": ["Use int().", "Do not use a list or a loop."],
        "edges": [
            "Age 0 is valid. Next year is 1.",
            "Age 64. Next year is 65.",
        ],
        "hints": ["Next year means add 1."],
        "tests": [
            ("test_seventeen", "17\n", "18\n"),
            ("test_zero", "0\n", "1\n"),
            ("test_sixty_four", "64\n", "65\n"),
        ],
    },
    {
        "n": "05",
        "slug": "rectangle-area",
        "id": "py.l01.e05",
        "title": "Calculate Rectangle Area",
        "activity": "write-code",
        "difficulty": "Easy",
        "examReadiness": "intro-practice",
        "objectives": "Multiply two integers from input.",
        "prerequisites": "py.l01.e03",
        "reads_input": True,
        "task": "Read the length and the width of a rectangle. Both are whole numbers and are not negative. Print the area.",
        "input": "Line 1 is the length. Line 2 is the width.",
        "output": "Print one integer. The area is length times width.",
        "examples": [("4\n6", "24"), ("7\n1", "7")],
        "restrictions": [
            "Use * for multiplication.",
            "Do not use a list or a loop.",
        ],
        "edges": ["A side can be 0. The area is then 0."],
        "hints": ["Area means length times width."],
        "tests": [
            ("test_four_by_six", "4\n6\n", "24\n"),
            ("test_seven_by_one", "7\n1\n", "7\n"),
            ("test_zero_side", "0\n5\n", "0\n"),
        ],
    },
    {
        "n": "06",
        "slug": "minutes-to-seconds",
        "id": "py.l01.e06",
        "title": "Convert Minutes to Seconds",
        "activity": "write-code",
        "difficulty": "Easy",
        "examReadiness": "intro-practice",
        "objectives": "Multiply a time amount by 60.",
        "prerequisites": "py.l01.e05",
        "reads_input": True,
        "task": "Read a number of minutes. The number is a whole number and is not negative. Print the same time in seconds.",
        "input": "One line. The line is the number of minutes.",
        "output": "Print one integer. It is the number of seconds.",
        "examples": [("2", "120"), ("0", "0")],
        "restrictions": [
            "One minute is 60 seconds.",
            "Do not use a loop.",
            "Do not import a time library.",
        ],
        "edges": [
            "0 minutes is 0 seconds.",
            "90 minutes is 5400 seconds.",
        ],
        "hints": ["Multiply the minutes by 60."],
        "tests": [
            ("test_two_minutes", "2\n", "120\n"),
            ("test_zero_minutes", "0\n", "0\n"),
            ("test_ninety_minutes", "90\n", "5400\n"),
        ],
    },
    {
        "n": "07",
        "slug": "seconds-to-hours",
        "id": "py.l01.e07",
        "title": "Convert Seconds to Hours, Minutes and Seconds",
        "activity": "write-code",
        "difficulty": "Advanced",
        "examReadiness": "lesson-check",
        "objectives": "Use // and % to split one amount into larger units.",
        "prerequisites": "py.l01.e06 and py.l01.c03",
        "reads_input": True,
        "task": "Read a number of seconds. The number is a whole number and is not negative. Print the same time as hours, minutes, and seconds.",
        "input": "One line. The line is the total number of seconds.",
        "output": "Print three integers on one line. Separate them with one space. The order is hours, then minutes, then seconds. Minutes and seconds are from 0 to 59.",
        "examples": [("0", "0 0 0"), ("3723", "1 2 3")],
        "restrictions": [
            "One hour is 3600 seconds. One minute is 60 seconds.",
            "// divides and keeps the whole number of groups.",
            "% keeps what is left.",
            "Do not use a loop.",
            "Do not import a time library.",
        ],
        "edges": [
            "Less than one minute, such as 59. The result is 0 0 59.",
            "An exact hour, such as 3600. The result is 1 0 0.",
        ],
        "hints": [
            "First find how many whole hours fit into the seconds.",
            "Use the leftover seconds to find the minutes.",
            "The last leftover is the seconds that remain.",
            "A worked diagram is in the study guide.",
        ],
        "tests": [
            ("test_zero", "0\n", "0 0 0\n"),
            ("test_example", "3723\n", "1 2 3\n"),
            ("test_under_one_minute", "59\n", "0 0 59\n"),
            ("test_exact_hour", "3600\n", "1 0 0\n"),
        ],
    },
    {
        "n": "08",
        "slug": "shopping-bill",
        "id": "py.l01.e08",
        "title": "Calculate a Shopping Bill",
        "activity": "write-code",
        "difficulty": "Intermediate",
        "examReadiness": "lesson-check",
        "objectives": "Multiply each price by its quantity, then add the two costs.",
        "prerequisites": "py.l01.e05 and py.l01.c02",
        "reads_input": True,
        "task": "A shopper buys two items. Read the price and the quantity of each item. Print the total cost.",
        "input": "Four lines. Line 1 is the price of item 1. Line 2 is the quantity of item 1. Line 3 is the price of item 2. Line 4 is the quantity of item 2. Every value is a whole number and is not negative.",
        "output": "Print one integer. It is the total cost.",
        "examples": [("10\n2\n3\n4", "32"), ("5\n0\n4\n1", "4")],
        "restrictions": [
            "The cost of one item is price times quantity.",
            "Do not use a list or a loop.",
            "Do not use sum().",
        ],
        "edges": [
            "A quantity can be 0. That item adds 0 to the bill.",
            "A price can be 0.",
        ],
        "hints": [
            "Find the cost of item 1.",
            "Find the cost of item 2.",
            "Add those two costs.",
        ],
        "tests": [
            ("test_two_items", "10\n2\n3\n4\n", "32\n"),
            ("test_zero_quantity", "5\n0\n4\n1\n", "4\n"),
            ("test_zero_prices", "0\n3\n0\n8\n", "0\n"),
        ],
    },
    {
        "n": "09",
        "slug": "calculate-an-average",
        "id": "py.l01.e09",
        "title": "Calculate an Average",
        "activity": "write-code",
        "difficulty": "Intermediate",
        "examReadiness": "lesson-check",
        "objectives": "Add three integers, divide by 3, and print a float with two decimal places.",
        "prerequisites": "py.l01.e03 and the study guide section on the average.",
        "reads_input": True,
        "task": "Read three integers. Each integer is on its own line. A value may be negative or zero. Print their average with two digits after the decimal point.",
        "input": "Three lines. Each line is one integer.",
        "output": "Print one number with two digits after the decimal point. 20 is printed as 20.00. Use this print form: print(f\"{average:.2f}\")",
        "examples": [("10\n20\n30", "20.00"), ("1\n1\n2", "1.33")],
        "restrictions": [
            "The average is the sum of the three values divided by 3.",
            "Use / for the division.",
            "Do not use sum().",
            "Do not use a list or a loop.",
            "There are always three values. Do not read a fourth line.",
        ],
        "edges": [
            "The values 1, 2, and 3. The average is 2.00.",
            "Three equal values, such as 5, 5, and 5. The average is 5.00.",
            "Three negative values, such as -1, -1, and -1. The average is -1.00.",
            "-3, 0, and 3. The average is 0.00.",
        ],
        "hints": [
            "Add the three numbers first.",
            "Then divide by 3 with /.",
            "/ gives a float. A float can have a fraction.",
        ],
        "tests": [
            ("test_whole_average", "10\n20\n30\n", "20.00\n"),
            ("test_one_third", "1\n1\n2\n", "1.33\n"),
            ("test_two", "1\n2\n3\n", "2.00\n"),
            ("test_equal_values", "5\n5\n5\n", "5.00\n"),
            ("test_all_negative", "-1\n-1\n-1\n", "-1.00\n"),
            ("test_negatives_balance", "-3\n0\n3\n", "0.00\n"),
            ("test_rounding", "2\n2\n3\n", "2.33\n"),
        ],
    },
    {
        "n": "10",
        "slug": "change-in-coins",
        "id": "py.l01.e10",
        "title": "Calculate Change Using Coins",
        "activity": "write-code",
        "difficulty": "Challenge",
        "examReadiness": "lesson-check",
        "objectives": "Subtract, then split the change into coins of 10, 5, and 1.",
        "prerequisites": "py.l01.e07 and py.l01.t03",
        "reads_input": True,
        "task": "Read a price and a payment. Both are whole numbers and are not negative. The payment is greater than or equal to the price. Print how many coins of 10, of 5, and of 1 make the change. Use as many coins of 10 as possible. Then use as many coins of 5 as possible. The rest is coins of 1.",
        "input": "Line 1 is the price. Line 2 is the payment.",
        "output": "Print three lines. Line 1 is the number of coins of 10. Line 2 is the number of coins of 5. Line 3 is the number of coins of 1.",
        "examples": [("24\n50", "2\n1\n1"), ("30\n30", "0\n0\n0")],
        "restrictions": [
            "Change is payment minus price.",
            "Use // and %.",
            "Do not use a loop.",
            "Do not use a list.",
        ],
        "edges": [
            "Change 0. Print 0, then 0, then 0.",
            "Change less than 5, such as 4. The result is 0, 0, and 4.",
            "Change less than 10 but not less than 5, such as 8. The result is 0, 1, and 3.",
        ],
        "hints": [
            "Find the change first.",
            "The same // and % steps from the seconds exercise work here.",
            "The group sizes are 10 and then 5, not 3600 and 60.",
            "A worked diagram is in the study guide.",
        ],
        "tests": [
            ("test_change_26", "24\n50\n", "2\n1\n1\n"),
            ("test_no_change", "30\n30\n", "0\n0\n0\n"),
            ("test_change_4", "0\n4\n", "0\n0\n4\n"),
            ("test_change_19", "1\n20\n", "1\n1\n4\n"),
            ("test_change_8", "2\n10\n", "0\n1\n3\n"),
        ],
    },
    {
        "n": "11",
        "slug": "predict-two-lines",
        "id": "py.l01.p01",
        "title": "Predict Two Printed Lines",
        "activity": "predict-output",
        "difficulty": "Beginner",
        "examReadiness": "intro-practice",
        "objectives": "Read two print calls and predict both lines.",
        "prerequisites": "py.l01.e01",
        "reads_input": False,
        "task": """Read this program. Do not copy it into `exercise.py`. Predict what it prints. Print only that output.

```python
print("Hello, Python")
print(2 + 3)
```""",
        "input": "The program reads no input.",
        "output": "Print the same lines the program would print. Do not print the program.",
        "examples": [(None, "Hello, Python\n5")],
        "restrictions": [
            "Work by hand before you run the shown program.",
            "Do not call input().",
        ],
        "edges": ["There are two lines. The second line is the sum, not the text 2 + 3."],
        "hints": ["The first print writes text. The second print writes a number."],
        "tests": [("test_two_lines", "", "Hello, Python\n5\n")],
    },
    {
        "n": "12",
        "slug": "predict-text-and-number",
        "id": "py.l01.p02",
        "title": "Predict Text and a Number",
        "activity": "predict-output",
        "difficulty": "Easy",
        "examReadiness": "intro-practice",
        "objectives": "See the difference between joining strings and adding integers.",
        "prerequisites": "py.l01.e03",
        "reads_input": False,
        "task": """Read this program. Predict both lines. Print only that output.

```python
print("8" + "3")
print(int("8") + int("3"))
```""",
        "input": "The program reads no input.",
        "output": "Print two lines.",
        "examples": [(None, "83\n11")],
        "restrictions": ["Do not copy the program into exercise.py."],
        "edges": ["The quotes make the first values strings."],
        "hints": ["A string joined to a string stays text. int() makes an integer before the add."],
        "tests": [("test_both_lines", "", "83\n11\n")],
    },
    {
        "n": "13",
        "slug": "predict-three-divisions",
        "id": "py.l01.p03",
        "title": "Predict Three Divisions",
        "activity": "predict-output",
        "difficulty": "Easy",
        "examReadiness": "intro-practice",
        "objectives": "Predict / , // , and % on the same two integers.",
        "prerequisites": "The study guide section on arithmetic.",
        "reads_input": False,
        "task": """Read this program. Predict the three lines.

```python
print(7 / 2)
print(7 // 2)
print(7 % 2)
```""",
        "input": "The program reads no input.",
        "output": "Print three lines. `/` can print a float.",
        "examples": [(None, "3.5\n3\n1")],
        "restrictions": ["Do not copy the program into exercise.py."],
        "edges": ["`/` is not the same as `//`. Equal is not part of this task."],
        "hints": ["`/` can leave a fraction. `//` keeps whole groups. `%` keeps what is left."],
        "tests": [("test_three_lines", "", "3.5\n3\n1\n")],
    },
    {
        "n": "14",
        "slug": "predict-125-seconds",
        "id": "py.l01.p04",
        "title": "Predict 125 Seconds",
        "activity": "predict-output",
        "difficulty": "Advanced",
        "examReadiness": "lesson-check",
        "objectives": "Predict a time split that is not the worked example.",
        "prerequisites": "The study guide diagram for hours, minutes, and seconds.",
        "reads_input": False,
        "task": """Read this program. The numbers are not the 4000 second example. Predict the printed line.

```python
seconds = 125
hours = seconds // 3600
left = seconds % 3600
minutes = left // 60
rest = left % 60
print(hours, minutes, rest)
```""",
        "input": "The program reads no input.",
        "output": "Print one line of three integers separated by one space.",
        "examples": [(None, "0 2 5")],
        "restrictions": ["Trace each step by hand. Do not copy the program into exercise.py."],
        "edges": ["125 is less than one hour, so the hours are 0."],
        "hints": ["Write the leftover after the hours step before you find the minutes."],
        "tests": [("test_125_seconds", "", "0 2 5\n")],
    },
    {
        "n": "15",
        "slug": "predict-change",
        "id": "py.l01.p05",
        "title": "Predict the Coin Lines",
        "activity": "predict-output",
        "difficulty": "Advanced",
        "examReadiness": "lesson-check",
        "objectives": "Predict change and the three coin counts from a shown program.",
        "prerequisites": "The study guide diagram for coins.",
        "reads_input": False,
        "task": """Read this program. The price and the payment are not the worked example. Predict the four lines.

```python
price = 16
payment = 50
change = payment - price
tens = change // 10
left = change % 10
fives = left // 5
ones = left % 5
print(change)
print(tens)
print(fives)
print(ones)
```""",
        "input": "The program reads no input.",
        "output": "Print four lines: the change, the coins of 10, the coins of 5, and the coins of 1.",
        "examples": [(None, "34\n3\n0\n4")],
        "restrictions": ["Use the largest coin first. Do not copy the program into exercise.py."],
        "edges": ["The leftover after the coins of 10 is less than 5, so the coins of 5 are 0."],
        "hints": ["Subtract first. Then split the change."],
        "tests": [("test_four_lines", "", "34\n3\n0\n4\n")],
    },
    {
        "n": "16",
        "slug": "trace-next-year",
        "id": "py.l01.t01",
        "title": "Trace Age Next Year",
        "activity": "trace-table",
        "difficulty": "Beginner",
        "examReadiness": "intro-practice",
        "objectives": "Write each name and each value for a one-step calculation.",
        "prerequisites": "py.l01.e04",
        "reads_input": False,
        "task": """Trace this algorithm by hand for age 17.

1. Store 17 in `age`.
2. Store `age + 1` in `next_age`.
3. Print `next_age`.

The form below uses a different age. It shows the labels only. Your trace uses age 17.

```text
age = 4
next_age = 5
print = 5
```""",
        "input": "There is no input. The age is 17.",
        "output": "Print three lines. Use the same labels as the form.",
        "examples": [(None, "age = 17\nnext_age = 18\nprint = 18")],
        "restrictions": ["Print the trace. Do not print only the final number."],
        "edges": ["The printed value and `next_age` are the same number in this trace."],
        "hints": ["Write one line each time a variable gets a value."],
        "tests": [("test_trace_17", "", "age = 17\nnext_age = 18\nprint = 18\n")],
    },
    {
        "n": "17",
        "slug": "trace-5000-seconds",
        "id": "py.l01.t02",
        "title": "Trace 5000 Seconds",
        "activity": "trace-table",
        "difficulty": "Advanced",
        "examReadiness": "lesson-check",
        "objectives": "Record every leftover while splitting 5000 seconds.",
        "prerequisites": "The study guide diagram. Do this before py.l01.e07.",
        "reads_input": False,
        "task": """Trace 5000 seconds by hand.

1. Store 5000 in `total_seconds`.
2. Store the whole hours in `hours`.
3. Store the leftover after the hours in `left`.
4. Store the whole minutes in `minutes`.
5. Store the leftover seconds in `seconds`.

This form uses 60 seconds. Your trace uses 5000 seconds.

```text
total_seconds = 60
hours = 0
left = 60
minutes = 1
seconds = 0
```""",
        "input": "There is no input. The amount is 5000 seconds.",
        "output": "Print five lines with those labels.",
        "examples": [
            (
                None,
                "total_seconds = 5000\nhours = 1\nleft = 1400\nminutes = 23\nseconds = 20",
            )
        ],
        "restrictions": [
            "One hour is 3600 seconds. One minute is 60 seconds.",
            "Minutes and seconds must be from 0 to 59.",
        ],
        "edges": ["5000 is more than one hour and less than two hours."],
        "hints": ["Do not start the minutes from 5000. Start them from the leftover."],
        "tests": [
            (
                "test_trace_5000",
                "",
                "total_seconds = 5000\nhours = 1\nleft = 1400\nminutes = 23\nseconds = 20\n",
            )
        ],
    },
    {
        "n": "18",
        "slug": "trace-change",
        "id": "py.l01.t03",
        "title": "Trace Change of 54",
        "activity": "trace-table",
        "difficulty": "Challenge",
        "examReadiness": "lesson-check",
        "objectives": "Record the change and each coin step.",
        "prerequisites": "The study guide coin diagram. Do this before py.l01.e10.",
        "reads_input": False,
        "task": """The price is 46. The payment is 100. Trace the change by hand.

1. Store the price and the payment.
2. Store the change.
3. Store the coins of 10 and the leftover.
4. Store the coins of 5.
5. Store the coins of 1.

This form uses a change of 0. Your trace uses price 46 and payment 100.

```text
price = 10
payment = 10
change = 0
tens = 0
left = 0
fives = 0
ones = 0
```""",
        "input": "There is no input. Use price 46 and payment 100.",
        "output": "Print seven lines with those labels.",
        "examples": [
            (
                None,
                "price = 46\npayment = 100\nchange = 54\ntens = 5\nleft = 4\nfives = 0\nones = 4",
            )
        ],
        "restrictions": ["Use as many coins of 10 as possible before coins of 5."],
        "edges": ["The leftover after the coins of 10 is less than 5."],
        "hints": ["Change is payment minus price. Then use // and %."],
        "tests": [
            (
                "test_trace_54",
                "",
                "price = 46\npayment = 100\nchange = 54\ntens = 5\nleft = 4\nfives = 0\nones = 4\n",
            )
        ],
    },
    {
        "n": "19",
        "slug": "debug-joined-text",
        "id": "py.l01.d01",
        "title": "Fix a Joined Sum",
        "activity": "debug",
        "difficulty": "Easy",
        "examReadiness": "intro-practice",
        "objectives": "Find a missing int() conversion.",
        "prerequisites": "py.l01.e03",
        "reads_input": True,
        "task": """This program should read two integers and print their sum. It prints the wrong result. The same program is in `buggy.py`.

```python
first = input()
second = input()
print(first + second)
```

For input `8` and `3`, this prints `83`. Write a fixed program in `exercise.py`.""",
        "input": "Two lines. Each line is one integer. A value may be negative or zero.",
        "output": "Print the numeric sum.",
        "examples": [("8\n3", "11"), ("4\n7", "11")],
        "restrictions": ["Fix the types. Do not use a list or a loop."],
        "edges": ["0 and 0. The sum is 0.", "-2 and 2. The sum is 0."],
        "hints": ["input() gives a string. The bug joins text."],
        "tests": [
            ("test_shown_case", "8\n3\n", "11\n"),
            ("test_other_values", "4\n7\n", "11\n"),
            ("test_zero", "0\n0\n", "0\n"),
            ("test_negative", "-2\n2\n", "0\n"),
        ],
        "buggy": '''# Buggy program for py.l01.d01
# Read this file. Write the fix in exercise.py.


def main():
    first = input()
    second = input()
    print(first + second)


if __name__ == "__main__":
    main()
''',
    },
    {
        "n": "20",
        "slug": "debug-item-cost",
        "id": "py.l01.d02",
        "title": "Fix an Item Cost",
        "activity": "debug",
        "difficulty": "Easy",
        "examReadiness": "intro-practice",
        "objectives": "Find why two strings cannot be multiplied.",
        "prerequisites": "py.l01.c02",
        "reads_input": True,
        "task": """This program should read a price and a quantity and print the cost. It stops with an error. The same program is in `buggy.py`.

```python
price = input()
quantity = input()
print(price * quantity)
```

Python cannot multiply two strings. Write a fixed program in `exercise.py`.""",
        "input": "Line 1 is the price. Line 2 is the quantity. Both are whole numbers and are not negative.",
        "output": "Print one integer. It is price times quantity.",
        "examples": [("10\n3", "30"), ("5\n0", "0")],
        "restrictions": ["The cost is price times quantity. Do not use a loop."],
        "edges": ["A quantity of 0 gives cost 0.", "A price of 0 gives cost 0."],
        "hints": ["Convert both lines before you multiply."],
        "tests": [
            ("test_ten_by_three", "10\n3\n", "30\n"),
            ("test_zero_quantity", "5\n0\n", "0\n"),
            ("test_zero_price", "0\n4\n", "0\n"),
        ],
        "buggy": '''# Buggy program for py.l01.d02
# Read this file. Write the fix in exercise.py.


def main():
    price = input()
    quantity = input()
    print(price * quantity)


if __name__ == "__main__":
    main()
''',
    },
    {
        "n": "21",
        "slug": "debug-hours",
        "id": "py.l01.d03",
        "title": "Fix the Time Split",
        "activity": "debug",
        "difficulty": "Advanced",
        "examReadiness": "lesson-check",
        "objectives": "Replace float division where the task needs whole groups.",
        "prerequisites": "py.l01.e07",
        "reads_input": True,
        "task": """This program should print hours, minutes, and seconds as integers. The minutes and the seconds must be from 0 to 59. The same program is in `buggy.py`.

```python
total = int(input())
hours = total / 3600
left = total % 3600
minutes = left / 60
seconds = left % 60
print(hours, minutes, seconds)
```

For 3723 seconds it does not print `1 2 3`. Write a fixed program in `exercise.py`.""",
        "input": "One line. The line is a whole number of seconds and is not negative.",
        "output": "Print hours, minutes, and seconds on one line, separated by one space.",
        "examples": [("3723", "1 2 3"), ("4000", "1 6 40")],
        "restrictions": [
            "One hour is 3600 seconds. One minute is 60 seconds.",
            "Do not use a loop.",
        ],
        "edges": [
            "3600 seconds is 1 0 0.",
            "59 seconds is 0 0 59.",
        ],
        "hints": ["Look at `/` and `//`. Whole groups need `//`."],
        "tests": [
            ("test_3723", "3723\n", "1 2 3\n"),
            ("test_4000", "4000\n", "1 6 40\n"),
            ("test_exact_hour", "3600\n", "1 0 0\n"),
            ("test_under_one_minute", "59\n", "0 0 59\n"),
        ],
        "buggy": '''# Buggy program for py.l01.d03
# Read this file. Write the fix in exercise.py.


def main():
    total = int(input())
    hours = total / 3600
    left = total % 3600
    minutes = left / 60
    seconds = left % 60
    print(hours, minutes, seconds)


if __name__ == "__main__":
    main()
''',
    },
    {
        "n": "22",
        "slug": "complete-difference",
        "id": "py.l01.c01",
        "title": "Complete the Difference",
        "activity": "complete-code",
        "difficulty": "Easy",
        "examReadiness": "intro-practice",
        "objectives": "Finish a program that subtracts two integers.",
        "prerequisites": "py.l01.e03",
        "reads_input": True,
        "task": "The two integers are already read in `exercise.py`. Print the first integer minus the second integer. Replace `raise NotImplementedError` with your line.",
        "input": "Line 1 is the first integer. Line 2 is the second integer. A value may be negative or zero.",
        "output": "Print one integer.",
        "examples": [("10\n3", "7"), ("3\n10", "-7")],
        "restrictions": ["Use `-`. Do not use a list or a loop."],
        "edges": ["0 and 0. The difference is 0.", "-2 and -5. The difference is 3."],
        "hints": ["Subtract means the second value is taken away from the first."],
        "body": "    first = int(input())\n    second = int(input())\n    raise NotImplementedError\n",
        "tests": [
            ("test_ten_minus_three", "10\n3\n", "7\n"),
            ("test_zero", "0\n0\n", "0\n"),
            ("test_smaller_first", "3\n10\n", "-7\n"),
            ("test_negatives", "-2\n-5\n", "3\n"),
        ],
    },
    {
        "n": "23",
        "slug": "complete-one-item",
        "id": "py.l01.c02",
        "title": "Complete One Item Cost",
        "activity": "complete-code",
        "difficulty": "Easy",
        "examReadiness": "intro-practice",
        "objectives": "Finish a program that multiplies price by quantity.",
        "prerequisites": "py.l01.e05",
        "reads_input": True,
        "task": "The price and the quantity are already read in `exercise.py`. Print the cost of that one item.",
        "input": "Line 1 is the price. Line 2 is the quantity. Both are whole numbers and are not negative.",
        "output": "Print one integer.",
        "examples": [("6\n4", "24"), ("8\n0", "0")],
        "restrictions": ["Cost is price times quantity."],
        "edges": ["A quantity of 0 gives cost 0."],
        "hints": ["Use * ."],
        "body": "    price = int(input())\n    quantity = int(input())\n    raise NotImplementedError\n",
        "tests": [
            ("test_six_by_four", "6\n4\n", "24\n"),
            ("test_zero_quantity", "8\n0\n", "0\n"),
            ("test_zero_price", "0\n9\n", "0\n"),
        ],
    },
    {
        "n": "24",
        "slug": "complete-groups",
        "id": "py.l01.c03",
        "title": "Complete Groups and Leftover",
        "activity": "complete-code",
        "difficulty": "Intermediate",
        "examReadiness": "lesson-check",
        "objectives": "Finish a program that prints whole groups and the leftover.",
        "prerequisites": "py.l01.p03. Do this before py.l01.e07.",
        "reads_input": True,
        "task": "The total and the group size are already read in `exercise.py`. The group size is never 0. Print how many whole groups fit. Then print what is left.",
        "input": "Line 1 is the total. Line 2 is the group size. Both are whole numbers. The total is not negative. The group size is greater than 0.",
        "output": "Print two lines. Line 1 is the number of whole groups. Line 2 is the leftover.",
        "examples": [("17\n5", "3\n2"), ("0\n5", "0\n0")],
        "restrictions": ["Use // and %. Do not use a loop."],
        "edges": ["A total of 0 gives 0 groups and leftover 0.", "100 and 60 give 1 group and leftover 40."],
        "hints": ["The first printed line uses //. The second printed line uses %."],
        "body": "    total = int(input())\n    size = int(input())\n    raise NotImplementedError\n",
        "tests": [
            ("test_17_and_5", "17\n5\n", "3\n2\n"),
            ("test_zero_total", "0\n5\n", "0\n0\n"),
            ("test_100_and_60", "100\n60\n", "1\n40\n"),
        ],
    },
    {
        "n": "25",
        "slug": "explain-text-and-number",
        "id": "py.l01.w01",
        "title": "Explain 83 and 11",
        "activity": "explain",
        "difficulty": "Easy",
        "examReadiness": "intro-practice",
        "objectives": "Explain the difference between string join and integer addition.",
        "prerequisites": "py.l01.p02",
        "reads_input": False,
        "task": """Explain this program in your own words.

```python
print("8" + "3")
print(int("8") + int("3"))
```

Say why the first line prints 83. Say why the second line prints 11. Use the words string, integer, and print.

Write the explanation in `answer.md`, under the line `Answer:`. This task has no program to hand in.""",
        "input": "The program reads no input.",
        "output": "A short written explanation. Pytest does not grade the words.",
        "examples": [
            (
                None,
                "A different explanation, to show the form only:\nThe value 2 is an integer. The value 3 is an integer. Add gives 5. print writes 5.",
            )
        ],
        "restrictions": [
            "Do not only write the two numbers.",
            "Name the type of each value.",
        ],
        "edges": ["The quotes are part of the reason. The quotes are not part of the printed text."],
        "hints": ["Start with the first print. Then explain int()."],
        "tests": [],
    },
    {
        "n": "26",
        "slug": "explain-largest-coin",
        "id": "py.l01.w02",
        "title": "Explain the Largest Coin",
        "activity": "explain",
        "difficulty": "Advanced",
        "examReadiness": "lesson-check",
        "objectives": "Explain why the largest coin comes first.",
        "prerequisites": "The study guide coin diagram.",
        "reads_input": False,
        "task": """The change is 16. The rule is: use as many coins of 10 as possible, then as many coins of 5 as possible, then coins of 1.

Explain why you do not start with coins of 5. State the coin counts for the rule. Then state the coin counts if coins of 5 come first.

Write the explanation in `answer.md`, under the line `Answer:`. Do not write a program.""",
        "input": "There is no input. The change is 16.",
        "output": "A short written explanation. Pytest does not grade the words.",
        "examples": [
            (
                None,
                "Name the rule. Then give the counts for that rule. Then give the counts for the other order.",
            )
        ],
        "restrictions": ["Use the change 16, not the worked example of 43."],
        "edges": ["16 is greater than 10 and is not a multiple of 5."],
        "hints": ["Compute both orders by hand before you write."],
        "tests": [],
    },
    {
        "n": "27",
        "slug": "combined-greeting-and-age",
        "id": "py.l01.m01",
        "title": "Greeting and Next Year",
        "activity": "combined",
        "difficulty": "Intermediate",
        "examReadiness": "intro-practice",
        "objectives": "Use a string and an integer in one program.",
        "prerequisites": "py.l01.e02 and py.l01.e04",
        "reads_input": True,
        "task": "Read a name and an age. The age is a whole number and is not negative. Print a greeting. Then print the age next year.",
        "input": "Line 1 is the name. Line 2 is the age.",
        "output": "Print two lines. The first line is Hello, and then the name. The second line is Next year: and then the new age. Put one space after the colon.",
        "examples": [("Ada\n17", "Hello, Ada\nNext year: 18"), ("Noa\n0", "Hello, Noa\nNext year: 1")],
        "restrictions": [
            "Do not convert the name to a number.",
            "Convert the age with int().",
            "Do not use a loop or a list.",
        ],
        "edges": ["A one-letter name is valid.", "Age 0. Next year is 1."],
        "hints": ["This joins one idea from the name exercise and one idea from the age exercise."],
        "tests": [
            ("test_ada", "Ada\n17\n", "Hello, Ada\nNext year: 18\n"),
            ("test_zero_age", "Noa\n0\n", "Hello, Noa\nNext year: 1\n"),
            ("test_one_letter", "A\n64\n", "Hello, A\nNext year: 65\n"),
        ],
    },
    {
        "n": "28",
        "slug": "combined-cost-and-change",
        "id": "py.l01.m02",
        "title": "Cost and Change",
        "activity": "combined",
        "difficulty": "Challenge",
        "examReadiness": "lesson-check",
        "objectives": "Find a cost, then split the change into coins.",
        "prerequisites": "py.l01.e08 and py.l01.e10",
        "reads_input": True,
        "task": "A shopper buys one item and pays. Read the price, the quantity, and the payment. The payment is greater than or equal to the cost. Print the cost. Then print the coins of 10, of 5, and of 1 that make the change. Use as many coins of 10 as possible, then coins of 5, then coins of 1.",
        "input": "Line 1 is the price. Line 2 is the quantity. Line 3 is the payment. Every value is a whole number and is not negative.",
        "output": "Print four lines. Line 1 is the cost. The next three lines are the coins of 10, of 5, and of 1.",
        "examples": [("10\n2\n50", "20\n3\n0\n0"), ("7\n1\n7", "7\n0\n0\n0")],
        "restrictions": [
            "Cost is price times quantity.",
            "Change is payment minus cost.",
            "Do not use a loop or a list.",
        ],
        "edges": [
            "Quantity 0 and payment 0. The cost is 0 and every coin count is 0.",
            "Price 3, quantity 3, payment 20. The cost is 9 and the change is 11.",
        ],
        "hints": [
            "Find the cost before the change.",
            "Then use the same coin steps as the coin exercise.",
        ],
        "tests": [
            ("test_cost_20", "10\n2\n50\n", "20\n3\n0\n0\n"),
            ("test_exact_payment", "7\n1\n7\n", "7\n0\n0\n0\n"),
            ("test_zero_quantity", "5\n0\n0\n", "0\n0\n0\n0\n"),
            ("test_change_11", "3\n3\n20\n", "9\n1\n0\n1\n"),
        ],
    },
]


def readiness_text(item):
    use = "Practice" if item["examReadiness"] == "intro-practice" else "Lesson check"
    return f"Not an official exam. Use: {use}."


def starter(item):
    body = item.get("body", "    raise NotImplementedError\n")
    return (
        f"# Exercise: {item['id']}\n"
        "# Write your program inside main.\n"
        "# Print the result. Do not return it.\n"
        "\n"
        "\n"
        "def main():\n"
        f"{body}\n"
        "\n"
        'if __name__ == "__main__":\n'
        "    main()\n"
    )


def answer_file():
    return (
        "# Explanation\n"
        "\n"
        "Answer:\n"
        "\n"
        "Write your explanation here.\n"
        "\n"
        "Use short sentences.\n"
    )


def readme(item):
    if item["activity"] in {"predict-output", "trace-table"}:
        examples = [
            "No sample output is given for this task. "
            "Compute the output by hand. The task shows the program or the line labels.\n"
        ]
    else:
        examples = []
        for index, (given, result) in enumerate(item["examples"], start=1):
            shown = "(no input)" if given is None else given
            examples.append(
                f"### Example {index}\n\n"
                "Input:\n\n"
                f"```text\n{shown}\n```\n\n"
                "Output:\n\n"
                f"```text\n{result}\n```\n"
            )
    restrictions = "\n".join(f"- {line}" for line in item["restrictions"])
    edges = "\n".join(f"- {line}" for line in item["edges"])
    hints = "\n".join(f"- {line}" for line in item["hints"])
    if item["reads_input"]:
        input_note = "\n\nCall `input()` with no message inside the parentheses."
    else:
        input_note = "\n\nDo not call `input()`."
    steps = EXPLAIN_STEPS if item["activity"] == "explain" else CODE_STEPS
    if item["activity"] == "explain":
        result_line = "Do not return a value. This activity has no program."
    else:
        result_line = "Print only the result. Do not return it."
    if item["activity"] == "explain":
        work = """## Your answer

Write in `answer.md` under `Answer:`. Replace the line `Write your explanation here.`

Pytest does not grade the words. It only checks that the placeholder is gone. Your instructor reads the explanation.
"""
    elif item["activity"] == "debug":
        work = """## Buggy program

Read `buggy.py`. You can run it from this folder:

```bash
python buggy.py
```

Write the fixed program in `exercise.py`. The unfinished `main` raises `NotImplementedError`.
"""
    elif item["activity"] == "complete-code":
        work = """## Starter

`exercise.py` already reads the input. Replace `raise NotImplementedError` with the missing lines.

Run the program from this folder:

```bash
python exercise.py
```
"""
    else:
        work = """## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```
"""
    return f"""# {item["n"]} — {item["title"]}

| | |
| --- | --- |
| Exercise ID | `{item["id"]}` |
| Activity | {ACTIVITY_LABEL[item["activity"]]} |
| Difficulty | {item["difficulty"]} |
| Exam readiness | {readiness_text(item)} |
| Learning objective | {item["objectives"]} |
| Prerequisites | {item["prerequisites"]} |

## Task

{item["task"]}

## Input

{item["input"]}{input_note}

## Output

{item["output"]}

{result_line}

## Examples

{"".join(examples)}
## Restrictions

{restrictions}

## Edge cases

{edges}

{steps}
## Hints

{hints}

{work}
## Test

From the repository root:

```bash
pytest practices/lesson-01/{item["n"]}-{item["slug"]}
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../curriculum/modules/py.l01-variables-io/study-guide.md).
"""


def test_file(item):
    if item["activity"] == "explain":
        return (
            "from pathlib import Path\n"
            "\n"
            "from tests.support import expect_explanation_started\n"
            "\n"
            "EXERCISE = Path(__file__).resolve().parent\n"
            "\n"
            "\n"
            "def test_explanation_is_started():\n"
            "    expect_explanation_started(EXERCISE / \"answer.md\")\n"
        )
    lines = [
        "from pathlib import Path",
        "",
        "from tests.support import expect_output",
        "",
        "EXERCISE = Path(__file__).resolve().parent",
        "",
    ]
    for name, stdin, expected in item["tests"]:
        lines.append(f"def {name}():")
        lines.append(f"    expect_output(EXERCISE, {stdin!r}, {expected!r})")
        lines.append("")
    return "\n".join(lines)


def sync_curriculum():
    path = ROOT / "curriculum/metadata/curriculum.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    lesson = next(item for item in data["lessons"] if item["id"] == "py.l01")
    lesson["exercises"] = [
        {
            "id": item["id"],
            "title": item["title"],
            "activityType": item["activity"],
            "difficulty": item["difficulty"],
            "examReadiness": item["examReadiness"],
            "path": f"practices/lesson-01/{item['n']}-{item['slug']}",
            "sourceId": None,
        }
        for item in EXERCISES
    ]
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main():
    LESSON.mkdir(parents=True, exist_ok=True)
    for item in EXERCISES:
        folder = LESSON / f"{item['n']}-{item['slug']}"
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "README.md").write_text(readme(item), encoding="utf-8")
        (folder / "test_exercise.py").write_text(test_file(item), encoding="utf-8")
        if item["activity"] == "explain":
            (folder / "answer.md").write_text(answer_file(), encoding="utf-8")
            exercise = folder / "exercise.py"
            if exercise.exists():
                exercise.unlink()
        else:
            (folder / "exercise.py").write_text(starter(item), encoding="utf-8")
            answer = folder / "answer.md"
            if answer.exists():
                answer.unlink()
        buggy = folder / "buggy.py"
        if "buggy" in item:
            buggy.write_text(item["buggy"], encoding="utf-8")
        elif buggy.exists():
            buggy.unlink()
    sync_curriculum()
    print(f"Wrote {len(EXERCISES)} exercises")


if __name__ == "__main__":
    main()
