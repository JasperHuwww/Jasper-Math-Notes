import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! Local finite steps for sidon-multiplicative-cubes.md §§13–15. -/
namespace P1109.SidonAnchorFibres
open Finset

theorem anchor_square (x a b g D : ℤ)
    (h : (x+a)*(x+b) = D*g^2) :
    (2*x+a+b)^2 = (a-b)^2 + 4*D*g^2 := by
  linear_combination 4*h

theorem equal_gap (S T U V P Q : ℤ)
    (h : P*(S*U-T*V) = Q*(S*V-T*U)) :
    S*(P*U-Q*V) = T*(P*V-Q*U) := by
  linear_combination h

theorem cross_product (P Q U V : ℤ) :
    (P*U-Q*V)*(P*V-Q*U) = (P-Q)^2*U*V - P*Q*(U-V)^2 := by ring

/-- The factor left after eliminating the common parts. -/
theorem complementary_gap (S T U V : ℤ) :
    U*(S*U-T*V) - V*(S*V-T*U) = S*(U^2-V^2) := by ring

theorem dyadic_ratio (P Q : ℤ) (hp : 0 ≤ P) (hq : 0 ≤ Q)
    (hpq : P ≤ 2*Q) (hqp : Q ≤ 2*P) :
    (P-Q)^2 ≤ P*Q := by
  rcases le_total P Q with h|h
  · nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr hqp)]
  · nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr hpq)]

theorem dyadic_allocation (P Q U V S T : ℤ)
    (hp : 0 ≤ P) (hq : 0 ≤ Q) (hu : 0 ≤ U) (hv : 0 ≤ V)
    (hpq : P ≤ 2*Q) (hqp : Q ≤ 2*P)
    (h : S*T ≤ (P*U-Q*V)*(P*V-Q*U)) :
    S*T*U*V ≤ P*Q*(U*V)^2 := by
  rw [cross_product] at h
  have a : S*T ≤ P*Q*U*V :=
    h.trans ((sub_le_self _ (mul_nonneg (mul_nonneg hp hq) (sq_nonneg _))).trans
      (mul_le_mul_of_nonneg_right
        (mul_le_mul_of_nonneg_right (dyadic_ratio P Q hp hq hpq hqp) hu) hv))
  calc
    _ ≤ P*Q*U*V*U*V :=
      mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right a hu) hv
    _ = _ := by ring

theorem coordinate_average (x : ℝ) : 2*x*(1-x) ≤ 1/2 := by
  nlinarith [sq_nonneg (x-1/2)]

/-- Nonnegative spectral weight paired with a real Gram matrix. -/
theorem positive_kernel {ι κ τ : Type*} (I : Finset ι) (K : Finset κ)
    (J : Finset τ) (z : ι → κ → ℝ) (u : ι → τ → ℝ) (w : τ → ℝ)
    (hw : ∀ a ∈ J, 0 ≤ w a) :
    0 ≤ ∑ i ∈ I, ∑ j ∈ I, (∑ k ∈ K, z i k * z j k) *
      (∑ a ∈ J, w a * u i a * u j a) := by
  have hs : ∀ k a, a ∈ J → 0 ≤
      ∑ i ∈ I, ∑ j ∈ I, (z i k * z j k) * (w a * u i a * u j a) := by
    intro k a ha
    have h := mul_nonneg (hw a ha) (sq_nonneg (∑ i ∈ I, z i k * u i a))
    rw [sq, sum_mul_sum, mul_sum] at h
    convert h using 1
    apply sum_congr rfl
    intro i hi
    rw [mul_sum]
    apply sum_congr rfl
    intro j hj
    ring
  have H := sum_nonneg (s := K) (fun k _ => sum_nonneg (hs k))
  simp_rw [sum_mul_sum]
  convert H using 1
  calc
    _ = ∑ i ∈ I, ∑ k ∈ K, ∑ a ∈ J, ∑ j ∈ I,
            z i k * z j k * (w a * u i a * u j a) := by
      apply sum_congr rfl
      intro i hi
      rw [sum_comm]
      apply sum_congr rfl
      intro k hk
      rw [sum_comm]
    _ = _ := by
      rw [sum_comm]
      apply sum_congr rfl
      intro k hk
      rw [sum_comm]

/-- The final parabola estimate, with the two scalar interval bounds as hypotheses. -/
theorem parabola_bound (F d h y : ℝ) (hf : F < 0.37521711)
    (hd : |d| < 0.00002) (hy : y ≤ F + d*h - h^2/2) :
    y < 0.375218 := by
  obtain ⟨hl,hu⟩ := abs_lt.mp hd
  nlinarith [sq_nonneg (h-d), mul_pos (sub_pos.mpr hu) (sub_pos.mpr hl)]

#print axioms anchor_square
#print axioms equal_gap
#print axioms cross_product
#print axioms complementary_gap
#print axioms dyadic_ratio
#print axioms dyadic_allocation
#print axioms coordinate_average
#print axioms positive_kernel
#print axioms parabola_bound
end P1109.SidonAnchorFibres
