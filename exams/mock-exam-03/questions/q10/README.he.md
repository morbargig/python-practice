<div dir="rtl">

# שאלה 10. מספרי רמה ברקורסיה

זהו חומר תרגול לא רשמי. זה אינו מבחן מה״ט רשמי.

נתונות הפונקציות `same_from`, `is_level` ו-`first_level`. אל תשנו אותן.

עקבו אחרי הקריאות וכתבו את `all_level` ברקורסיה.

בוחרים את תשובות השאלון לסעיפים א ו-ב ב-`answers.json`. משאירים ערך `null` עד שבוחרים.


English page: [README.md](README.md)

---

הקודם: [שאלה 9. חדרי מלון](../q09/README.he.md) · הבא: אין

</div>

## Quiz

### a1

What is the returned value of the first traced call named in part a?

- `A`: True
- `B`: False
- `C`: 222
- `D`: -1

Choose exactly one option.

### a2

What is the returned value of the second traced call named in part a?

- `A`: True
- `B`: False
- `C`: 221
- `D`: 1

Choose exactly one option.

### a3

What does is_level(num) do in general?

- `A`: It returns False for a one-digit number, and otherwise returns True only when every digit equals the digit on its right.
- `B`: It returns True for every positive integer.
- `C`: It returns True when the digits increase.
- `D`: It returns the first digit.

Choose exactly one option.

### b1

For the list named in part b, what does first_level return?

- `A`: 12
- `B`: 22
- `C`: 7
- `D`: -1

Choose exactly one option.

### b2

What does first_level do in general?

- `A`: It returns the first level number in the list, or -1 if none is a level number.
- `B`: It returns the last level number.
- `C`: It returns True when every number is a level number.
- `D`: It returns how many level numbers the list has.

Choose exactly one option.

## How to answer the quiz

1. Read the supplied Python code.
2. Study each question.
3. Choose the correct answer.
4. Start the quiz and choose the answers in the window.
5. Run the test.
6. Review the feedback.
7. Retry when an answer is incorrect.

Leave a value as `null` until you choose. Use option ids such as `"A"` or `"T"`. A multiple-select answer is a list, such as `["A", "B"]`.

This is unofficial practice. The public tests store the expected choices so they can grade correctness. Those choices are not hidden.

## התחלת השאלון

מתיקיית השורש של המאגר:

```bash
python scripts/run_quiz.py exams/mock-exam-03/questions/q10
```

בחלק מהמחשבים הפקודה היא `python3`.

בוחרים תשובות בחלון.

התשובות נשמרות אוטומטית בקובץ `answers.json`.

אם אי אפשר לפתוח חלון, אותה פקודה משתמשת במסוף.

אין לערוך את `answers.json` ביד.

## בדיקת התשובות

מתיקיית השורש של המאגר:

```bash
python -m pytest exams/mock-exam-03/questions/q10
```
