import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Data.Finset.Lattice.Union
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Two finite parts of the weighted mask calculation. These do not assert
a spectral gap or a limiting counting theorem.
-/

namespace Ramsey.FourthMask
open Finset

/-- Two possibly adaptive sets cover a support except for the common
part of the two random agreement sets. -/
theorem shared {ι : Type} [DecidableEq ι] (R D E J K : Finset ι)
    (h : R ⊆ D ∪ J) (k : R ⊆ E ∪ K) :
    R ⊆ (D ∪ E) ∪ (J ∩ K) := by
  intro i hi
  rcases mem_union.mp (h hi) with hd | hj
  · exact mem_union.mpr (.inl (mem_union.mpr (.inl hd)))
  rcases mem_union.mp (k hi) with he | hk
  · exact mem_union.mpr (.inl (mem_union.mpr (.inr he)))
  exact mem_union.mpr (.inr (mem_inter.mpr ⟨hj,hk⟩))

/-- The subprobability Cauchy step of fourth-mask (8). -/
theorem capture {ι : Type} (s : Finset ι) (w p : ι → ℝ)
    (pos : ∀ i ∈ s, 0 ≤ w i) (mass : ∑ i ∈ s, w i ≤ 1) :
    (∑ i ∈ s, w i * p i)^2 ≤ ∑ i ∈ s, w i * p i ^ 2 := by
  have hn : ∀ i ∈ s, 0 ≤ w i * p i ^ 2 :=
    fun i hi => mul_nonneg (pos i hi) (sq_nonneg _)
  calc
    _ ≤ (∑ i ∈ s, w i) * ∑ i ∈ s, w i * p i ^ 2 :=
      sum_sq_le_sum_mul_sum_of_sq_le_mul s pos hn (fun i _ => by
        exact le_of_eq (by ring))
    _ ≤ 1 * ∑ i ∈ s, w i * p i ^ 2 :=
      mul_le_mul_of_nonneg_right mass (sum_nonneg hn)
    _ = _ := one_mul _

/-- A support costing over four times the budget must put at least
half its cost in the exceptional intersection. -/
theorem largeSupport (r c j : ℝ) (high : 4*c < r) (cover : r ≤ c+c+j) :
    r < 2*j := by linarith

/-- Aggregate bound in singleton-noise §4. Use zero outside the
admissible incidence pairs of sets. -/
theorem aggregate {ι κ τ : Type} (a : Finset ι) (e : Finset κ)
    (p : Finset τ) (u : ι → κ → ℝ) (x : ι → τ → ℝ) (y : κ → τ → ℝ) :
    (∑ i ∈ a, ∑ j ∈ e, u i j * ∑ k ∈ p, x i k * y j k)^2 ≤
      (∑ i ∈ a, ∑ j ∈ e, (u i j)^2) *
      ((∑ i ∈ a, ∑ k ∈ p, (x i k)^2) * ∑ j ∈ e, ∑ k ∈ p, (y j k)^2) := by
  have row (i : ι) :
      (∑ j ∈ e, u i j * ∑ k ∈ p, x i k * y j k)^2 ≤
        (∑ j ∈ e, (u i j)^2) *
        ((∑ k ∈ p, (x i k)^2) * ∑ j ∈ e, ∑ k ∈ p, (y j k)^2) := by
    refine le_trans (sum_mul_sq_le_sq_mul_sq e (u i)
      (fun j => ∑ k ∈ p, x i k * y j k)) ?_
    apply mul_le_mul_of_nonneg_left _ (sum_nonneg fun j _ => sq_nonneg _)
    rw [mul_sum]
    exact sum_le_sum fun j _ => sum_mul_sq_le_sq_mul_sq p (x i) (y j)
  rw [sum_mul (s := a) (f := fun i => ∑ k ∈ p, (x i k)^2)]
  exact sum_sq_le_sum_mul_sum_of_sq_le_mul a
    (fun i _ => sum_nonneg fun j _ => sq_nonneg _)
    (fun i _ => mul_nonneg (sum_nonneg fun k _ => sq_nonneg _)
      (sum_nonneg fun j _ => sum_nonneg fun k _ => sq_nonneg _))
    (fun i _ => row i)

#print axioms shared
#print axioms capture
#print axioms largeSupport
#print axioms aggregate

end Ramsey.FourthMask

