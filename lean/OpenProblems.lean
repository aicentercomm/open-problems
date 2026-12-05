/-
Formal statements of the three problems in this repository (Lean 4 + Mathlib).

Checked on 2026-12-05 with the Lean 4 web editor (live.lean-lang.org,
"Latest Mathlib", Lean v4.37.0-rc2): the file compiles without errors.
Only statements are given; nothing is proved here.
-/
import Mathlib

open Filter Topology

/-! ## Problem A. Self-avoiding walks on Z^2: monotonicity of c_n / mu^n -/

/-- An n-step self-avoiding walk from the origin: an injective nearest-neighbour path
with n + 1 vertices. -/
def IsSAW (n : ℕ) (w : Fin (n + 1) → ℤ × ℤ) : Prop :=
  w 0 = (0, 0) ∧ Function.Injective w ∧
  ∀ i : Fin n, |(w i.succ).1 - (w i.castSucc).1| + |(w i.succ).2 - (w i.castSucc).2| = 1

/-- c_n: the number of n-step self-avoiding walks from the origin. -/
noncomputable def sawCount (n : ℕ) : ℕ :=
  {w : Fin (n + 1) → ℤ × ℤ | IsSAW n w}.ncard

/-- Conjecture A: c_{n+1} >= mu * c_n for all n >= 1, where mu = lim c_n^(1/n). -/
def SAWMonotonicity : Prop :=
  ∃ μ : ℝ, Tendsto (fun n : ℕ => (sawCount n : ℝ) ^ ((1 : ℝ) / (n : ℝ))) atTop (𝓝 μ) ∧
    ∀ n : ℕ, 1 ≤ n → μ * (sawCount n : ℝ) ≤ (sawCount (n + 1) : ℝ)

/-! ## Problem B. Polynomial-time search for Goldbach partitions -/

/-- Question B: some deterministic polynomial-time Turing machine outputs, for every even
n >= 4 that has a Goldbach partition, a prime p = f n with n - p prime.
Inputs and outputs are encoded in binary, so the time bound is polynomial in log n. -/
def GoldbachSearchInPolyTime : Prop :=
  ∃ f : ℕ → ℕ,
    Nonempty (Turing.TM2ComputableInPolyTime
      Computability.encodeNat Computability.encodeNat f) ∧
    ∀ n : ℕ, 4 ≤ n → Even n → (∃ p q : ℕ, p.Prime ∧ q.Prime ∧ p + q = n) →
      (f n).Prime ∧ (n - f n).Prime

/-! ## Problem C. Near pairs of Markov numbers -/

def MarkovTriple (a b c : ℕ) : Prop :=
  0 < a ∧ a ≤ b ∧ b ≤ c ∧ a ^ 2 + b ^ 2 + c ^ 2 = 3 * a * b * c

/-- m is a Markov number: the largest entry of some Markov triple. -/
def IsMarkovNumber (m : ℕ) : Prop := ∃ a b : ℕ, MarkovTriple a b m

/-- Frobenius' uniqueness conjecture (1913), stated for reference. -/
def MarkovUniqueness : Prop :=
  ∀ a b a' b' c : ℕ, MarkovTriple a b c → MarkovTriple a' b' c → a = a' ∧ b = b'

/-- Conjecture C: the only pairs of distinct Markov numbers at distance <= 4 are
{1, 2}, {2, 5}, {1, 5}. -/
def MarkovNearPairs : Prop :=
  ∀ m m' : ℕ, IsMarkovNumber m → IsMarkovNumber m' → m < m' → m' ≤ m + 4 →
    (m = 1 ∧ m' = 2) ∨ (m = 2 ∧ m' = 5) ∨ (m = 1 ∧ m' = 5)

/-! Sanity checks -/
example : MarkovTriple 1 2 5 := by unfold MarkovTriple; norm_num
example : IsMarkovNumber 5 := ⟨1, 2, by unfold MarkovTriple; norm_num⟩
example : IsMarkovNumber 1 := ⟨1, 1, by unfold MarkovTriple; norm_num⟩
example : IsMarkovNumber 2 := ⟨1, 1, by unfold MarkovTriple; norm_num⟩
