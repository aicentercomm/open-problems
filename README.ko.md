# 열린 문제 세 건: 계산 근거와 Lean 4 진술

자기 회피 보행, 골드바흐 분해, 마르코프 수.

> 이 문제들은 AI(Claude)와의 대화로 초안을 만들고, 별도 세션에서 계산과 문헌 검색으로 다시 검토한 것입니다. 수치 근거는 이 저장소의 코드로 재현할 수 있습니다. 문헌 검색은 웹 검색 수준에 그쳤으므로 같은 명제가 이미 알려져 있을 수 있습니다. 선행 문헌이나 반례를 알려 주시면 반영하겠습니다. 게시자: Sihyun Yoon (GitHub: aicentercomm), 2026년 12월.

English: [README.md](README.md)

## 문제

| | 문제 | 종류 | 한 줄 요약 | 근거 |
|---|---|---|---|---|
| A | [자기 회피 보행 수의 단조성](problems/ko/A-saw-monotonicity.md) | 추측 | Z²에서 모든 n ≥ 1에 대해 c_(n+1) ≥ μ·c_n | 공개된 c_n 표의 비율 78개 전부. n ≤ 34와 n = 36은 증명됨 |
| B | [골드바흐 분해의 다항 시간 탐색](problems/ko/B-goldbach-search.md) | 질문 | 분해가 있는 짝수 n의 골드바흐 분해를 log n의 다항식 시간에 찾을 수 있는가 | n ≤ 4·10^9의 모든 짝수에서 최소 소수 p(n) ≤ 1861 |
| C | [마르코프 수의 근접 쌍](problems/ko/C-markov-near-pairs.md) | 추측 | 서로 다른 마르코프 수의 차가 4 이하인 쌍은 {1, 2}, {2, 5}, {1, 5}뿐 | 최댓값 10^2000 이하인 마르코프 세 쌍 3,834,392개 전부 |

각 문제가 닿아 있는 곳:

- **A**가 참이면 Z²에서 c_(n+1)/c_n → μ가 따라 나온다. 이 극한은 증명되지 않았고, 알려진 것은 c_(n+2)/c_n → μ²(Kesten 1963)까지다.
- **B**는 미해결 문제 셋을 잇는다. Granville·van de Lune·te Riele의 추측이 참이면 답은 "존재한다"이고, P = NP여도 그렇다. 답이 "존재한다"이고 2의 거듭제곱마다 골드바흐 분해가 있으면, k비트 소수를 다항 시간에 결정적으로 만들 수 있다.
- **C**는 합동 조건만으로는 증명할 수 없다. 예외인 세 쌍이 합동 조건이 허용하는 차를 모두 실현하기 때문이다. 마르코프 수의 유일성 추측과는 다른 명제다.

문제 B는 기존 추측들을 잇는 질문이며, 그 자체를 새 난제로 내세우지 않는다.

## 저장소 구성

    problems/        문제 진술 세 건(영어), problems/ko/ (한국어)
    paper/           같은 내용을 한 편으로 묶은 글(LaTeX 원본과 PDF)
    lean/            세 문제의 Lean 4 + Mathlib 진술
    code/            수치 근거를 만드는 프로그램
    results/         2026-12-05에 실행한 출력

## 수치 재현

필요한 것: C 컴파일러와 Python 3(표준 라이브러리만 사용).

    gcc -O2 -o saw_enumerate code/saw_enumerate.c
    gcc -O2 -o goldbach_min_prime code/goldbach_min_prime.c -lm

    ./saw_enumerate 25 > results/saw_counts_n25.txt        # 문제 A: n ≤ 25의 c_n 직접 열거
    python3 code/saw_ratios.py --fetch                     # 문제 A: OEIS 표(n ≤ 79)의 비율
    ./goldbach_min_prime 4000000000                        # 문제 B: 짝수 n ≤ 4·10^9의 최소 골드바흐 소수
    python3 code/markov_gaps.py 1000                       # 문제 C: 10^1000까지 정수 그대로 확인
    python3 code/markov_gaps.py 2000 --fingerprint         # 문제 C: 10^2000까지 나머지로 확인

실행 하나는 코어 하나에서 몇 초에서 몇 분 걸린다. 골드바흐 계산은 메모리 약 250 MB, 마르코프 정수 확인은 약 700 MB를 쓴다.

기대 출력은 `results/`에 있다.

| 파일 | 내용 |
|---|---|
| `saw_counts_n25.txt` | c_0, …, c_25. c_25 = 123,481,354,908 |
| `saw_ratios.txt` | 가장 작은 비율 r_77 = 2.649415, 부등식이 증명되는 n의 범위 |
| `goldbach_min_prime_4e9.txt` | p(n)의 기록값. 최댓값 1861(n = 1,847,133,842) |
| `markov_1e300.txt`, `markov_1e1000.txt` | 정수 확인: 겹치는 최댓값 없음, 5 이상에서 간격 5 미만 없음 |
| `markov_1e2000.txt` | 세 쌍 3,834,392개의 나머지 확인: 차가 4 이하인 나머지 쌍 없음 |

## 형식 진술

[`lean/OpenProblems.lean`](lean/OpenProblems.lean)에 세 문제를 Lean 4와 Mathlib으로 적었다. 2026-12-05에 Lean 4 웹 편집기(live.lean-lang.org, "Latest Mathlib", Lean v4.37.0-rc2)에서 오류 없이 컴파일됐다. 진술만 있고 증명은 없다.

이 확인의 한계 두 가지:

- `sawCount n`의 값을 Lean 안에서 계산해 보지 않았다. 정의를 읽어 통상의 정의와 대조했다.
- 다른 Mathlib 판에서는 `Turing.TM2ComputableInPolyTime`의 인자 형태가 다를 수 있다.

## 확인한 것과 확인하지 못한 것

- `problems/`에 적은 수치는 모두 `code/`의 프로그램이나 인용한 문헌에서 나왔다. 실행 기록은 `results/`에 있다.
- 문제 A와 B에 적은 함의에는 짧은 증명이 있고 `paper/`에 적었다. 오류를 찾지 못했다. 동료 심사를 거친 것은 아니다.
- 같은 명제가 이미 있는지는 웹 검색으로 찾았다. 추측 A, 질문 B, 추측 C를 적은 문헌은 찾지 못했다. 전문 문헌을 직접 뒤진 것보다 약한 확인이며, 특히 Madras와 Slade의 자기 회피 보행 책은 확인하지 못했다.
- 추측 A에서 n ≥ 35의 대부분은 μ의 수치 추정값과 비교한 것이라 엄밀하지 않다.
- 추측 C에서 10^1000과 10^2000 사이는 2^61 − 1로 나눈 나머지로 확인했다. 차가 4 이하인 쌍이 있었다면 걸렸을 것이고, 걸린 것은 없다.

## 의견

같은 명제가 실린 문헌, 반례, 코드나 글의 오류를 아시면 이슈로 알려 주세요.

## 인용

[`CITATION.cff`](CITATION.cff) 참고.

## 라이선스

`code/`와 `lean/`의 코드는 MIT License, 글과 논문과 결과 기록은 Creative Commons Attribution 4.0 International (CC BY 4.0)이다. [`LICENSE.md`](LICENSE.md) 참고.
