#!/usr/bin/env python3
"""usage: grades.py scores.csv weights.json   (weights: {"quiz": 0.2, "midterm": 0.3, "final": 0.5}; scores in %)"""
import csv, json, sys
W = json.load(open(sys.argv[2])); assert abs(sum(W.values()) - 1) < 1e-6, "weights must sum to 1"
B = [(90, "A"), (80, "B"), (70, "C"), (60, "D"), (0, "F")]
for r in csv.DictReader(open(sys.argv[1])):
    s = sum(float(r[k] or 0) * w for k, w in W.items()); print("%s %.1f %s" % (r["student"], s, next(l for c, l in B if s >= c)))
