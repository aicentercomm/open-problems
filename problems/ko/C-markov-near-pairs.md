# 문제 C. 마르코프 수의 근접 쌍 추측

English: [../C-markov-near-pairs.md](../C-markov-near-pairs.md)

## 명제

a² + b² + c² = 3abc를 만족하는 양의 정수 a ≤ b ≤ c를 마르코프 세 쌍이라 하고, 그 최댓값 c를 마르코프 수라 한다. 마르코프 수는 1, 2, 5, 13, 29, 34, 89, …로 이어진다.

**추측 C.** 서로 다른 두 마르코프 수의 차가 4 이하인 경우는 {1, 2}, {2, 5}, {1, 5}뿐이다.

## 배경

- 유일성 추측(Frobenius 1913)은 각 마르코프 수가 정확히 한 세 쌍의 최댓값이라는 주장이며 미해결이다 [1].
- 홀수 마르코프 수는 4로 나눈 나머지가 1이고, 짝수 마르코프 수는 32로 나눈 나머지가 2다 [2]. 그래서 두 마르코프 수의 차가 5 미만이 될 수 있는 값은 1, 3, 4뿐이다.
- 위 세 쌍이 실제로 차 1, 3, 4를 가진다. 따라서 합동 조건만으로는 추측 C를 증명할 수 없다.
- 유일성 추측과 추측 C를 합치면 "최댓값이 5 이상인 마르코프 세 쌍들의 최댓값은 서로 5 이상 떨어져 있다"가 된다. 간격 5는 29와 34에서 나온다.

추측 C와 유일성 추측은 서로 다른 명제다. 추측 C는 서로 다른 마르코프 수에 관한 것이고, 유일성 추측은 최댓값이 같은 서로 다른 세 쌍에 관한 것이다.

## 근거

- 최댓값이 10^2000 이하인 마르코프 세 쌍 3,834,392개를 모두 생성했다. 최댓값이 겹치는 세 쌍도, 5 이상인 최댓값끼리 차가 5 미만인 경우도 없다(`results/markov_1e2000.txt`).
- 10^1000까지는 정수 그대로 비교했다(`results/markov_1e1000.txt`). 10^2000까지는 2^61 − 1로 나눈 나머지로 비교했다. 차가 4 이하인 두 정수는 나머지의 차도 4 이하인데, 그런 나머지 쌍이 하나도 없다.
- 문헌에 적힌 유일성 추측의 검증 범위는 10^140이다 [3].

재현:

    python3 code/markov_gaps.py 1000
    python3 code/markov_gaps.py 2000 --fingerprint

## 한계

- 이 추측은 계산에서 나온 관찰이며 구조적 이유는 알지 못한다.
- 기준값 4는 다른 쌍이 나오지 않는 가장 큰 값이다. 간격 5는 29와 34에서 나온다.
- 유일성 추측과 무관하게 따로 증명할 수 있는지 알지 못한다.
- 같은 추측을 적은 문헌은 찾지 못했다. 검색은 웹 검색 수준이었다.

## 형식 진술

[`lean/OpenProblems.lean`](../../lean/OpenProblems.lean)의 `MarkovNearPairs`. 참고용으로 `MarkovUniqueness`도 같은 파일에 있다.

## 참고 문헌

1. L. Bittmann, P. Jouteur, E. Kantarcı Oğuz, M. Molander, E. Yıldırım, A mirror deformation of Markov numbers. https://arxiv.org/abs/2602.14802
2. Y. Zhang, Congruence and uniqueness of certain Markoff numbers. https://arxiv.org/abs/math/0612620
3. T. Tao, B. Yang, Markov's equation is not partition regular. https://arxiv.org/abs/2510.10151
