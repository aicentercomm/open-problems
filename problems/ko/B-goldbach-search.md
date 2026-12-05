# 문제 B. 골드바흐 분해의 다항 시간 탐색

English: [../B-goldbach-search.md](../B-goldbach-search.md)

## 질문

**질문 B.** 다음 알고리즘이 존재하는가? 이진수로 주어진 짝수 n ≥ 4에 대해, p + q = n인 소수 쌍이 있으면 그런 쌍 하나를 log n의 다항식 시간 안에 결정적으로 출력한다.

이 질문은 골드바흐 추측을 가정하지 않는다. 알고리즘은 분해가 있는 입력에서만 성공하면 된다.

## 알려진 연결

p(n)을 n − p가 소수가 되는 가장 작은 소수 p라 하자.

1. **GLR 추측이 참이면 존재한다.** Granville·van de Lune·te Riele(1989)는 p(n) = O(log² n · log log n)이라고 추측했다 [1]. 이 경우 p = 2, 3, 5, …를 차례로 넣고 n − p의 소수 여부를 다항 시간 판정법으로 확인하면 된다.
2. **P = NP이면 존재한다.** "구간 [a, b] 안에 p와 n − p가 모두 소수인 p가 있는가"는 NP 문제다. p가 다항 시간에 확인되는 증거이기 때문이다. P = NP이면 [2, n/2]에서 이분 탐색을 O(log n)번 하여 p를 찾는다. 따라서 질문 B의 답이 "없다"이면 P ≠ NP다.
3. **존재하고 2의 거듭제곱마다 골드바흐 분해가 있으면, 결정적 소수 생성이 된다.** n = 2^k(k ≥ 2)를 넣으면 출력의 큰 쪽 소수가 2^(k−1) 이상 2^k 미만이다. 그러면 k비트 소수를 k의 다항식 시간에 결정적으로 만들 수 있는데, 이것은 Polymath4가 다룬 미해결 문제다 [2].

## 근거

- 4 ≤ n ≤ 4·10^9의 모든 짝수에서 p(n) ≤ 1861이다. 최댓값은 n = 1,847,133,842에서 나온다(`results/goldbach_min_prime_4e9.txt`).
- 같은 범위에서 p(n)/(ln n)²의 최댓값은 4.3004이고 n = 721,013,438(p = 1789)에서 나온다. 이 비는 범위가 커지면 함께 커지므로(10^8까지는 3.4109) 상수 상계가 아니다.
- 문헌에 따르면 n ≤ 4·10^18의 모든 짝수에서 p(n) ≤ 9781이다 [3].

재현:

    gcc -O2 -o goldbach_min_prime code/goldbach_min_prime.c -lm
    ./goldbach_min_prime 4000000000

## 성격

새 난제라기보다 기존 추측들을 잇는 질문이다. 답이 "존재한다"임을 증명하는 길로 우리가 아는 것은 GLR 추측 수준의 정수론적 결과나 P = NP뿐이다.

## 한계

같은 질문을 다룬 문헌은 찾지 못했다. 검색은 웹 검색 수준이었다.

## 형식 진술

[`lean/OpenProblems.lean`](../../lean/OpenProblems.lean)의 `GoldbachSearchInPolyTime`. 출력은 소수 p 하나이고(q = n − p), 시간 한계는 이진 부호화 길이의 다항식이다.

## 참고 문헌

1. V. Shevelev, Binary additive problems: theorems of Landau and Hardy-Littlewood type (3절에 Granville·van de Lune·te Riele의 추측이 적혀 있다). https://arxiv.org/abs/0902.1046
2. T. Tao, Proposal: deterministic way to find primes (Polymath4). https://polymathprojects.org/2009/07/27/proposal-deterministic-way-to-find-primes/
3. T. Pandey, An intermediate conjecture between Goldbach and Dubner (7절에 4·10^18까지의 검증이 인용되어 있다). https://arxiv.org/abs/2608.02381
