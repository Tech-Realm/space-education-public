# Score a text's readability (Flesch reading ease and Flesch-Kincaid grade) to match it to a class level

## Goal

Score a text's readability (Flesch reading ease and Flesch-Kincaid grade) to match it to a class level.

## Steps

1. Save the text as plain text.
2. Run readability.py.
3. Rewrite long sentences and long words until the grade matches the class.

## Edge cases

- Formulas are for English; other languages need other formulas.
- Heuristic syllable counts are approximate.

## Don'ts

- Don't optimise only for the score; check meaning still holds.

## Routes (free first)

1. `python-stdlib`: `code/readability.py` (no install).
