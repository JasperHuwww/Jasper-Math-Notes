import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local order and weight implications used by projected pairs
and the three-class reverse moment. -/
namespace P1085Review
open Finset

/-- Flip bits in order left i, right i, left j, right j.
Each arm flips iff it contains the second meeting. -/
theorem projected_switch (li ri lj rj : Bool)
    (h : (li.toNat + ri.toNat + lj.toNat + rj.toNat) ≤ 1) :
    (li = false ∧ rj = false) ∨ (li = true ∧ lj = false) ∨
    (ri = false ∧ rj = true) := by
  cases li <;> cases ri <;> cases lj <;> cases rj <;> revert h <;> decide

/-- The height test at b on the longer left-going path.
The lower graph has height y and the upper graph has height Y. -/
theorem projected_exterior (x b p r y Y : ℝ)
    (h : b ≤ p + x) (h' : p ≤ y + x) (hs : 100*x ≤ r)
    (hr : 0 < r) (ht : y+r ≤ Y) (ho : b < y ∨ Y < b) :
    b < y := by
  rcases ho with h₁ | h₂
  · exact h₁
  · linarith

/-- A single actual gap meeting or an endpoint on the inside
of the opposite disk, with horizontal projection already fixed. -/
theorem projected_outside_case (x b p G Gtop r C : ℝ)
    (h : p ≤ b + x) (h' : b ≤ G + x) (hs : 100*x ≤ r)
    (_hr : 0 < r) (ht : G+r ≤ Gtop) (hc : b < C) (hne : G ≠ p) :
    (0 < C-b ∧ p-G < 0) ∨ (G < p ∧ p < Gtop) := by
  rcases lt_or_gt_of_ne hne with h₁ | h₂
  · right
    exact ⟨h₁, by linarith⟩
  · left
    exact ⟨by linarith, by linarith⟩

/-- Two strict comparison signs force one of the opposite pairs.
Use +1 and -1 for the common sign and the middle-row test. -/
theorem reverse_moment_sign (s t : ℝ) (hs : s ≠ 0) (ht : t ≠ 0) :
    s * (-t) < 0 ∨ s * t < 0 := by
  rcases lt_or_gt_of_ne (mul_ne_zero hs ht) with hh | hh
  · exact Or.inr hh
  · left
    rw [mul_neg]
    exact neg_neg_of_pos hh

/-- A diagonal-free local identity for the six-copy expansion.
The two tests of the helper factor by row after b,p,q are fixed. -/
theorem reverse_moment_factorization {ι κ : Type*}
    (A : Finset ι) (C : Finset κ)
    (X : ι → ℝ) (Y : κ → ℝ) (d : ℝ) :
    (∑ a ∈ A, ∑ c ∈ C, d*X a*Y c) =
      d*(∑ a ∈ A, X a)*(∑ c ∈ C, Y c) := by
  simp_rw [← mul_sum, ← sum_mul, ← mul_sum]

/-- Divide the moment cost by the original target weight using
cross multiplication. d is w/g_b and z ranges over the helper products. -/
theorem reverse_moment_payment {ι : Type*}
    (C : Finset ι) (z g W : ι → ℝ) (k d : ℝ)
    (hz : ∀ i ∈ C, 0 ≤ z i)
    (hw : ∀ i ∈ C, 0 < W i)
    (h : ∀ i ∈ C, k*d ≤ g i*W i) :
    k*d * (∑ i ∈ C, z i / W i) ≤ ∑ i ∈ C, g i*z i := by
  rw [mul_sum]
  refine sum_le_sum fun i hi => ?_
  rw [← mul_div_assoc, div_le_iff₀ (hw i hi)]
  calc
    _ ≤ g i * W i * z i := mul_le_mul_of_nonneg_right (h i hi) (hz i hi)
    _ = _ := by ring

end P1085Review
#print axioms P1085Review.projected_switch
#print axioms P1085Review.projected_exterior
#print axioms P1085Review.projected_outside_case
#print axioms P1085Review.reverse_moment_sign
#print axioms P1085Review.reverse_moment_factorization
#print axioms P1085Review.reverse_moment_payment

namespace P1085Review
open Finset

/-- Count saturated partner sites in a fixed position block from
the per-position cap. The sum may omit all nonsaturated sites. -/
theorem crossed_block_saturation {ι κ : Type*}
    (slots : Finset ι) (sites : Finset κ)
    (w : ι → κ → ℝ) (H L : ℝ)
    (hH : ∀ i ∈ slots, ∑ j ∈ sites, w i j ≤ H)
    (hL : ∀ j ∈ sites, L ≤ ∑ i ∈ slots, w i j) :
    (sites.card : ℝ)*L ≤ (slots.card : ℝ)*H := by
  calc
    _ = ∑ _j ∈ sites, L := by rw [sum_const, nsmul_eq_mul]
    _ ≤ ∑ j ∈ sites, ∑ i ∈ slots, w i j := sum_le_sum hL
    _ = ∑ i ∈ slots, ∑ j ∈ sites, w i j := sum_comm
    _ ≤ ∑ _i ∈ slots, H := sum_le_sum hH
    _ = _ := by rw [sum_const, nsmul_eq_mul]

/-- At a maximal clipping with neither loaded position nor listed
site on the remaining records, every such record has full mass. -/
theorem crossed_block_residual {ι : Type*}
    (allRecords allowed : Finset ι) (x cap : ι → ℝ)
    (slot site : ι → Prop) (hsub : allowed ⊆ allRecords)
    (hn : ∀ i ∈ allRecords, 0 ≤ x i)
    (hstop : ∀ i ∈ allRecords, x i < cap i → slot i ∨ site i)
    (hfree : ∀ i ∈ allowed, ¬slot i ∧ ¬site i) :
    ∑ i ∈ allowed, cap i ≤ ∑ i ∈ allRecords, x i := by
  refine le_trans (b := ∑ i ∈ allowed, x i) ?_ ?_
  · refine sum_le_sum fun i hi => le_of_not_gt fun h => ?_
    exact (hstop i (hsub hi) h).elim (hfree i hi).1 (hfree i hi).2
  · exact sum_le_sum_of_subset_of_nonneg hsub (fun i hi _ => hn i hi)

/-- In an interval of a cut cyclic order, a second site inside
the block would witness shortness. -/
theorem signed_block_exclusion {ι : Type*}
    (s V : Finset ι) (w : ι → ℝ) (M : ℝ)
    (h : s ⊆ V) (hn : ∀ i ∈ V, 0 ≤ w i)
    (hv : ∑ i ∈ V, w i ≤ M) :
    ¬ M < ∑ i ∈ s, w i := by
  exact not_lt_of_ge ((sum_le_sum_of_subset_of_nonneg h (fun i hi _ => hn i hi)).trans hv)

end P1085Review
#print axioms P1085Review.crossed_block_saturation
#print axioms P1085Review.crossed_block_residual
#print axioms P1085Review.signed_block_exclusion
