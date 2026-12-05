# Three open problems with computational evidence and Lean 4 statements

Self-avoiding walks, Goldbach partitions, Markov numbers.

> These problems were drafted in conversation with an AI system (Claude) and then re-examined in a separate session by computation and literature search. The numerical evidence can be reproduced with the code in this repository. The literature search was limited to web search, so the statements may already be known. Pointers to prior work or counterexamples are welcome. Posted by Sihyun Yoon (GitHub: aicentercomm), December 2026.

한국어 안내: [README.ko.md](README.ko.md)

## The problems

| | Problem | Kind | In one line | Evidence |
|---|---|---|---|---|
| A | [Monotonicity for self-avoiding walks](problems/A-saw-monotonicity.md) | Conjecture | c_(n+1) ≥ μ·c_n for every n ≥ 1 on Z² | all 78 ratios in the published table of c_n; proved for n ≤ 34 and n = 36 |
| B | [Polynomial-time search for Goldbach partitions](problems/B-goldbach-search.md) | Question | Can a Goldbach partition of n be found in time polynomial in log n whenever one exists? | least prime p(n) ≤ 1861 for every even n ≤ 4·10^9 |
| C | [Near pairs of Markov numbers](problems/C-markov-near-pairs.md) | Conjecture | Distinct Markov numbers differ by at most 4 only in the pairs {1, 2}, {2, 5}, {1, 5} | all 3,834,392 Markov triples with largest entry ≤ 10^2000 |

What each one is connected to:

- **A** implies c_(n+1)/c_n → μ on Z², which is not proved. Only c_(n+2)/c_n → μ² is known (Kesten 1963).
- **B** links three open problems. The conjecture of Granville, van de Lune and te Riele gives a positive answer, and so does P = NP. A positive answer, together with Goldbach for powers of two, gives deterministic construction of k-bit primes in polynomial time.
- **C** cannot be settled by congruences alone, because the three exceptional pairs realise every difference that congruences allow. It is a separate statement from the uniqueness conjecture for Markov numbers.

Problem B is a question that links existing conjectures. It is not presented as a new hard problem in its own right.

## Repository layout

    problems/        the three problem statements (English), problems/ko/ (Korean)
    paper/           the same material as one note (LaTeX source and PDF)
    lean/            Lean 4 + Mathlib statements of the three problems
    code/            programs that produce the numerical evidence
    results/         their output, as run on 2026-12-05

## Reproducing the numbers

Requirements: a C compiler and Python 3 (standard library only).

    gcc -O2 -o saw_enumerate code/saw_enumerate.c
    gcc -O2 -o goldbach_min_prime code/goldbach_min_prime.c -lm

    ./saw_enumerate 25 > results/saw_counts_n25.txt        # Problem A: c_n for n ≤ 25 by direct enumeration
    python3 code/saw_ratios.py --fetch                     # Problem A: ratios from the OEIS table, n ≤ 79
    ./goldbach_min_prime 4000000000                        # Problem B: least Goldbach prime, even n ≤ 4·10^9
    python3 code/markov_gaps.py 1000                       # Problem C: exact check up to 10^1000
    python3 code/markov_gaps.py 2000 --fingerprint         # Problem C: residue check up to 10^2000

Each run takes between a few seconds and a few minutes on one core. The Goldbach run needs about 250 MB of memory and the exact Markov run about 700 MB.

Expected output is in `results/`:

| File | Content |
|---|---|
| `saw_counts_n25.txt` | c_0, …, c_25; c_25 = 123,481,354,908 |
| `saw_ratios.txt` | smallest ratio r_77 = 2.649415; ranges of n where the inequality is proved |
| `goldbach_min_prime_4e9.txt` | record values of p(n); maximum 1861 at n = 1,847,133,842 |
| `markov_1e300.txt`, `markov_1e1000.txt` | exact check: no repeated largest entry, no gap below 5 from 5 on |
| `markov_1e2000.txt` | residue check for 3,834,392 triples: no two residues within 4 |

## Formal statements

[`lean/OpenProblems.lean`](lean/OpenProblems.lean) states the three problems in Lean 4 with Mathlib. The file was checked on 2026-12-05 with the Lean 4 web editor (live.lean-lang.org, "Latest Mathlib", Lean v4.37.0-rc2) and compiled without errors. Only statements are given; nothing is proved.

Two limits of that check:

- The value of `sawCount n` was not computed inside Lean. The definition was compared with the usual one by reading it.
- In other versions of Mathlib the arguments of `Turing.TM2ComputableInPolyTime` may have a different form.

## What was checked, and what was not

- Every number quoted in `problems/` comes from the programs in `code/` or from the cited sources. The logs are in `results/`.
- The implications stated in Problems A and B have short proofs, written out in `paper/`. No error was found in them. They have not been through peer review.
- The search for prior statements of these problems was a web search. No statement of Conjecture A, Question B or Conjecture C was found. That is weaker than a search of the specialist literature; in particular the book by Madras and Slade on self-avoiding walks was not consulted.
- For Conjecture A, the check for most n ≥ 35 compares against a numerical estimate of μ and is not rigorous.
- For Conjecture C, the range 10^1000 to 10^2000 was checked through residues mod 2^61 − 1. A pair at distance at most 4 would have been detected; none was.

## Feedback

If you know a reference where one of these statements already appears, a counterexample, or an error in the code or the text, please open an issue.

## How to cite

See [`CITATION.cff`](CITATION.cff).

## License

Code in `code/` and `lean/`: MIT License. Text, paper and result logs: Creative Commons Attribution 4.0 International (CC BY 4.0). See [`LICENSE.md`](LICENSE.md).
