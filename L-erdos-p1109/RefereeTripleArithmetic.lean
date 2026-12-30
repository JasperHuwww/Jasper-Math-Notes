import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Data.Int.Basic
import Mathlib.Basic.Real.Basic

/-!
The exceptional numerator in lsplus-triples.md, (7) and (12), and the
linear exponent budget for Theorem III+. This is a local verification
of these steps. It assumes the approximation and box hypotheses.
-/

namespace P1109.Referee

/-- Transferring one congruence from K to a nonzero integer.
Use it twice, once for each positive offset. -/
theorem offset_divisor
    (b B u f q a K M h : ℤ)
    (hu : b^2 * u = 2*f*q*K - a*M)
    (hK : B^2 ∣ K + h) (hM : B^2 ∣ M)
    (hpos : 0 < 2*f*q*h) (hsmall : 2*f*q*h < b^2) :
    B^2 ∣ b^2 * u + 2*f*q*h ∧ b^2 * u + 2*f*q*h ≠ 0 := by
  constructor
  · rw [hu, show 2*f*q*K - a*M + 2*f*q*h = 2*f*q*(K+h)-a*M by ring]
    obtain ⟨k, hk⟩ := hK
    obtain ⟨m, hm⟩ := hM
    exact ⟨2*f*q*k-a*m, by rw [hk,hm]; ring⟩
  · intro hz
    by_cases h : 0 ≤ u
    · have hp := mul_nonneg (sq_nonneg b) h
      linarith
    · have hneg : u ≤ -1 := by omega
      have hb := mul_le_mul_of_nonneg_left hneg (sq_nonneg b)
      linarith

/-- Uniform margins in the limiting polytope, including the delta losses.
The input inequalities are the exact real version of (9) after taking
a subsequential limit of dyadic exponents. -/
theorem exponent_budget (ρ t z v δ : ℝ)
    (hr : ρ < 9/22)
    (hd : δ = (9/22-ρ)/100)
    (ht : 0 ≤ t) (hz : 1-2*ρ+t ≤ z) (hu : z ≤ 3*ρ-1-t+δ)
    (hv : v ≤ 3*z+ρ+2*t-1+5*δ) :
    let x := ρ - t
    let V := 3*z+ρ+2*t-1+5*δ
    V < 6*z-3*t-3*δ-1 ∧ 2*V < x ∧ 3*V+t+δ < 2*z ∧
    2*t+2*δ+z+2*v+max 0 (4*z-2*x+2*v)+x-v < 1-t := by
  dsimp only
  refine ⟨?_, ?_, ?_, ?_⟩
  · linarith
  · linarith
  · linarith
  · rcases le_total 0 (4*z-2*(ρ-t)+2*v) with h | h
    · rw [max_eq_right h]
      linarith
    · rw [max_eq_left h]
      linarith

#print axioms offset_divisor
#print axioms exponent_budget
end P1109.Referee
