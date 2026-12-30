import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Selected finite algebra for sharp-slicing-constant.md. No assertion here
about the stability theorem, limiting arguments or optimizer existence.
-/
namespace P1109.SlicingConstant

/-- Adding mass (J/4)^4 outside the support forces a fourth-power gap. -/
theorem exterior_gain (κ J E : ℝ) (hk : κ ≤ 1) (hj : 0 ≤ J) (hu : J ≤ 1)
    (test : E + 4*(J/4)^3*J ≤ κ*(1+(J/4)^4)^3) :
    J^4/32 ≤ κ-E := by
  have ha : 0 ≤ (J/4)^4 := by positivity
  have hb : (J/4)^4 ≤ 1 :=
    pow_le_one₀ (by linarith : 0 ≤ J/4) (by linarith)
  have hc : (1+(J/4)^4)^3 - 1 ≤ 7*(J/4)^4 := by
    have hh : ∀ t : ℝ, 0 ≤ t → t ≤ 1 → (1+t)^3-1 ≤ 7*t := by
      intro t ht ht'
      have h2 : t^2 ≤ t := by nlinarith
      have h3 := mul_le_mul_of_nonneg_right h2 ht
      nlinarith
    exact hh _ ha hb
  have hd : 0 ≤ (1+(J/4)^4)^3 - 1 := by
    have he := mul_nonneg ha ha
    have hf := mul_nonneg he ha
    linarith
  have he := mul_le_mul_of_nonneg_right hk hd
  linarith

/-- Identities from the coefficients of 1/ell and 1/ell^2 after multiplying
the claimed bound by 11 + beta_L. The integrated loss enters on the right. -/
theorem expansion (c K V : ℝ) :
    let gain := 2*c/121*(2-K-c/11)
    11*(-4*c/121)+(8/11)*(c/2) = 0 ∧
    11*(-c*V/121-gain) + (-4*c/121)*(c/2) +
      (8/11)*(c*V/8-c*K/4) = -(8/11)*c/2 := by
  dsimp
  constructor <;> ring

/-- The order b coefficient when inverting the moving local threshold. -/
theorem inverse_shift (c b A : ℝ) :
    (c/2)*(-4*b) + 2*c*(c*A+b) = 2*c^2*A := by
  ring

#print axioms exterior_gain
#print axioms expansion
#print axioms inverse_shift

end P1109.SlicingConstant
