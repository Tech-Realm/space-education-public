# Schedule flashcard reviews with the SM-2 spaced-repetition algorithm

## Goal

Schedule flashcard reviews with the SM-2 spaced-repetition algorithm.

## Steps

1. After each review, grade recall 0-5.
2. Run sm2.py (or embed the function) to get the next review date.
3. Review due cards daily.

## Edge cases

- Grades below 3 reset the repetition count, not the ease factor.
- Very easy cards grow intervals fast; cap if exams are near.

## Don'ts

- Don't cram all due cards on one day after a break; spread them.

## Routes (free first)

1. `python-stdlib`: `code/sm2.py` (no install).
