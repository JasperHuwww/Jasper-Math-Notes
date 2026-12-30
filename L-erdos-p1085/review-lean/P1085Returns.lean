import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local finite double count for returns through a middle support.
The hypotheses on load and on the hitting set are external inputs. -/
namespace P1085Review
open Finset

/-- A fixed outer pair is charged to a transversal. The relation
can count actual supports even when histories have repeated weights. -/
theorem return_transversal {ι κ : Type*}
    (s : Finset ι) (cover : Finset κ)
    (w : ι → ℝ) (touches : ι → κ → Prop)
    [∀ i a, Decidable (touches i a)] (K : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i)
    (hit : ∀ i ∈ s, ∃ a ∈ cover, touches i a)
    (price : ∀ a ∈ cover, (∑ i ∈ s, if touches i a then w i else 0) ≤ K) :
    (∑ i ∈ s, w i) ≤ cover.card * K := by
  calc
    _ ≤ ∑ i ∈ s, ∑ a ∈ cover, if touches i a then w i else 0 := by
      refine sum_le_sum fun i hi => ?_
      obtain ⟨a, ha, hia⟩ := hit i hi
      have h : ∀ b ∈ cover, 0 ≤ (if touches i b then w i else 0) := by
        intro b _
        split
        · exact hw i hi
        · exact le_rfl
      have hx := single_le_sum h ha
      simpa only [ite_eq_left hia] using hx
    _ = ∑ a ∈ cover, ∑ i ∈ s, if touches i a then w i else 0 := sum_comm
    _ ≤ ∑ _a ∈ cover, K := sum_le_sum price
    _ = _ := by rw [sum_const, nsmul_eq_mul]

/-- Comparison with the scale of the original quadrangle count. -/
theorem return_scale (w k R Q N c A B Z : ℝ)
    (hw : 0 < w) (hk : 0 < k) (hA : 0 ≤ A) (hN : 0 ≤ N)
    (hl : c * w^3*k*Q ≤ Z) (hu : Z ≤ A * w*R^3*N)
    (hR : R^3*k ≤ B*w) :
    c * w*k^2*Q ≤ A*B*N := by
  have h := mul_le_mul_of_nonneg_right (le_trans hl hu) hk.le
  have ht := mul_le_mul_of_nonneg_left hR
    (mul_nonneg (mul_nonneg hA hw.le) hN)
  apply le_of_mul_le_mul_left _ (mul_pos hw hw)
  linarith only [h, ht]

#print axioms return_transversal
#print axioms return_scale
end P1085Review
