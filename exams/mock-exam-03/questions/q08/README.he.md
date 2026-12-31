<div dir="rtl">

# שאלה 8. מטריצות שפה

זהו חומר תרגול לא רשמי. זה אינו מבחן מה״ט רשמי.

כתבו את `is_rim` ואת `fill_rim`.

`fill_rim` משנה את המטריצה במקום.

בוחרים את תשובת השאלון על הסיבוכיות ב-`answers.json`. משאירים ערך `null` עד שבוחרים.


English page: [README.md](README.md)

---

הקודם: [שאלה 7. מעקב אחרי ציון זוג הפוך](../q07/README.he.md) · הבא: [שאלה 9. חדרי מלון](../q09/README.he.md)

</div>

## Quiz

### b1

What is the time complexity of is_rim for a matrix with r rows and c columns?

- `A`: O(r * c), because each cell can be visited
- `B`: O(1), because one comparison is enough
- `C`: O(r + c), because only the first row is visited
- `D`: O(2), because a matrix has two kinds of cells

Choose exactly one option.

### b2

A rim check must compare boundary values with interior values.

- `T`: True
- `F`: False

Choose `T` or `F`.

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
python scripts/run_quiz.py exams/mock-exam-03/questions/q08
```

בחלק מהמחשבים הפקודה היא `python3`.

בוחרים תשובות בחלון.

התשובות נשמרות אוטומטית בקובץ `answers.json`.

אם אי אפשר לפתוח חלון, אותה פקודה משתמשת במסוף.

אין לערוך את `answers.json` ביד.

## בדיקת התשובות

מתיקיית השורש של המאגר:

```bash
python -m pytest exams/mock-exam-03/questions/q08
```
