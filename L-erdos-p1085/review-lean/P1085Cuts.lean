import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

/-! Convex path note, §10. In horizontal coordinates the two opposite
graphs live on [p,b] and [a,q]. The middle point (q,E q) is a test
point for D and (p,D p) is a test point for E. -/

namespace P1085Review
open Set

def cutTwice (f : ℝ → ℝ) (u z v y t : ℝ) : Prop :=
  ∃ x ∈ Ioo u z, ∃ x' ∈ Ioo z v,
    f x = y + t * (x-z) ∧ f x' = y + t * (x'-z)

theorem cuts_between_secants {u z v y : ℝ} {f : ℝ → ℝ}
    (huz : u < z) (hzv : z < v) (hf : ContinuousOn f (Icc u v))
    (hy : f z < y) {t : ℝ}
    (hl : (y - f u) / (z-u) < t) (hr : t < (f v - y) / (v-z)) :
    cutTwice f u z v y t := by
  let g (x : ℝ) := f x - (y + t * (x-z))
  have hg : ContinuousOn g (Icc u v) :=
    hf.sub (continuousOn_const.add (continuousOn_const.mul
      (continuousOn_id.sub continuousOn_const)))
  have h1 : 0 < g u := by
    have H := (div_lt_iff₀ (sub_pos.mpr huz)).mp hl
    dsimp [g]
    linarith
  have h2 : g z < 0 := by simpa [g] using hy
  have h3 : 0 < g v := by
    have H := (lt_div_iff₀ (sub_pos.mpr hzv)).mp hr
    dsimp [g]
    linarith
  obtain ⟨x, hx, ex⟩ := intermediate_value_Ioo' huz.le
    (hg.mono (Icc_subset_Icc_right hzv.le)) (show (0 : ℝ) ∈ Ioo (g z) (g u) from ⟨h2,h1⟩)
  obtain ⟨x', hx', ex'⟩ := intermediate_value_Ioo hzv.le
    (hg.mono (Icc_subset_Icc_left huz.le)) (show (0 : ℝ) ∈ Ioo (g z) (g v) from ⟨h2,h3⟩)
  exact ⟨x, hx, x', hx', sub_eq_zero.mp ex, sub_eq_zero.mp ex'⟩

/-- Either there is a meeting or one whole secant interval gives double cuts.
The statement also works for empty slope intervals. -/
theorem overlap_or_cuts {a p q b : ℝ} (hap : a < p) (hpq : p < q) (hqb : q < b)
    {D E : ℝ → ℝ} (hd : ContinuousOn D (Icc p b)) (he : ContinuousOn E (Icc a q)) :
    (∃ x ∈ Icc p q, D x = E x) ∨
    (∀ t ∈ Ioo ((E q - D p)/(q-p)) ((D b - E q)/(b-q)), cutTwice D p q b (E q) t) ∨
    (∀ t ∈ Ioo ((D p - E a)/(p-a)) ((E q - D p)/(q-p)), cutTwice E a p q (D p) t) := by
  by_cases h : D q < E q
  · exact Or.inr (Or.inl fun _ ht => cuts_between_secants hpq hqb hd h ht.1 ht.2)
  by_cases k : E p < D p
  · exact Or.inr (Or.inr fun _ ht => cuts_between_secants hap hpq he k ht.1 ht.2)
  have hc : ContinuousOn (fun x => D x - E x) (Icc p q) :=
    (hd.mono (Icc_subset_Icc_right hqb.le)).sub (he.mono (Icc_subset_Icc_left hap.le))
  obtain ⟨x, hx, ex⟩ := intermediate_value_Icc hpq.le hc
    (show (0 : ℝ) ∈ Icc (D p - E p) (D q - E q) from
      ⟨sub_nonpos.mpr (le_of_not_gt k), sub_nonneg.mpr (le_of_not_gt h)⟩)
  exact Or.inl ⟨x, hx, sub_eq_zero.mp ex⟩

/-- The outer point is below every separating line through the inner
point. In particular this covers a collinear triple on a triangle side. -/
theorem nested_below {a b v z ya yb yv yz t α β γ : ℝ}
    (ha : 0 ≤ α) (hb : 0 ≤ β) (hc : 0 ≤ γ) (pos : 0 < α + β)
    (mass : α + β + γ = 1) (hx : α*a + β*b + γ*v = z)
    (hy : α*ya + β*yb + γ*yv = yz)
    (la : yz + t*(a-z) < ya) (lb : yz + t*(b-z) < yb) :
    yv < yz + t*(v-z) := by
  have zero : α*(ya - (yz + t*(a-z))) + β*(yb - (yz + t*(b-z))) +
      γ*(yv - (yz + t*(v-z))) = 0 := by
    linear_combination hy - t * hx + (t*z-yz) * mass
  have s : 0 < α*(ya - (yz + t*(a-z))) + β*(yb - (yz + t*(b-z))) := by
    rcases ha.eq_or_lt with h|h
    · have hβ : 0 < β := by linarith
      exact add_pos_of_nonneg_of_pos (mul_nonneg ha (sub_pos.mpr la).le)
        (mul_pos hβ (sub_pos.mpr lb))
    · exact add_pos_of_pos_of_nonneg (mul_pos h (sub_pos.mpr la))
        (mul_nonneg hb (sub_pos.mpr lb).le)
  by_contra! h
  linarith [mul_nonneg hc (sub_nonneg.mpr h)]

#print axioms cuts_between_secants
#print axioms overlap_or_cuts
#print axioms nested_below
end P1085Review
