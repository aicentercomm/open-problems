# 문제 A. 자기 회피 보행 수의 단조성 추측

English: [../A-saw-monotonicity.md](../A-saw-monotonicity.md)

## 명제

c_n을 정사각 격자 Z²에서 원점을 출발하는 n걸음 자기 회피 보행의 수라 하고, μ = lim c_n^(1/n)을 연결 상수라 하자.

**추측 A.** 모든 n ≥ 1에 대해 c_(n+1) ≥ μ·c_n이다. 같은 말로, c_n/μ^n은 n에 대해 감소하지 않는다.

## 알려진 사실

- 극한 μ는 존재하고 c_n ≥ μ^n이다 [1][2].
- c_(n+1) ≥ c_n이다(O'Brien) [2].
- c_(n+2)/c_n → μ²이다(Kesten 1963). c_(n+1)/c_n → μ는 Z²에서 증명되지 않았다 [1][3].
- μ의 정확한 값은 알려져 있지 않다. 수치 추정값은 2.63815853032790이고, 엄밀한 범위는 2.62002 ≤ μ < 2.662342426이다 [4].

## 따름

추측 A가 참이면 c_(n+1)/c_n → μ이다. r_n = c_(n+1)/c_n이라 하면 r_n·r_(n+1) = c_(n+2)/c_n → μ²이고 r_(n+1) ≥ μ이므로

    μ ≤ r_n ≤ r_n·r_(n+1)/μ → μ

이기 때문이다.

## 근거

- 공개된 c_n 표(n ≤ 79) [5]에서 1 ≤ n ≤ 78의 모든 비율 c_(n+1)/c_n이 2.6494 이상이다. μ의 추정값보다 0.011 이상 크다. 가장 작은 비율은 r_77 = 2.649415다.
- 상계 μ < 2.662342426 [4]을 쓰면 n ≤ 34와 n = 36에서 부등식이 엄밀하게 성립한다. 더 오래된 상계 2.679192495 [6]만 쓰면 n ≤ 18과 n = 20, 22다.
- 예측되는 점근식 c_n ~ A·μ^n·n^(11/32) [7]과도 맞는다. n·(r_n/μ − 1)은 n = 78에서 0.3447이고 11/32 = 0.34375다.
- `code/saw_enumerate.c`로 직접 세면 n ≤ 25에서 표와 같은 값이 나온다(`results/saw_counts_n25.txt`).

재현:

    python3 code/saw_ratios.py --fetch

## 한계

- n ≥ 35의 대부분은 μ의 추정값에 기댄 확인이라 엄밀하지 않다.
- 이 부등식을 추측으로 적은 문헌은 찾지 못했다. 검색은 웹 검색 수준이었고 Madras와 Slade의 책은 확인하지 못했다. 전문가에게는 알려진 관찰일 수 있다.

## 형식 진술

[`lean/OpenProblems.lean`](../../lean/OpenProblems.lean)의 `SAWMonotonicity`.

## 참고 문헌

1. N. Madras, A pattern theorem for lattice clusters. https://arxiv.org/abs/math/9902161
2. R. Bauerschmidt, H. Duminil-Copin, J. Goodman, G. Slade, Lectures on Self-Avoiding Walks. https://arxiv.org/abs/1206.2092
3. G. R. Grimmett, Harry Kesten's work in probability theory. https://arxiv.org/abs/2004.03861
4. O. Couronné, New upper bound for the connective constant for square-lattice self-avoiding walks. https://arxiv.org/abs/2211.16146
5. OEIS A001411. https://oeis.org/A001411
6. A. Pönitz, P. Tittmann, Improved upper bounds for self-avoiding walks in Z^d, Electronic Journal of Combinatorics 7 (2000). https://www.combinatorics.org/ojs/index.php/eljc/article/download/v7i1r21/pdf
7. A. J. Guttmann, Self-avoiding walks and polygons: an overview. https://arxiv.org/abs/1212.3448
