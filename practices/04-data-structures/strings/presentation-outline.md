# Gamma source — Strings

Paste this outline into Gamma. One heading is one slide. Speaker notes are the bullets. Use at most 10 slides.

## Slide 1 — Strings

- Read one character from a string.
- Walk the characters with a loop.
- Build a new string when the task asks for one.

## Slide 2 — Why this subject exists

- A name, a word, and a line of text are strings.
- Later tasks read one character or build new text.
- Lists come later. This subject does not use a list.

## Slide 3 — Character and index

- A character is one letter, digit, space, or symbol.
- An index is the position number.
- The first index is 0.
- A character is not an index.

## Slide 4 — Length

- `len(text)` is how many characters the string has.
- `"code"` has length 4.
- The last index is `len(text) - 1`.
- An empty string has length 0.

## Slide 5 — Read one character

- `word[0]` is the first character.
- `word[len(word) - 1]` is the last character.
- `word[len(word)]` stops with an error.

## Slide 6 — Walk the characters

- `for character in word` visits each character.
- `for index in range(len(word))` visits each index.
- Trace one pass at a time.

## Slide 7 — A new string

- A string cannot be changed in place.
- Start a new string with `""`.
- Add one character with `+`.
- The original string stays as it was.

## Slide 8 — A common mistake

- The last character is read with `word[len(word)]`.
- The program stops with an error.
- The last index is one less than the length.

## Slide 9 — Practice

- Use the nine steps.
- Trace a short word by hand.
- Run pytest on one exercise folder.
- A lesson check is not an official exam.
- Lists come later.
