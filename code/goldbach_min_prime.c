/*
 * goldbach_min_prime.c
 *
 * For every even n with 4 <= n <= N, finds the least prime p(n) such that
 * n - p(n) is also prime (the "minimal Goldbach prime"), and reports
 *   - every n at which p(n) sets a new record (records with p >= 300 are printed),
 *   - the maximum of p(n) and of p(n) / (ln n)^2 at the checkpoints 1e8, 1e9, 2e9, 4e9.
 *
 * Method: odd-only sieve of Eratosthenes up to N, then for each even n try the
 * small primes p = 3, 5, 7, ... in increasing order (n = 4 is handled separately).
 *
 * Build:  gcc -O2 -o goldbach_min_prime goldbach_min_prime.c -lm
 * Run:    ./goldbach_min_prime 100000000      (about 2 s)
 *         ./goldbach_min_prime 4000000000     (about 90 s, 250 MB of memory)
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>

static uint8_t *bits;   /* bit i <-> the odd number 2i+1 ; 1 = composite */
static inline int is_prime_odd(uint64_t m) { return !((bits[(m >> 1) >> 3] >> ((m >> 1) & 7)) & 1); }

int main(int argc, char **argv)
{
    if (argc < 2) { fprintf(stderr, "usage: %s N\n", argv[0]); return 2; }
    uint64_t N = strtoull(argv[1], 0, 10);
    uint64_t nb = (N >> 1) + 1;
    bits = calloc((nb >> 3) + 1, 1);
    if (!bits) { fprintf(stderr, "out of memory\n"); return 1; }
    bits[0] |= 1;                                   /* 1 is not prime */
    for (uint64_t i = 1; (2 * i + 1) * (2 * i + 1) <= N; i++)
        if (!((bits[i >> 3] >> (i & 7)) & 1)) {
            uint64_t p = 2 * i + 1;
            for (uint64_t j = (p * p) >> 1; j < nb; j += p) bits[j >> 3] |= (uint8_t)(1 << (j & 7));
        }

    static uint32_t sp[200000]; int np = 0;         /* odd primes below 2e6 */
    for (uint64_t m = 3; m < 2000000 && m <= N; m += 2) if (is_prime_odd(m)) sp[np++] = (uint32_t)m;

    const uint64_t checkpoints[] = {100000000ULL, 1000000000ULL, 2000000000ULL, 4000000000ULL};
    int cpi = 0;
    uint64_t maxp = 2, argmax = 4, fail = 0, argratio = 4, pratio = 2;
    double maxratio = 2.0 / (log(4.0) * log(4.0));  /* n = 4: p = 2 */

    printf("records of p(n) with p >= 300:\n");
    for (uint64_t n = 6; n <= N; n += 2) {
        uint32_t p = 0;
        for (int k = 0; k < np; k++) {
            uint32_t q = sp[k];
            if (q > n / 2) break;
            if (is_prime_odd(n - q)) { p = q; break; }
        }
        if (!p) { fail++; printf("NO PARTITION FOUND with p < 2e6 for n = %llu\n", (unsigned long long)n); continue; }
        if (p > maxp) { maxp = p; argmax = n; if (p >= 300) printf("  n = %llu  p = %u\n", (unsigned long long)n, p); }
        double r = p / (log((double)n) * log((double)n));
        if (r > maxratio) { maxratio = r; argratio = n; pratio = p; }
        while (cpi < 4 && n == checkpoints[cpi]) {
            printf("up to %llu: max p(n) = %llu at n = %llu ; max p/(ln n)^2 = %.4f at n = %llu (p = %llu) ; even n without partition: %llu\n",
                   (unsigned long long)n, (unsigned long long)maxp, (unsigned long long)argmax, maxratio,
                   (unsigned long long)argratio, (unsigned long long)pratio, (unsigned long long)fail);
            cpi++;
        }
    }
    printf("FINAL N = %llu: max p(n) = %llu at n = %llu ; max p/(ln n)^2 = %.4f at n = %llu (p = %llu) ; even n without partition: %llu\n",
           (unsigned long long)N, (unsigned long long)maxp, (unsigned long long)argmax, maxratio,
           (unsigned long long)argratio, (unsigned long long)pratio, (unsigned long long)fail);
    return 0;
}
