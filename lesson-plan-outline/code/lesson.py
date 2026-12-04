#!/usr/bin/env python3
"""usage: lesson.py --topic "Fractions" --minutes 40 --objective "Add fractions with like denominators" [--objective ...]"""
import argparse
ap = argparse.ArgumentParser(); ap.add_argument("--topic", required=True); ap.add_argument("--minutes", type=int, default=40)
ap.add_argument("--objective", action="append", required=True); a = ap.parse_args()
parts = [("Starter / recall", 0.10), ("Direct instruction (I do)", 0.20), ("Guided practice (we do)", 0.25),
         ("Independent practice (you do)", 0.30), ("Check for understanding (exit ticket)", 0.10), ("Plenary", 0.05)]
mins = [max(1, round(a.minutes * f)) for _, f in parts]; mins[3] += a.minutes - sum(mins)
print("# Lesson: %s (%d min)\n\n## Objectives" % (a.topic, a.minutes))
for o in a.objective: print("- Students will be able to %s" % o[0].lower() + o[1:])
print("\n## Plan")
t = 0
for (n, _), m in zip(parts, mins): print("- %02d-%02d min  %s" % (t, t + m, n)); t += m
print("\ntotal %d" % t)
