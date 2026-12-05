/*
 * saw_enumerate.c
 *
 * Counts n-step self-avoiding walks on the square lattice Z^2 that start at the
 * origin, for every n up to N, by direct depth-first enumeration.
 *
 * Symmetry reduction (factor 8): the first step is fixed to "east" (x4), and the
 * first step that leaves the east-west line is fixed to "north" (x2). A walk that
 * has not turned yet is a straight line and is counted once.
 *
 * Build:  gcc -O2 -o saw_enumerate saw_enumerate.c
 * Run:    ./saw_enumerate 25        (about 90 s; each extra step costs about 2.7x)
 * Output: one line "n c_n" for n = 0..N.
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

#define W 128                       /* grid width; supports N <= 60 */
static int N;
static unsigned char vis[W * W];
static uint64_t cnt[64];
static const int DIR[4] = {1, W, -1, -W};   /* east, north, west, south */

static void dfs(int pos, int d, int turned)
{
    cnt[d] += turned ? 2 : 1;
    if (d == N) return;
    if (d == N - 1) {               /* last level: count free neighbours */
        uint64_t k = 0;
        if (turned) {
            for (int i = 0; i < 4; i++) if (!vis[pos + DIR[i]]) k += 2;
        } else {
            if (!vis[pos + 1]) k += 1;      /* keeps going east: still straight */
            if (!vis[pos + W]) k += 2;      /* first turn, north (south is the mirror image) */
        }
        cnt[N] += k;
        return;
    }
    for (int i = 0; i < 4; i++) {
        if (!turned && i == 3) continue;    /* first turn is never south */
        int np = pos + DIR[i];
        if (vis[np]) continue;
        vis[np] = 1;
        dfs(np, d + 1, turned || i != 0);
        vis[np] = 0;
    }
}

int main(int argc, char **argv)
{
    if (argc < 2) { fprintf(stderr, "usage: %s N   (1 <= N <= 60)\n", argv[0]); return 2; }
    N = atoi(argv[1]);
    if (N < 1 || N > 60) { fprintf(stderr, "N must be between 1 and 60\n"); return 2; }
    int o = (W / 2) * W + W / 2;
    vis[o] = 1; vis[o + 1] = 1;
    dfs(o + 1, 1, 0);
    printf("0 1\n");
    for (int n = 1; n <= N; n++) printf("%d %llu\n", n, (unsigned long long)(4 * cnt[n]));
    return 0;
}
