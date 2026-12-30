import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.Group.Unbundled.Basic

/-!
The forcing direction of aggregate-cover.md §4.
The row X i is the vector of expected conflict totals on the i-th
covering list. Nonnegativity and the diagonal zeros are hypotheses.
No analytic estimate or integer realization is assumed as an axiom.
-/

namespace P1109.Aggregate

variable {ι σ : Type*}

theorem shared_differences_force_cover
    (X : ι → ι → ℝ) (base : ι)
    (hn : ∀ i j, 0 ≤ X i j)
    (hz : ∀ i, X i i = 0)
    (hd : ∀ i j, X i j - X i base = X base j - X base base) :
    ∀ i j, X i j = 0 := by
  have hbase (j : ι) : X base j = 0 := by
    have e := hd j j
    rw [hz j, hz base, sub_zero, zero_sub] at e
    exact le_antisymm (e ▸ neg_nonpos.mpr (hn j base) : X base j ≤ 0) (hn base j)
  intro i j
  have e := hd i j
  have f := hd i i
  rw [hbase j, hz base, sub_zero] at e
  rw [hz i, hbase i, hz base, sub_zero] at f
  exact (sub_eq_zero.mp e).trans (sub_eq_zero.mp f).symm

theorem shared_totals_force_all
    (X : σ → ι → ℝ) (cover : ι → σ)
    (hz : ∀ i, X (cover i) i = 0)
    (hs : ∀ s t i, X s i = X t i) :
    ∀ s i, X s i = 0 := by
  intro s i
  exact (hs s (cover i) i).trans (hz i)

#print axioms shared_differences_force_cover
#print axioms shared_totals_force_all

end P1109.Aggregate

