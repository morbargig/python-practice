<div dir="rtl">

# שאלה 7. מעקב אחרי ציון חלון הפוך

זהו חומר תרגול לא רשמי. זה אינו מבחן מה״ט רשמי.

| | |
| --- | --- |
| שאלה | 7 |
| חלק | ב |
| נקודות | 15 |
| מטרות למידה | לעקוב אחרי אינדקס במחרוזת. להסביר תבנית התאמה. לנמק שינוי בתנאי. |
| ידע קודם | מחרוזות, רשימות ומעקב |
| בדיקה | אוטומטית |

הפונקציות הבאות נתונות. אין לשנות אותן.

```python
def window_score(left, right):
    score = 0
    index = 0
    while index < len(left) and index < len(right):
        if left[index] == right[len(right) - 1 - index]:
            score += 1
        index += 1
    return score


def chain_ok(words):
    for index in range(len(words) - 1):
        if window_score(words[index], words[index + 1]) < 2:
            return False
    return True
```

## סעיף א — 8 נקודות

1. עקבו אחרי `window_score("lamp", "metal")`. הציגו בכל סיבוב את `index`, את `score`, ואת שני התווים שהושוו.
2. תנו שתי מחרוזות שונות שהציון שלהן הוא 3.
3. מה מבצעת `window_score` באופן כללי?

## סעיף ב — 7 נקודות

1. עקבו אחרי `chain_ok(["lamp", "metal", "late", "time"])` וכתבו את הערך המוחזר.
2. התנאי משתנה ל-`window_score(words[index], words[index + 1]) != 2`. תנו רשימה של ארבע מילים שעבורה `chain_ok` המעודכנת מחזירה `True`.

בוחרים את תשובות השאלון ב-`answers.json`. משאירים ערך `null` עד שבוחרים.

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
python -m pytest exams/mock-exam-01/questions/q07
```

העמוד באנגלית: [README.md](README.md).

---

הקודם: [שאלה 6. תחנות השכרת אופניים](../q06/README.he.md) · הבא: [שאלה 8. מטריצות בשכבות](../q08/README.he.md)

</div>

## Quiz

### a1

What is the returned value of window_score("lamp", "metal")?

- `A`: 0
- `B`: 1
- `C`: 2
- `D`: 4

Choose exactly one option.

### a2

On the first pass of that call, which two characters are compared?

- `A`: l and l
- `B`: l and m
- `C`: p and l
- `D`: a and a

Choose exactly one option.

### a3

Which pair of different strings has window_score 3?

- `A`: "abc" and "cba"
- `B`: "lamp" and "metal"
- `C`: "ab" and "ba"
- `D`: "code" and "code"

Choose exactly one option.

### a4

What does window_score do in general?

- `A`: It counts positions where left[index] equals the character at the matching reverse index of right.
- `B`: It counts equal characters at the same index.
- `C`: It returns the length of the shorter string.
- `D`: It returns True when the two strings are reverses.

Choose exactly one option.

### b1

What is the returned value of chain_ok(["lamp", "metal", "late", "time"])?

- `A`: True
- `B`: False
- `C`: 2
- `D`: 0

Choose exactly one option.

### b2

The condition changes to window_score(...) != 2. Which list of four words makes the changed chain_ok return True?

- `A`: ["ab", "xx", "cd", "yy"]
- `B`: ["abc", "cba", "abc", "cba"]
- `C`: ["lamp", "metal", "late", "time"]
- `D`: ["aa", "aa", "aa", "aa"]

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
python scripts/run_quiz.py exams/mock-exam-01/questions/q07
```

בחלק מהמחשבים הפקודה היא `python3`.

בוחרים תשובות בחלון.

התשובות נשמרות אוטומטית בקובץ `answers.json`.

אם אי אפשר לפתוח חלון, אותה פקודה משתמשת במסוף.

אין לערוך את `answers.json` ביד.

## בדיקת התשובות

מתיקיית השורש של המאגר:

```bash
python -m pytest exams/mock-exam-01/questions/q07
```
