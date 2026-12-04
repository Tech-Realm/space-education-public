#!/usr/bin/env python3
"""usage: attendance.py att.csv [--threshold 75] [--late 0.5]"""
import argparse, csv, collections
ap = argparse.ArgumentParser(); ap.add_argument("csv"); ap.add_argument("--threshold", type=float, default=75); ap.add_argument("--late", type=float, default=0.5); a = ap.parse_args()
s = collections.defaultdict(lambda: [0.0, 0])
for r in csv.DictReader(open(a.csv)):
    v = {"P": 1, "L": a.late, "A": 0}[r["status"].strip().upper()]; s[r["student"]][0] += v; s[r["student"]][1] += 1
for k, (p, n) in sorted(s.items()):
    pct = p / n * 100; print("%s %.0f%% (%g/%d)%s" % (k, pct, p, n, "  BELOW" if pct < a.threshold else ""))
