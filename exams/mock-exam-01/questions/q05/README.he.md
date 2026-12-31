<div dir="rtl">

# שאלה 5. קפיצות חום ביומן מזג אוויר

זהו חומר תרגול לא רשמי. זה אינו מבחן מה״ט רשמי.

| | |
| --- | --- |
| שאלה | 5 |
| חלק | ב |
| נקודות | 15 |
| מטרות למידה | לעבור על ערכים דמויי רשומה. לכתוב פונקציית עזר לאינדקס אחד. ליצור רשימת תוצאה חדשה. |
| ידע קודם | רשימות, פונקציות והשוואות |
| בדיקה | אוטומטית |

יומן מזג אוויר הוא רשימה של קריאות. כל קריאה היא רשימה `[day, temperature]`.

**קפיצת חום** באינדקס `k` מתרחשת רק כאשר `k` גדול מ-0, והטמפרטורה באינדקס `k` גדולה מהטמפרטורה באינדקס `k - 1` ביותר מ-`limit`.

האינדקס `0` לעולם אינו קפיצת חום. עלייה השווה ל-`limit` אינה קפיצת חום.

דוגמה: `[[1, 20], [2, 21], [3, 26], [4, 25], [5, 30]]` עם `limit = 3` כוללת קפיצות חום בימים `3` ו-`5`.

## סעיף א — 5 נקודות

כתבו את `is_heat_jump`. שמרו על החתימה:

```python
def is_heat_jump(log, k, limit):
```

החזירו `True` אם האינדקס `k` הוא קפיצת חום. אחרת החזירו `False`. אם `k` מחוץ ליומן, החזירו `False`.

## סעיף ב — 6 נקודות

כתבו את `heat_jump_days`. שמרו על החתימה:

```python
def heat_jump_days(log, limit):
```

החזירו רשימה חדשה של מספרי הימים שבהם הייתה קפיצת חום, לפי הסדר. השתמשו ב-`is_heat_jump`. אל תשנו את היומן המקורי.

## סעיף ג — 4 נקודות

ביומן יש `n` קריאות.

1. מה האורך הקטן ביותר האפשרי של הרשימה שמוחזרת מ-`heat_jump_days`? תנו יומן באורך 4 וערך `limit` שמגיעים לאורך הזה.
2. מה האורך הגדול ביותר האפשרי של הרשימה שמוחזרת מ-`heat_jump_days`? תנו יומן באורך 4 וערך `limit` שמגיעים לאורך הזה.

בוחרים את תשובות השאלון לסעיף ג ב-`answers.json`. משאירים ערך `null` עד שבוחרים.

## הגבלות

- שמרו על שמות הפונקציות.
- השתמשו ב-`is_heat_jump` בתוך `heat_jump_days`.
- צרו רשימה חדשה. אל תשנו את היומן המקורי.
- גדול מ- אינו גדול מ- או שווה ל-.

## מקרי קצה

- יומן עם קריאה אחת מחזיר רשימה ריקה.
- אינדקס `0` אינו קפיצת חום.
- טמפרטורות שוות אינן קפיצת חום.
- עלייה השווה ל-`limit` אינה קפיצת חום.
- אינדקס מחוץ ליומן אינו קפיצת חום.

## צעדים

1. קראו את השאלה.
2. זהו את הקלט.
3. זהו את הפלט הצפוי.
4. תכננו את האלגוריתם.
5. עקבו אחרי האלגוריתם ביד.
6. כתבו את הקוד.
7. בדקו את התוצאה.
8. בדקו את מקרי הקצה.
9. הסבירו את הפתרון.

## בדיקה

מתיקיית השורש של המאגר:

```bash
python -m pytest exams/mock-exam-01/questions/q05
```

העמוד באנגלית: [README.md](README.md).

---

הקודם: [שאלה 4. מקומות בסדנאות](../q04/README.he.md) · הבא: [שאלה 6. תחנות השכרת אופניים](../q06/README.he.md)

</div>

## Quiz

### c1

A log has n readings. What is the smallest possible length of the list returned by heat_jump_days?

- `A`: 0
- `B`: 1
- `C`: n
- `D`: n - 1

Choose exactly one option.

### c2

Which log of length 4 and limit reach that smallest length?

- `A`: [[1, 10], [2, 10], [3, 10], [4, 10]] with limit 3
- `B`: [[1, 10], [2, 20], [3, 30], [4, 40]] with limit 3
- `C`: [[1, 20], [2, 21], [3, 26], [4, 30]] with limit 3
- `D`: [[1, 1], [2, 5], [3, 9], [4, 13]] with limit 3

Choose exactly one option.

### c3

What is the largest possible length of the list returned by heat_jump_days for a log of length 4?

- `A`: 4
- `B`: 3
- `C`: 2
- `D`: 1

Choose exactly one option.

### c4

Which log of length 4 and limit reach that largest length?

- `A`: [[1, 1], [2, 5], [3, 9], [4, 13]] with limit 3
- `B`: [[1, 10], [2, 10], [3, 10], [4, 10]] with limit 3
- `C`: [[1, 20], [2, 21], [3, 22], [4, 23]] with limit 3
- `D`: [[1, 4], [2, 3], [3, 2], [4, 1]] with limit 0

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
python scripts/run_quiz.py exams/mock-exam-01/questions/q05
```

בחלק מהמחשבים הפקודה היא `python3`.

בוחרים תשובות בחלון.

התשובות נשמרות אוטומטית בקובץ `answers.json`.

אם אי אפשר לפתוח חלון, אותה פקודה משתמשת במסוף.

אין לערוך את `answers.json` ביד.

## בדיקת התשובות

מתיקיית השורש של המאגר:

```bash
python -m pytest exams/mock-exam-01/questions/q05
```
