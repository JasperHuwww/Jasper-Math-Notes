import Mathlib.Basic.Real.Basic
import Mathlib.Data.Int.ModEq
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Range
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Selected finite steps of the two-digit slicing argument.
The analytic inequalities, limit theorems and PNT are not assumed as axioms
or formalized here.
-/
namespace P1109.TwoDigitSlicing

open Finset

/-- After translating an arc to start at zero, residues in one first
digit are distinguished by the quotient. A unit affine map permutes first
digits, so this counting step applies in the transformed coordinates. -/
theorem short_arc_card (p k : ℕ) (s : Finset ℕ) (hp : 0 < p)
    (bound : ∀ i ∈ s, i < p * k)
    (first : ∀ i ∈ s, ∀ j ∈ s, i % p = j % p) :
    s.card ≤ k := by
  have h : s.card ≤ (range k).card := by
    refine card_le_card_of_injOn (fun i => i / p) ?_ ?_
    · intro i hi
      apply mem_range.mpr
      exact (Nat.div_lt_iff_lt_mul hp).2 (by rw [Nat.mul_comm]; exact bound i hi)
    · intro i hi j hj he
      change i / p = j / p at he
      calc
        i = i % p + p * (i / p) := (Nat.mod_add_div i p).symm
        _ = j % p + p * (j / p) := by rw [he, first i hi j hj]
        _ = j := Nat.mod_add_div j p
  simpa using h

/-- Passing to the second digit is additive if the first digit is fixed. -/
theorem second_digit {p r a b c d : ℤ} (hp : 0 < p)
    (he : (r+p*a)+(r+p*b) = (r+p*c)+(r+p*d)) :
    a+b = c+d := by
  apply mul_left_cancel₀ (ne_of_gt hp)
  linarith

/-- A pointwise bound on failed tests transfers to every new choice
of weights, even when the new weights are supported on a small subset. -/
theorem common_failures {X P : Type*} (s : Finset X) (bad : Finset P)
    (w : X → ℝ) (v : X → P → ℝ) (D c : ℝ)
    (hw : ∀ x ∈ s, 0 ≤ w x) (h1 : ∑ x ∈ s, w x = 1)
    (hx : ∀ x ∈ s, ∑ p ∈ bad, v x p ≤ D)
    (hp : ∀ p ∈ bad, c ≤ ∑ x ∈ s, w x * v x p) :
    bad.card * c ≤ D := by
  calc
    _ = ∑ _p ∈ bad, c := by simp
    _ ≤ ∑ p ∈ bad, ∑ x ∈ s, w x * v x p := sum_le_sum hp
    _ = ∑ x ∈ s, w x * (∑ p ∈ bad, v x p) := by
      rw [sum_comm]
      simp_rw [mul_sum]
    _ ≤ ∑ x ∈ s, w x * D := sum_le_sum fun x h =>
      mul_le_mul_of_nonneg_left (hx x h) (hw x h)
    _ = _ := by rw [← sum_mul, h1, one_mul]

/-- Comparison from the shared support at the initial exponent to a
smaller exponent. The original population size is allowed to be larger. -/
theorem transfer (F G H r b B m s ε : ℝ)
    (hb : b ≤ B) (hs : s ≤ m)
    (test : r + B*m ≤ F) (keep : F - ε ≤ G)
    (slope : G - H ≤ (B-b)*s) :
    r + b*m - ε ≤ H := by
  have h := mul_le_mul_of_nonneg_left hs (sub_nonneg.mpr hb)
  linarith

theorem adaptive_balance (w z : ℝ) :
    let m : ℝ := 8/11
    let γ : ℝ := 11/7
    let b := γ*w - (γ-1)*z
    m*γ*(w-z)+m*z = m*b ∧
    m*γ*(w-z)+2*m*z+2*(b-w) = 2*m*b := by
  dsimp
  constructor <;> ring

/-- The factor 4 from the four possible slots is essential. -/
theorem missing_mass (E J κ r err : ℝ)
    (energy : E + 4*J ≤ κ*(1+r)^3)
    (mixed : κ*r - err ≤ J) :
    E ≤ κ*(1-r) + κ*(3*r^2+r^3) + 4*err := by
  linarith

/-- P may denote the implicit optimized tail function. The parameter
g is log 2 in the common vertex result, log (11/7) in the two-branch one. -/
theorem coefficient (c K P g : ℝ) :
    let gain := 2*c/121*(2*(1+g)-K-c/11)
    11*(-4*c/121)+(8/11)*(c/2) = 0 ∧
    11*(-2*c*P/121-gain) + (-4*c/121)*(c/2) +
      (8/11)*(c*P/4-c*K/4) = -(8/11)*c/2*(1+g) := by
  dsimp
  constructor <;> ring

#print axioms short_arc_card
#print axioms second_digit
#print axioms common_failures
#print axioms transfer
#print axioms adaptive_balance
#print axioms missing_mass
#print axioms coefficient

end P1109.TwoDigitSlicing
