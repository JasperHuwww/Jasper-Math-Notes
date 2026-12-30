import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/- Finite optimization for the seven-prefix bound. d_i is the normalized log
   product in segment i. The analytic sieve estimates are separate. -/
namespace OrbitChain.MultiScale

noncomputable def gain (η S C : ℝ) : ℝ := (24/100) * η * (2-S) - C

theorem seven_prefix (d₁ d₂ d₃ d₄ d₅ d₆ d₇ : ℝ)
    (h₇ : 0 ≤ d₇)
    (budget : d₁ + d₂ + d₃ + d₄ + d₅ + d₆ + d₇ ≤ 1) :
    1/2560 ≤ gain (1/128) (d₁) (d₁/128) ∨
    1/2560 ≤ gain (1/64) (d₁+d₂) (d₁/128+d₂/64) ∨
    1/2560 ≤ gain (1/32) (d₁+d₂+d₃) (d₁/128+d₂/64+d₃/32) ∨
    1/2560 ≤ gain (1/16) (d₁+d₂+d₃+d₄) (d₁/128+d₂/64+d₃/32+d₄/16) ∨
    1/2560 ≤ gain (1/8) (d₁+d₂+d₃+d₄+d₅) (d₁/128+d₂/64+d₃/32+d₄/16+d₅/8) ∨
    1/2560 ≤ gain (1/4) (d₁+d₂+d₃+d₄+d₅+d₆) (d₁/128+d₂/64+d₃/32+d₄/16+d₅/8+d₆/4) ∨
    1/2560 ≤ gain (1/2) (d₁+d₂+d₃+d₄+d₅+d₆+d₇) (d₁/128+d₂/64+d₃/32+d₄/16+d₅/8+d₆/4+d₇/2) := by
  unfold gain
  by_contra! h
  obtain ⟨g₁,g₂,g₃,g₄,g₅,g₆,g₇⟩ := h
  linarith only [h₇,budget,g₁,g₂,g₃,g₄,g₅,g₆,g₇]

#print axioms seven_prefix
end OrbitChain.MultiScale
