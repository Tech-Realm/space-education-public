#!/usr/bin/env python3
"""usage: readability.py text.txt"""
import re, sys
t = open(sys.argv[1]).read()
sents = max(1, len(re.findall(r"[.!?]+", t))); words = re.findall(r"[A-Za-z']+", t)
def syl(w):
    w = w.lower(); s = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and not w.endswith(("le", "ee")) and s > 1: s -= 1
    return max(1, s)
S = sum(syl(w) for w in words); W = len(words)
fre = 206.835 - 1.015 * W / sents - 84.6 * S / W; fk = 0.39 * W / sents + 11.8 * S / W - 15.59
print("words %d sentences %d flesch %.1f grade %.1f" % (W, sents, fre, fk))
