import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.IntervalCases

/-! Algebraic checks for the fan bound. Incidence counts, the forest
property and the search coverage are combinatorial inputs. -/
namespace RamseyFans

/-- Count branching vertices in all projected forests by their possible centres. -/
theorem sumBranches {α β : Type*} (blocks : Finset α) (pts : Finset β)
    (c : α → ℤ) (d b : β → ℤ) (A L m p : ℤ)
    (hm : (blocks.card : ℤ) = m) (hp : (pts.card : ℤ) = p+3)
    (mc : ∀ i ∈ blocks, (1:ℤ) ≤ c i)
    (db : ∀ z ∈ pts, b z ≤ d z - 2)
    (inc : ∑ z ∈ pts, d z = 2*m+p)
    (forest : 3*L - 2*A = (∑ z ∈ pts, b z) - ∑ i ∈ blocks, c i) :
    3*L - 2*A ≤ m-p-6 := by
  have hc := Finset.sum_le_sum mc
  have hb := Finset.sum_le_sum db
  simp only [Finset.sum_const, nsmul_eq_mul, hm, mul_one] at hc
  simp only [Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul, hp, inc] at hb
  linarith

/-- Nonnegative excess forces at least nine triples. -/
theorem atLeastNine (m p E : ℤ) (hp : 0 ≤ p) (he : 0 ≤ E)
    (bound : E ≤ m-p-6) (pairs : 2*(m+2*p) ≤ (p+3)*(p+2)) :
    9 ≤ m := by
  by_contra! h
  have hu : p ≤ 2 := by omega
  interval_cases p <;> norm_num at * <;> omega

/-- Two families with positive excess in the exceptional overlap case. -/
theorem doubleUse (k m n p q E F : ℤ) (hk : k ≤ 15)
    (hm : m < k) (hn : n < k) (he : 1 ≤ E) (hf : 1 ≤ F)
    (hp : E ≤ m-p-6) (hq : F ≤ n-q-6) (tooLarge : k < p+q+2) :
    k = 15 ∧ m = 14 ∧ n = 14 ∧ p = 7 ∧ q = 7 ∧ E = 1 ∧ F = 1 := by
  omega

/-- Eliminate m between the two independent upper bounds for 3L. -/
theorem allUniformities (r m A L i : ℤ)
    (hr : 3 ≤ r) (hi : 3 ≤ i)
    (triangles : L ≤ A-m+1)
    (fan : 2*(3*L-2*A) ≤ (r-1)*(2*m-3-i)-2*m) :
    (r+1)*L ≤ r*A - (2*r-1) := by
  have h := mul_le_mul_of_nonneg_left triangles (show 0 ≤ r-2 by omega)
  have h' := mul_le_mul_of_nonneg_left hi (show 0 ≤ r-1 by omega)
  linarith only [fan,h,h']

end RamseyFans

#print axioms RamseyFans.sumBranches
#print axioms RamseyFans.atLeastNine
#print axioms RamseyFans.doubleUse
#print axioms RamseyFans.allUniformities
