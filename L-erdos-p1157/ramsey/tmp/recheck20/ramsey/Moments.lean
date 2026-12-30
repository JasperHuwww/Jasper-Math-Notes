import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
Scalar endgame and finite row inequality for four-edge supersaturation.
The surrounding asymptotic and combinatorial hypotheses are specified
in paper.tex. This file does not certify the full hypergraph theorem.
-/

namespace RamseyFour

/-- Two moment bounds and the integer constraint yield an explicit
improvement. Here q = r - 1 and b = 3 - 2/q. -/
theorem endgame {q b μ Δ : ℝ} (hq : 2 ≤ q) (hb : b = 3 - 2 / q)
    (hμ : 0 < μ) (hΔ : 0 ≤ Δ) (hJ : Δ ≤ μ * (b - μ))
    (hR : (5-b)*μ - 6 ≤ (2*q-4)*Δ) :
    μ ≤ b - (q-2) / (q * (3*q^2 - 7*q + 5)) := by
  have hp : 0 < q := by linarith
  have hm : μ ≤ b :=
    sub_nonneg.mp (nonneg_of_mul_nonneg_right (hΔ.trans hJ) hμ)
  have hc : 0 < 5 - b := by
    rw [hb]
    have : 0 < 2 / q := by positivity
    linarith
  have hf : 0 ≤ 2*q-4 := by linarith
  have hbp : 0 < b := hμ.trans_le hm
  have hden : 0 < 5-b + (2*q-4)*b := by positivity
  have hA := mul_le_mul_of_nonneg_right hm (sub_nonneg.mpr hm)
  have hB := mul_le_mul_of_nonneg_left (hJ.trans hA) hf
  have hC : (b-2)*(3-b) ≤ (5-b+(2*q-4)*b)*(b-μ) := by
    linarith only [hR, hB]
  have hid : (b-2)*(3-b)/(5-b+(2*q-4)*b) =
      (q-2)/(q*(3*q^2-7*q+5)) := by
    have hk : 0 < 3*q^2-7*q+5 := by nlinarith [sq_nonneg (q-2)]
    apply (div_eq_div_iff hden.ne' (mul_pos hp hk).ne').mpr
    rw [hb]
    field_simp
    ring
  rw [← hid]
  apply le_sub_comm.mp
  apply (div_le_iff₀ hden).mpr
  rw [mul_comm (b - μ)]
  exact hC

theorem uniformity_five_twelve_colours {μ Δ d : ℝ}
    (hμ : 0 < μ) (hΔ : 0 ≤ Δ)
    (hJ : Δ ≤ μ * (5/2 - μ)) (hR : (5/2)*μ - 6 ≤ 4*Δ)
    (hd : 30*d ≤ μ) :
    d ≤ 31/375 ∧ d < 1/12 := by
  have h := endgame (q:=4) (b:=5/2) (by norm_num) (by norm_num) hμ hΔ hJ
    (by linarith)
  constructor <;> linarith

end RamseyFour
#print axioms RamseyFour.endgame
#print axioms RamseyFour.uniformity_five_twelve_colours
