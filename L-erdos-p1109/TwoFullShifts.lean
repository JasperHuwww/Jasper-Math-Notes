import Mathlib.Basic.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Finite algebra in prefix-entropy.md and two-full-shifts.md.
The hypotheses stand for entropy identities/inequalities proved in the notes.
There is no formalization of the asymptotic comparison in this file.
-/
namespace P1109.TwoFullShifts

open Finset

/-- Both starts are conditionally iid given h. The last equation
encodes the joint entropy of x,h,k with H(k)=H(h). -/
theorem information (H H4 Hh I1 I2 Ipair Ihk : ℝ)
    (pair : Hh = H+I2-I1)
    (starts : H4 = Hh+2*(H-I2))
    (joint : Ipair = H+2*Hh-Ihk-H4) :
    3*H-H4=I1+I2 ∧ Ipair+4*I1+Ihk=3*(3*H-H4) := by
  constructor <;> linarith

/-- Conditional KL against the unweighted array at exponent 3/4. -/
theorem untilted (h j β penalty d : ℝ)
    (he : d = (3-β)*h + penalty - j) :
    3*h-j = β*h+d-penalty := by linarith

/-- The gap in normalizations gives a one-sided information bound. -/
theorem budget (I1 Ipair Ihk D k c c1 c2 loss err : ℝ)
    (h : Ipair + 4*I1 + Ihk = 3*D)
    (h1 : k*c1-loss ≤ I1) (h2 : k*c2+err-loss ≤ Ipair)
    (hc : 4*c1+c2=3*c) :
    Ihk+err ≤ 3*(D-k*c)+5*loss := by
  have he := congrArg (fun x : ℝ => k*x) hc
  linarith

/-- Rearranging the entropy increments in one band. Only the positive
changes need to be bounded, since the total increment is invariant. -/
theorem band_change {ι : Type*} (s : Finset ι) (w d : ι → ℝ)
    (base width cost : ℝ) (hw : 0 ≤ width)
    (h1 : ∀ i ∈ s, base ≤ w i) (h2 : ∀ i ∈ s, w i ≤ base+width)
    (hz : ∑ i ∈ s, d i = 0)
    (hp : ∑ i ∈ s, max (d i) 0 ≤ cost) :
    ∑ i ∈ s, w i * d i ≤ width * cost := by
  calc
    _ = ∑ i ∈ s, (w i - base) * d i := by
      simp only [sub_mul, sum_sub_distrib, ← mul_sum, hz, mul_zero, sub_zero]
    _ ≤ ∑ i ∈ s, width * max (d i) 0 := by
      apply sum_le_sum
      intro i hi
      have ha := h1 i hi
      have hb := h2 i hi
      exact (mul_le_mul_of_nonneg_left (le_max_left (d i) 0) (sub_nonneg.mpr ha)).trans
        (mul_le_mul_of_nonneg_right (by linarith) (le_max_right (d i) 0))
    _ ≤ width * cost := by
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left hp hw

/-- The centre of the four scaled endpoints in the no-wrap lift. -/
theorem centre (x h k : ℝ) :
    (x+(x+h+k)+(x+h)+(x+k))/4 = x+(h+k)/2 := by ring

#print axioms information
#print axioms untilted
#print axioms budget
#print axioms band_change
#print axioms centre

end P1109.TwoFullShifts
