<div dir="rtl">

# שאלה 5. ירידות קור ביומן מזג אוויר

זהו חומר תרגול לא רשמי. זה אינו מבחן מה״ט רשמי.

כתבו את `is_cold_drop` ואת `cold_drop_days`.

`cold_drop_days` משתמשת ב-`is_cold_drop` ומחזירה רשימה חדשה.

בוחרים את תשובות השאלון לסעיף ג ב-`answers.json`. משאירים ערך `null` עד שבוחרים.


English page: [README.md](README.md)

---

הקודם: [שאלה 4. ימי השאלה בספרייה](../q04/README.he.md) · הבא: [שאלה 6. הקלטות באולפן](../q06/README.he.md)

</div>

## Quiz

### c1

What is the shortest possible list returned by cold_drop_days?

- `A`: 0
- `B`: 1
- `C`: n
- `D`: n - 1

Choose exactly one option.

### c2

Which example with n = 4 reaches that shortest length?

- `A`: [[1, 8], [2, 8], [3, 8], [4, 8]] with limit 8
- `B`: [[1, 12], [2, 7], [3, 9], [4, 6]] with limit 8
- `C`: [[1, 9], [2, 8], [3, 9], [4, 8]] with limit 8
- `D`: [[1, 10], [2, 1], [3, 10], [4, 1]] with limit 8

Choose exactly one option.

### c3

What is the longest possible list returned by cold_drop_days for n = 4?

- `A`: 4
- `B`: 3
- `C`: 2
- `D`: 1

Choose exactly one option.

### c4

Which example with n = 4 reaches that longest length?

- `A`: [[1, 9], [2, 8], [3, 9], [4, 8]] with limit 8
- `B`: [[1, 8], [2, 8], [3, 8], [4, 8]] with limit 8
- `C`: [[1, 1], [2, 2], [3, 3], [4, 4]] with limit 8
- `D`: [[1, 12], [2, 11], [3, 10], [4, 9]] with limit 8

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
python scripts/run_quiz.py exams/mock-exam-03/questions/q05
```

בחלק מהמחשבים הפקודה היא `python3`.

בוחרים תשובות בחלון.

התשובות נשמרות אוטומטית בקובץ `answers.json`.

אם אי אפשר לפתוח חלון, אותה פקודה משתמשת במסוף.

אין לערוך את `answers.json` ביד.

## בדיקת התשובות

מתיקיית השורש של המאגר:

```bash
python -m pytest exams/mock-exam-03/questions/q05
```
