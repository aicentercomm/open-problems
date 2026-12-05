# Problem A. A monotonicity conjecture for self-avoiding walks

## Statement

Let c_n be the number of n-step self-avoiding walks on the square lattice Z² starting at the origin, and let μ = lim c_n^(1/n) be the connective constant.

**Conjecture A.** c_(n+1) ≥ μ·c_n for every n ≥ 1. Equivalently, c_n/μ^n is non-decreasing in n.

## Known facts

- The limit μ exists and c_n ≥ μ^n [1][2].
- c_(n+1) ≥ c_n (O'Brien) [2].
- c_(n+2)/c_n → μ² (Kesten 1963). The limit c_(n+1)/c_n → μ is not proved on Z² [1][3].
- The exact value of μ is unknown. The numerical estimate is 2.63815853032790, and the rigorous bounds are 2.62002 ≤ μ < 2.662342426 [4].

## Consequence

Conjecture A implies c_(n+1)/c_n → μ. Write r_n = c_(n+1)/c_n. Then r_n·r_(n+1) = c_(n+2)/c_n → μ² and r_(n+1) ≥ μ, so

    μ ≤ r_n ≤ r_n·r_(n+1)/μ → μ.

## Evidence

- In the published table of c_n for n ≤ 79 [5], every ratio c_(n+1)/c_n with 1 ≤ n ≤ 78 is at least 2.6494. This exceeds the numerical estimate of μ by more than 0.011. The smallest ratio is r_77 = 2.649415.
- With the bound μ < 2.662342426 [4] the inequality holds rigorously for n ≤ 34 and n = 36. With the older bound 2.679192495 [6] alone it holds for n ≤ 18 and n = 20, 22.
- The data agree with the predicted asymptotics c_n ~ A·μ^n·n^(11/32) [7]: the quantity n·(r_n/μ − 1) equals 0.3447 at n = 78, and 11/32 = 0.34375.
- Direct enumeration with `code/saw_enumerate.c` reproduces the table for n ≤ 25 (`results/saw_counts_n25.txt`).

Reproduce with:

    python3 code/saw_ratios.py --fetch

## Caveats

- For most n ≥ 35 the check relies on the numerical estimate of μ and is not rigorous.
- We did not find this inequality stated as a conjecture in the literature. The search was limited to web search, and the book by Madras and Slade was not consulted. It may be known to specialists.

## Formal statement

`SAWMonotonicity` in [`lean/OpenProblems.lean`](../lean/OpenProblems.lean).

## References

1. N. Madras, A pattern theorem for lattice clusters. https://arxiv.org/abs/math/9902161
2. R. Bauerschmidt, H. Duminil-Copin, J. Goodman, G. Slade, Lectures on Self-Avoiding Walks. https://arxiv.org/abs/1206.2092
3. G. R. Grimmett, Harry Kesten's work in probability theory. https://arxiv.org/abs/2004.03861
4. O. Couronné, New upper bound for the connective constant for square-lattice self-avoiding walks. https://arxiv.org/abs/2211.16146
5. OEIS A001411, number of n-step self-avoiding walks on the square lattice. https://oeis.org/A001411
6. A. Pönitz and P. Tittmann, Improved upper bounds for self-avoiding walks in Z^d, Electronic Journal of Combinatorics 7 (2000). https://www.combinatorics.org/ojs/index.php/eljc/article/download/v7i1r21/pdf
7. A. J. Guttmann, Self-avoiding walks and polygons: an overview. https://arxiv.org/abs/1212.3448
