import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

/-! Local scalar checks for odd-collisions §§4–5.
The sampling and the graph averaging are separate hand arguments. -/
namespace Ramsey.OddCollisions

/-- A common neighbourhood with density above one half costs mass. -/
theorem mass (s loss μ : ℝ)
    (test : s*(2*s-1)-loss ≤ μ) : s-1/2 ≤ μ+loss := by
  nlinarith [sq_nonneg (2*s-1)]

/-- Bound the signed coefficient after the division by the degree.
Here P is the normalized triple mass after division. -/
theorem leftWeight (d t P err : ℝ)
    (lo : 2*d-1-err ≤ P) (hi : P ≤ d)
    (he : 0 ≤ err) (hd : d ≤ 1) (ht : 0 ≤ t) :
    (d-t)*(2*d-1)-(1-d)*max (t-d) 0 ≤ (d-t)*P+err := by
  rcases le_total d t with h|h
  · rw [max_eq_left (by linarith : 0 ≤ t-d)]
    nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr hi)]
  · rw [max_eq_right (by linarith : t-d ≤ 0)]
    nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr lo),
      mul_nonneg (show 0 ≤ 1-d+t by linarith) he]

/-- The extra loss when the mean is above the threshold. -/
theorem missingWeight (d t h : ℝ) (hd : d ≤ 1) (ht : t ≤ h) :
    (1-d)*max (t-d) 0 ≤ (1-h)*max (h-d) 0 + (h-d)^2 := by
  by_cases hh : h ≤ d
  · rw [max_eq_right (by linarith : t-d ≤ 0),
        max_eq_right (by linarith : h-d ≤ 0)]
    nlinarith [sq_nonneg (h-d)]
  · rw [max_eq_left (by linarith : 0 ≤ h-d)]
    have hl : max (t-d) 0 ≤ h-d := max_le (by linarith) (by linarith)
    nlinarith [mul_nonneg (sub_nonneg.mpr hd) (sub_nonneg.mpr hl)]

/-- v denotes the square root of the variance. -/
theorem polynomial (h v : ℝ)
    (budget : (h-(1/2+3*(1-h)))*(2*h-1)+2*v^2 ≤
        -3*v^2+3*(1-h)*v+(1-h)*v/2+v^2) :
    463*h^2-606*h+175 ≤ 0 := by
  nlinarith [sq_nonneg (16*v-7*(1-h))]

theorem intercalateBound (h β : ℝ)
    (test : 463*h^2-606*h+175 ≤ 0)
    (transfer : β ≤ 1/4 + 3*h/4) :
    β < 909038/1000000 ∧ β < 10/11 := by
  have hc : h < 329519/375000 := by
    by_contra! hbad
    nlinarith [sq_nonneg (375000*h-329519)]
  constructor <;> linarith

#print axioms mass
#print axioms leftWeight
#print axioms missingWeight
#print axioms polynomial
#print axioms intercalateBound

end Ramsey.OddCollisions
