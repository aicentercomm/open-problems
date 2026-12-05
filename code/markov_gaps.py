#!/usr/bin/env python3
"""Markov triples: uniqueness of largest entries and gaps between them.

A Markov triple is a triple of positive integers a <= b <= c with
a^2 + b^2 + c^2 = 3abc.  All non-singular triples (a < b < c) are generated from
(1, 2, 5) by the two moves
    (a, b, c) -> (a, c, 3ac - b)   and   (a, b, c) -> (b, c, 3bc - a).
The two singular triples are (1, 1, 1) and (1, 1, 2).

Usage:
    python3 markov_gaps.py 300                 exact mode, largest entry <= 10^300   (under 1 s)
    python3 markov_gaps.py 1000                exact mode, largest entry <= 10^1000  (10 to 30 s, 700 MB)
    python3 markov_gaps.py 2000 --fingerprint  residues only, largest entry <= 10^2000 (about 2 min)

Exact mode keeps every largest entry, sorts them, and reports duplicates, the
smallest gaps and the residues mod 4 and mod 32.

Fingerprint mode keeps only c mod P with P = 2^61 - 1.  If two largest entries
differ by at most 4 (in particular if they are equal), their residues differ by
at most 4 modulo P.  So "no two residues within 4" proves "no two largest
entries within 4".  A residue coincidence would only be a candidate and would
have to be examined exactly; none occurs in the ranges above.
"""
import sys
import time
from collections import Counter

P = (1 << 61) - 1


def nonsingular_maxima(limit, residues_only=False):
    """Largest entries c <= limit of all non-singular Markov triples (or c mod P)."""
    out = []
    stack = [(1, 2, 5)]
    push, pop, app = stack.append, stack.pop, out.append
    while stack:
        a, b, c = pop()
        if c > limit:
            continue
        app(c % P if residues_only else c)
        push((a, c, 3 * a * c - b))
        push((b, c, 3 * b * c - a))
    return out


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    exponent = int(argv[1])
    fingerprint = "--fingerprint" in argv[2:]
    limit = 10 ** exponent
    t0 = time.time()

    if fingerprint:
        res = sorted(nonsingular_maxima(limit, residues_only=True))
        n = len(res)
        close = [(res[i], res[i + 1]) for i in range(n - 1) if res[i + 1] - res[i] <= 4]
        wrap = n > 1 and res[0] + P - res[-1] <= 4
        print(f"largest entry <= 10^{exponent}: {n} non-singular triples, {n + 2} Markov triples in total")
        print(f"pairs of largest entries whose residues mod 2^61-1 differ by at most 4: {len(close) + int(wrap)}")
        print("=> no repeated largest entry and no gap below 5 among largest entries >= 5"
              if not close and not wrap else "=> candidates found; examine them exactly")
    else:
        cs = sorted(nonsingular_maxima(limit))
        n = len(cs)
        dups = sum(1 for i in range(1, n) if cs[i] == cs[i - 1])
        gaps = sorted((cs[i + 1] - cs[i], cs[i], cs[i + 1]) for i in range(n - 1))
        below5 = sum(1 for g in gaps if g[0] < 5)
        print(f"largest entry <= 10^{exponent}: {n} non-singular triples, {n + 2} Markov triples in total")
        print(f"repeated largest entries: {dups}")
        print(f"gaps below 5 among largest entries >= 5: {below5}")
        print("smallest gaps (gap, c, c'):")
        for g, c1, c2 in gaps[:6]:
            if c2 < 10 ** 12:
                print(f"  {g}  between {c1} and {c2}")
            else:
                print(f"  a gap with {len(str(g))} digits between numbers with {len(str(c1))} digits")
        odd = [c for c in cs if c % 2]
        even = [c for c in cs if c % 2 == 0]
        print(f"odd largest entries: {len(odd)}, residues mod 4: {sorted(Counter(c % 4 for c in odd).items())}")
        print(f"even largest entries: {len(even)}, residues mod 32: {sorted(Counter(c % 32 for c in even).items())}")
    print(f"time: {time.time() - t0:.1f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
