# Compute weighted final grades and letter grades for a class from assessment scores

## Goal

Compute weighted final grades and letter grades for a class from assessment scores.

## Steps

1. Export scores as percentages, one column per assessment.
2. Set weights from the syllabus.
3. Run grades.py and review borderline students before publishing.

## Edge cases

- Missing scores count as 0 here; mark excused work separately.
- Rounding rules (69.5 -> 70?) must follow the syllabus.

## Don'ts

- Don't share one student's grades with another; use IDs not names in shared files.

## Routes (free first)

1. `python-stdlib`: `code/grades.py` (no install).
