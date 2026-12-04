# Summarise attendance per student and flag students below an attendance threshold

## Goal

Summarise attendance per student and flag students below an attendance threshold.

## Steps

1. Export attendance as one row per student per session.
2. Run attendance.py with the school's threshold and late policy.
3. Contact families of flagged students per policy.

## Edge cases

- Excused absences: add an 'E' status and exclude from sessions if policy says so.
- Students who joined mid-term: count only sessions after joining.

## Don'ts

- Don't post attendance lists publicly.

## Routes (free first)

1. `python-stdlib`: `code/attendance.py` (no install).
