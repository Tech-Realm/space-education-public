#!/usr/bin/env python3
"""usage: sm2.py --grades 5,4,5,3 [--start 2026-12-04]"""
import argparse, datetime as dt
ap = argparse.ArgumentParser(); ap.add_argument("--grades", required=True); ap.add_argument("--start", default="2026-12-04"); a = ap.parse_args()
ef, n, I, day = 2.5, 0, 0, dt.date.fromisoformat(a.start)
for q in map(int, a.grades.split(",")):
    if q < 3: n, I = 0, 1
    else:
        I = 1 if n == 0 else 6 if n == 1 else round(I * ef); n += 1
    ef = max(1.3, ef + (0.1 - (5 - q) * (0.08 + (5 - q) * 0.02))); day += dt.timedelta(days=I)
    print("grade %d interval %d ef %.2f next %s" % (q, I, ef, day))
