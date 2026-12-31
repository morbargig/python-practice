<div dir="rtl">

# שאלה 7. מעקב אחרי ציון זוג הפוך

זהו חומר תרגול לא רשמי. זה אינו מבחן מה״ט רשמי.

נתונות הפונקציות `reverse_score` ו-`chain_ok`. אל תשנו אותן.

בוחרים את תשובות השאלון ב-`answers.json`. משאירים ערך `null` עד שבוחרים.


English page: [README.md](README.md)

---

הקודם: [שאלה 6. הקלטות באולפן](../q06/README.he.md) · הבא: [שאלה 8. מטריצות שפה](../q08/README.he.md)

</div>

## Quiz

### a1

What is the returned value of reverse_score("lamp", "palm")?

- `A`: 0
- `B`: 1
- `C`: 2
- `D`: 4

Choose exactly one option.

### a2

On the first pass of that call, which two characters are compared?

- `A`: l and m
- `B`: l and p
- `C`: p and p
- `D`: a and a

Choose exactly one option.

### a3

Which pair of different strings has reverse_score 3?

- `A`: "abc" and "cba"
- `B`: "lamp" and "palm"
- `C`: "ab" and "xx"
- `D`: "code" and "code"

Choose exactly one option.

### a4

What does reverse_score do in general?

- `A`: It counts positions where left[index] equals the character at the matching reverse index of right.
- `B`: It counts equal characters at the same index.
- `C`: It returns True when the strings are equal.
- `D`: It returns the length of right.

Choose exactly one option.

### b1

What is the returned value of chain_ok(["lamp", "palm", "map", "pam"])?

- `A`: True
- `B`: False
- `C`: 1
- `D`: 2

Choose exactly one option.

### b2

The condition changes to reverse_score(...) != 2. Which list of four words makes the changed chain_ok return True?

- `A`: ["ab", "xx", "cd", "yy"]
- `B`: ["abc", "cba", "abc", "cba"]
- `C`: ["lamp", "palm", "map", "pam"]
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
python scripts/run_quiz.py exams/mock-exam-03/questions/q07
```

בחלק מהמחשבים הפקודה היא `python3`.

בוחרים תשובות בחלון.

התשובות נשמרות אוטומטית בקובץ `answers.json`.

אם אי אפשר לפתוח חלון, אותה פקודה משתמשת במסוף.

אין לערוך את `answers.json` ביד.

## בדיקת התשובות

מתיקיית השורש של המאגר:

```bash
python -m pytest exams/mock-exam-03/questions/q07
```
