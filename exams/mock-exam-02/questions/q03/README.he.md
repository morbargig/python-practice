<div dir="rtl">

# שאלה 3. מעקב אחרי בדיקת גל

זהו חומר תרגול לא רשמי. זה אינו מבחן מה״ט רשמי.

| | |
| --- | --- |
| שאלה | 3 |
| חלק | א |
| נקודות | 12 |
| מטרות למידה | לעקוב אחרי פונקציה לא מוכרת. לזהות את מטרתה. להסביר מקרי קצה. |
| ידע קודם | רשימות, לולאות ומעקב |
| בדיקה | אוטומטית |

הפונקציה הבאה נתונה. אין לשנות אותה.

```python
def is_wave(values):
    n = len(values)
    if n < 3:
        return False
    index = 1
    up = values[1] > values[0]
    while index < n:
        if up:
            if values[index] <= values[index - 1]:
                return False
        else:
            if values[index] >= values[index - 1]:
                return False
        up = not up
        index += 1
    return True
```

## סעיף א — 6 נקודות

נתונה הרשימה `values = [4, 7, 3, 8, 2, 6]`.

1. עקבו בעזרת טבלת מעקב אחרי `is_wave(values)`. הציגו את `n`, את `index`, את `up`, ואת הערך המוחזר.
2. כתבו את הערך המוחזר.
3. האם סדר אחר של אותם מספרים יכול לגרום ל-`is_wave` להחזיר ערך אחר? הסבירו.

## סעיף ב — 3 נקודות

מה מבצעת `is_wave` באופן כללי?

## סעיף ג — 3 נקודות

תלמיד טוען: אם `is_wave` מחזירה `True`, אז הערך הראשון תמיד קטן מהערך האחרון.

קבעו אם הטענה נכונה. הסבירו. תנו דוגמה אם צריך.

## קלט

רשימה של מספרים שלמים.

## פלט

בוחרים את תשובות השאלון ב-`answers.json`. משאירים ערך `null` עד שבוחרים. הבדיקה בודקת את הבחירות.

## הגבלות

- אין לשנות את `is_wave`.
- השאירו את שם הקובץ `answers.json`.

## מקרי קצה

- רשימה קצרה מ-3.
- שני איברים סמוכים שווים.
- רשימה עולה ממש.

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
python -m pytest exams/mock-exam-02/questions/q03
```

העמוד באנגלית: [README.md](README.md).

---

הקודם: [שאלה 2. מספרים חיוביים וזוגות עולים](../q02/README.he.md) · הבא: [שאלה 4. דקות ביקור במרפאה](../q04/README.he.md)

</div>

## Quiz

### a1

The list is values = [4, 7, 3, 8, 2, 6]. What does is_wave(values) return?

- `A`: True
- `B`: False
- `C`: 6
- `D`: None

Choose exactly one option.

### a2

At the start of that call, after the length check, what is up?

- `A`: True, because 7 > 4
- `B`: False, because 7 > 4
- `C`: True, because 4 > 7
- `D`: False, because the list length is 6

Choose exactly one option.

### a3

A different order of the same numbers can make is_wave return a different value.

- `T`: True
- `F`: False

Choose `T` or `F`.

### b

What does is_wave do in general?

- `A`: It returns True when the list has at least 3 values and neighboring comparisons strictly alternate up and down, starting from the first pair.
- `B`: It returns True when the list is sorted.
- `C`: It returns True when every value is greater than the previous value.
- `D`: It returns True when the first value is smaller than the last value.

Choose exactly one option.

### c

A student claims: if is_wave returns True, then the first value is always smaller than the last value. Which statement is correct?

- `A`: The claim is false. [6, 8, 2, 7, 3, 4] returns True, and 6 is not smaller than 4.
- `B`: The claim is true for every True result.
- `C`: The claim is false because is_wave never returns True.
- `D`: The claim is true only for lists of length 3.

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
python scripts/run_quiz.py exams/mock-exam-02/questions/q03
```

בחלק מהמחשבים הפקודה היא `python3`.

בוחרים תשובות בחלון.

התשובות נשמרות אוטומטית בקובץ `answers.json`.

אם אי אפשר לפתוח חלון, אותה פקודה משתמשת במסוף.

אין לערוך את `answers.json` ביד.

## בדיקת התשובות

מתיקיית השורש של המאגר:

```bash
python -m pytest exams/mock-exam-02/questions/q03
```
