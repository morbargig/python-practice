<div dir="rtl">

# שאלה 3. מעקב אחרי בדיקת רכס

זהו חומר תרגול לא רשמי. זה אינו מבחן מה״ט רשמי.

נתונה הפונקציה `is_ridge`. אל תשנו אותה.

עקבו אחרי הקריאה, כתבו מה הפונקציה מבצעת, ובדקו טענה על אורך הרשימה.
בוחרים את תשובות השאלון ב-`answers.json`. משאירים ערך `null` עד שבוחרים.


English page: [README.md](README.md)

---

הקודם: [שאלה 2. סכום ספרות זוגי](../q02/README.he.md) · הבא: [שאלה 4. ימי השאלה בספרייה](../q04/README.he.md)

</div>

## Quiz

### a1

The list is values = [2, 5, 8, 4, 1]. What does is_ridge(values) return?

- `A`: True
- `B`: False
- `C`: 8
- `D`: None

Choose exactly one option.

### a2

In that call, which index is the peak?

- `A`: 0
- `B`: 1
- `C`: 2
- `D`: 4

Choose exactly one option.

### a3

A different order of the same numbers can make is_ridge return a different value.

- `T`: True
- `F`: False

Choose `T` or `F`.

### b

What does is_ridge do in general?

- `A`: It returns True when the list has at least 3 values, one peak that is not at an end, a strict increase up to that peak, and a strict decrease after it.
- `B`: It returns True when the list is sorted.
- `C`: It returns True when the list length is odd.
- `D`: It returns True when the largest value is first.

Choose exactly one option.

### c

A student claims: if is_ridge returns True, then the list length is always odd. Which statement is correct?

- `A`: The claim is false. [1, 3, 5, 2] returns True and has even length.
- `B`: The claim is true for every True result.
- `C`: The claim is false because is_ridge never returns True.
- `D`: The claim is true only when the peak is at index 0.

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
python scripts/run_quiz.py exams/mock-exam-03/questions/q03
```

בחלק מהמחשבים הפקודה היא `python3`.

בוחרים תשובות בחלון.

התשובות נשמרות אוטומטית בקובץ `answers.json`.

אם אי אפשר לפתוח חלון, אותה פקודה משתמשת במסוף.

אין לערוך את `answers.json` ביד.

## בדיקת התשובות

מתיקיית השורש של המאגר:

```bash
python -m pytest exams/mock-exam-03/questions/q03
```
