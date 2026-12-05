# Problem B. Polynomial-time search for Goldbach partitions

## Statement

**Question B.** Is there a deterministic algorithm that, given an even n ≥ 4 in binary, outputs primes p and q with p + q = n whenever such a pair exists, in time polynomial in log n?

The question does not assume the Goldbach conjecture: the algorithm only has to succeed on inputs that have a partition.

## Known connections

Write p(n) for the least prime p such that n − p is prime.

1. **The GLR conjecture implies yes.** Granville, van de Lune and te Riele (1989) conjectured that p(n) = O(log² n · log log n) [1]. Under this bound it suffices to try p = 2, 3, 5, … in turn and test n − p with a polynomial-time primality test.
2. **P = NP implies yes.** Deciding whether an interval [a, b] contains a prime p with n − p prime is in NP, because p is a certificate that can be checked in polynomial time. If P = NP, binary search over [2, n/2] finds p with O(log n) queries. Hence a negative answer to Question B would give P ≠ NP.
3. **Yes implies deterministic prime construction, given Goldbach for powers of two.** If the answer is yes and every power of two 2^k (k ≥ 2) has a Goldbach partition, then on input n = 2^k the larger prime of the output lies in [2^(k−1), 2^k). This constructs a k-bit prime deterministically in time polynomial in k, which is the open problem studied in Polymath4 [2].

## Evidence

- Every even n with 4 ≤ n ≤ 4·10^9 has p(n) ≤ 1861; the maximum is attained at n = 1,847,133,842 (`results/goldbach_min_prime_4e9.txt`).
- In the same range the largest value of p(n)/(ln n)² is 4.3004, at n = 721,013,438 with p = 1789. This ratio grows with the range (it is 3.4109 up to 10^8), so it is not a constant bound.
- According to the literature, p(n) ≤ 9781 for all even n ≤ 4·10^18 [3].

Reproduce with:

    gcc -O2 -o goldbach_min_prime code/goldbach_min_prime.c -lm
    ./goldbach_min_prime 4000000000

## Nature of the question

This is a question linking existing conjectures. It is not presented as a new hard problem in its own right. The only routes to a positive answer that we know of are a number-theoretic result of GLR strength, or P = NP.

## Caveats

We did not find this question in the literature. The search was limited to web search.

## Formal statement

`GoldbachSearchInPolyTime` in [`lean/OpenProblems.lean`](../lean/OpenProblems.lean). The output is the single prime p (q = n − p), and the time bound is polynomial in the length of the binary encoding.

## References

1. V. Shevelev, Binary additive problems: theorems of Landau and Hardy-Littlewood type (Section 3 states the conjecture of Granville, van de Lune and te Riele). https://arxiv.org/abs/0902.1046
2. T. Tao, Proposal: deterministic way to find primes (Polymath4). https://polymathprojects.org/2009/07/27/proposal-deterministic-way-to-find-primes/
3. T. Pandey, An intermediate conjecture between Goldbach and Dubner (Section 7 quotes the verification up to 4·10^18). https://arxiv.org/abs/2608.02381
