# Problem C. Near pairs of Markov numbers

## Statement

A Markov triple is a triple of positive integers a ≤ b ≤ c with a² + b² + c² = 3abc. Its largest entry c is a Markov number. The Markov numbers begin 1, 2, 5, 13, 29, 34, 89, …

**Conjecture C.** The only pairs of distinct Markov numbers that differ by at most 4 are {1, 2}, {2, 5} and {1, 5}.

## Background

- The uniqueness conjecture (Frobenius 1913) states that each Markov number is the largest entry of exactly one Markov triple. It is open [1].
- Odd Markov numbers are 1 mod 4 and even Markov numbers are 2 mod 32 [2]. Hence two Markov numbers can differ by less than 5 only if the difference is 1, 3 or 4.
- The three pairs above realise the differences 1, 3 and 4. Congruence conditions alone therefore cannot prove Conjecture C.
- Together with the uniqueness conjecture, Conjecture C says that the largest entries of Markov triples, from 5 on, are pairwise at least 5 apart. The gap 5 occurs between 29 and 34.

Conjecture C and the uniqueness conjecture are separate statements. Conjecture C concerns distinct Markov numbers; the uniqueness conjecture concerns distinct triples with the same largest entry.

## Evidence

- All 3,834,392 Markov triples with largest entry at most 10^2000 were generated. No two triples share a largest entry, and no two largest entries ≥ 5 differ by less than 5 (`results/markov_1e2000.txt`).
- Up to 10^1000 the check was done on exact integers (`results/markov_1e1000.txt`). Up to 10^2000 it was done on residues mod 2^61 − 1: two integers that differ by at most 4 have residues that differ by at most 4, and no such pair of residues occurs.
- The published verification range for the uniqueness conjecture is 10^140 [3].

Reproduce with:

    python3 code/markov_gaps.py 1000
    python3 code/markov_gaps.py 2000 --fingerprint

## Caveats

- The conjecture is an observation from computation. We know of no structural reason for it.
- The threshold 4 is the largest value for which no further pair appears: the gap 5 is realised by 29 and 34.
- We do not know whether Conjecture C can be proved independently of the uniqueness conjecture.
- We did not find it in the literature. The search was limited to web search.

## Formal statement

`MarkovNearPairs` in [`lean/OpenProblems.lean`](../lean/OpenProblems.lean); `MarkovUniqueness` is stated there for reference.

## References

1. L. Bittmann, P. Jouteur, E. Kantarcı Oğuz, M. Molander, E. Yıldırım, A mirror deformation of Markov numbers. https://arxiv.org/abs/2602.14802
2. Y. Zhang, Congruence and uniqueness of certain Markoff numbers. https://arxiv.org/abs/math/0612620
3. T. Tao and B. Yang, Markov's equation is not partition regular. https://arxiv.org/abs/2510.10151
