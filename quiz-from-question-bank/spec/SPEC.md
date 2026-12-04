# Generate randomised, reproducible quiz versions and answer keys from a question bank

## Goal

Generate randomised, reproducible quiz versions and answer keys from a question bank.

## Steps

1. Keep the question bank as JSON with the correct answer text.
2. Run quiz.py with a seed per class/section; store the seed.
3. Print versions; mark with the KEY line.

## Edge cases

- Options like 'All of the above' must not be shuffled; keep them out of shuffled banks.
- Bank smaller than --n errors out.

## Don'ts

- Don't publish the bank or keys where students can find them.

## Routes (free first)

1. `python-stdlib`: `code/quiz.py` (no install).
