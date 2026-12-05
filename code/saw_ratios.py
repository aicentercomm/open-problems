#!/usr/bin/env python3
"""Ratios c_{n+1}/c_n of square-lattice self-avoiding walk counts (Problem A).

Usage:
    python3 saw_ratios.py b001411.txt     b-file saved from https://oeis.org/A001411/b001411.txt
    python3 saw_ratios.py --fetch         download the b-file from the OEIS first

The b-file lists c_n for 0 <= n <= 79.  The script prints
  - the smallest ratio r_n = c_{n+1}/c_n and its margin over the numerical estimate of mu,
  - the values of n for which r_n >= U for each rigorous upper bound U on mu
    (for those n the inequality c_{n+1} >= mu * c_n is proved),
  - n * (r_n / mu - 1) for selected n, to compare with the predicted exponent 11/32.
If ../results/saw_counts_n25.txt exists (output of saw_enumerate.c), the first
values are compared with it.
"""
import os
import re
import sys
import urllib.request
from fractions import Fraction

MU_ESTIMATE = 2.63815853032790                       # numerical estimate, not rigorous
UPPER_BOUNDS = [
    ("2.679192495 (Ponitz-Tittmann 2000)", Fraction(2679192495, 10 ** 9)),
    ("2.662342426 (Couronne 2022)", Fraction(2662342426, 10 ** 9)),
]
OEIS_URL = "https://oeis.org/A001411/b001411.txt"


def read_pairs(text):
    pairs = {}
    for line in text.splitlines():
        parts = line.split()
        if len(parts) >= 2 and re.fullmatch(r"\d+", parts[0]) and re.fullmatch(r"\d+", parts[1]):
            pairs[int(parts[0])] = int(parts[1])
    return pairs


def runs(ns):
    ns = sorted(ns)
    out, start, prev = [], ns[0], ns[0]
    for x in ns[1:]:
        if x != prev + 1:
            out.append((start, prev))
            start = x
        prev = x
    out.append((start, prev))
    return ", ".join(str(a) if a == b else f"{a}-{b}" for a, b in out)


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    if argv[1] == "--fetch":
        req = urllib.request.Request(OEIS_URL, headers={"User-Agent": "saw_ratios.py"})
        with urllib.request.urlopen(req, timeout=60) as r:
            text = r.read().decode()
    else:
        text = open(argv[1], encoding="utf-8").read()
    c = read_pairs(text)
    nmax = max(c)
    print(f"table: c_n for n = 0..{nmax};  c_{nmax} = {c[nmax]}")

    own = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results", "saw_counts_n25.txt")
    if os.path.exists(own):
        mine = read_pairs(open(own, encoding="utf-8").read())
        same = all(c[n] == v for n, v in mine.items())
        print(f"direct enumeration (n = 0..{max(mine)}) agrees with the table: {same}")

    r = {n: Fraction(c[n + 1], c[n]) for n in range(1, nmax)}
    rmin, nmin = min((v, n) for n, v in r.items())
    print(f"smallest ratio for 1 <= n <= {nmax - 1}: r_{nmin} = {float(rmin):.6f}")
    print(f"margin over the estimate mu = {MU_ESTIMATE}: {float(rmin) - MU_ESTIMATE:.5f}")
    print(f"every ratio exceeds the estimate: {all(float(v) > MU_ESTIMATE for v in r.values())}")
    for name, ub in UPPER_BOUNDS:
        ok = [n for n, v in r.items() if v >= ub]
        print(f"rigorous for mu <= {name}: n = {runs(ok)}")
    print("n * (r_n / mu - 1) for selected n (prediction: tends to 11/32 = 0.34375):")
    for n in (10, 11, 20, 21, 40, 41, 60, 61, nmax - 2, nmax - 1):
        if n in r:
            print(f"  n = {n:2d}   r_n = {float(r[n]):.6f}   {n * (float(r[n]) / MU_ESTIMATE - 1):.4f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
