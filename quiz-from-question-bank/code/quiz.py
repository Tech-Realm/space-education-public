#!/usr/bin/env python3
"""usage: quiz.py bank.json --n 3 --seed 1 [--versions 2]"""
import argparse, json, random
ap = argparse.ArgumentParser(); ap.add_argument("bank"); ap.add_argument("--n", type=int, default=5); ap.add_argument("--seed", type=int, default=1)
ap.add_argument("--versions", type=int, default=1); a = ap.parse_args()
bank = json.load(open(a.bank))
for v in range(a.versions):
    rng = random.Random(a.seed * 1000 + v); qs = rng.sample(bank, a.n); key = []
    print("## Version %d" % (v + 1))
    for i, q in enumerate(qs, 1):
        opts = q["options"][:]; rng.shuffle(opts); print("%d. %s" % (i, q["q"]))
        for j, o in enumerate(opts): print("   %s) %s" % ("ABCD"[j], o))
        key.append("ABCD"[opts.index(q["answer"])])
    print("KEY v%d: %s" % (v + 1, " ".join(key)))
