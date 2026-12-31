<div dir="rtl">

# שאלה 5. התאוששות ניקוד ביומן משחק

זהו חומר תרגול לא רשמי. זה אינו מבחן מה״ט רשמי.

| | |
| --- | --- |
| שאלה | 5 |
| חלק | ב |
| נקודות | 15 |
| מטרות למידה | לעבור על ערכים דמויי רשומה. לכתוב פונקציית עזר לאינדקס אחד. ליצור רשימת תוצאה חדשה. |
| ידע קודם | רשימות, פונקציות והשוואות |
| בדיקה | אוטומטית |

יומן משחק הוא רשימת קריאות. כל קריאה היא רשימה `[round, score]`.

**התאוששות** באינדקס `k` מתרחשת רק כאשר `k` גדול מ-0, הניקוד ב-`k - 1` קטן מ-`floor`, והניקוד ב-`k` גדול מ-`floor` או שווה לו.

אינדקס `0` לעולם אינו התאוששות. ניקוד קודם השווה ל-`floor` אינו מתחת לרצפה. ניקוד נוכחי השווה ל-`floor` הוא התאוששות אם הניקוד הקודם מתחת לרצפה.

דוגמה: `[[1, 40], [2, 55], [3, 48], [4, 62], [5, 51]]` עם `floor = 50` כולל התאוששויות בסבבים `2` ו-`4`.

## סעיף א — 5 נקודות

כתבו את `is_recovery`. שמרו על החתימה:

```python
def is_recovery(log, k, floor):
```

החזירו `True` אם אינדקס `k` הוא התאוששות. אחרת החזירו `False`. אם `k` מחוץ לרשימה, החזירו `False`.

## סעיף ב — 6 נקודות

כתבו את `recovery_rounds`. שמרו על החתימה:

```python
def recovery_rounds(log, floor):
```

החזירו רשימה חדשה של מספרי הסבבים שבהם הייתה התאוששות, לפי הסדר. השתמשו ב-`is_recovery`. אין לשנות את היומן המקורי.

## סעיף ג — 4 נקודות

ביומן יש `n` קריאות.

1. מה האורך הקטן ביותר האפשרי של הרשימה ש-`recovery_rounds` מחזירה? תנו יומן באורך 4 וערך `floor` שמגיעים לאורך הזה.
2. מה האורך הגדול ביותר האפשרי של הרשימה ש-`recovery_rounds` מחזירה? תנו יומן באורך 4 וערך `floor` שמגיעים לאורך הזה.

בוחרים את תשובות השאלון לסעיף ג ב-`answers.json`. משאירים ערך `null` עד שבוחרים.

## הגבלות

- שמרו על שמות הפונקציות.
- השתמשו ב-`is_recovery` בתוך `recovery_rounds`.
- צרו רשימה חדשה. אין לשנות את היומן המקורי.
- קטן מ- אינו קטן מ- או שווה ל-.
- גדול מ- או שווה ל- כולל שוויון.

## מקרי קצה

- יומן עם קריאה אחת מחזיר רשימה ריקה.
- אינדקס `0` אינו התאוששות.
- ניקוד קודם השווה ל-`floor` אינו התאוששות.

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
python -m pytest exams/mock-exam-02/questions/q05
```

העמוד באנגלית: [README.md](README.md).

---

הקודם: [שאלה 4. דקות ביקור במרפאה](../q04/README.he.md) · הבא: [שאלה 6. שיעורים בקורסי שפה](../q06/README.he.md)

</div>

## Quiz

### c1

What is the smallest possible length of the list returned by recovery_rounds?

- `A`: 0
- `B`: 1
- `C`: n
- `D`: n - 1

Choose exactly one option.

### c2

Which log of length 4 and floor reach that smallest length?

- `A`: [[1, 50], [2, 50], [3, 50], [4, 50]] with floor 50
- `B`: [[1, 40], [2, 50], [3, 40], [4, 50]] with floor 50
- `C`: [[1, 10], [2, 60], [3, 10], [4, 60]] with floor 50
- `D`: [[1, 49], [2, 50], [3, 51], [4, 52]] with floor 50

Choose exactly one option.

### c3

What is the largest possible length of the list returned by recovery_rounds for a log of length 4?

- `A`: 4
- `B`: 3
- `C`: 2
- `D`: 1

Choose exactly one option.

### c4

Which log of length 4 and floor reach that largest length?

- `A`: [[1, 40], [2, 50], [3, 40], [4, 50]] with floor 50
- `B`: [[1, 50], [2, 50], [3, 50], [4, 50]] with floor 50
- `C`: [[1, 60], [2, 70], [3, 80], [4, 90]] with floor 50
- `D`: [[1, 40], [2, 41], [3, 42], [4, 43]] with floor 50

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
python scripts/run_quiz.py exams/mock-exam-02/questions/q05
```

בחלק מהמחשבים הפקודה היא `python3`.

בוחרים תשובות בחלון.

התשובות נשמרות אוטומטית בקובץ `answers.json`.

אם אי אפשר לפתוח חלון, אותה פקודה משתמשת במסוף.

אין לערוך את `answers.json` ביד.

## בדיקת התשובות

מתיקיית השורש של המאגר:

```bash
python -m pytest exams/mock-exam-02/questions/q05
```
