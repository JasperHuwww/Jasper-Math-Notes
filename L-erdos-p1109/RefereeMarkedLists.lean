import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

/-!
Finite algebra in joint-lift-paths.md (7) and §8.1. The ambient state
encodes (J,u_S). The statement applies to events of u_T by choosing the
test multiplier to depend on that sublist only.
-/

namespace P1109.Referee
open Finset

variable {V Ω C : Type*} [Fintype V]

/-- A uniformly marked member has the required seed law. Given the marking
identity, sampling back through the conditional kernel recovers the original
population probabilities even when some seed states have zero mass. -/
theorem marked_mixture
    (M : ℝ) (hM : 0 < M) (member : V → C → ℝ)
    (card : ∀ a, ∑ i, member i a = M)
    (ρ : Ω → V → ℝ) (μ : Ω → C → ℝ) (K : Ω → V → C → ℝ)
    (joint : ∀ w i a, M * (ρ w i * K w i a) = μ w a * member i a)
    (w : Ω) (a : C) :
    ∑ i, ρ w i * K w i a = μ w a := by
  apply mul_left_cancel₀ hM.ne'
  rw [mul_sum]
  simp_rw [joint]
  rw [← mul_sum, card, mul_comm]

/-- Exact overlap identity, including arbitrary real tests of the revealed
state. Only the finite marking hypotheses and normalization of the reverse
kernel are used. -/
theorem list_overlap [Fintype Ω] [Fintype C]
    (M : ℝ) (hM : 0 < M) (member : V → C → ℝ)
    (card : ∀ a, ∑ i, member i a = M)
    (ρ : Ω → V → ℝ) (μ : Ω → C → ℝ) (K : Ω → V → C → ℝ)
    (joint : ∀ w i a, M * (ρ w i * K w i a) = μ w a * member i a)
    (norm : ∀ w i, ∑ a, K w i a = 1)
    (weight test : Ω → ℝ) (i : V) :
    (∑ w, weight w * test w *
       ∑ a, (∑ j, ρ w j * K w j a) * member i a) =
      M * ∑ w, weight w * test w * ρ w i := by
  rw [mul_sum]
  refine sum_congr rfl fun w _ => ?_
  simp_rw [marked_mixture M hM member card ρ μ K joint w, ← joint w i]
  rw [← mul_sum, ← mul_sum, norm]
  ring

#print axioms marked_mixture
#print axioms list_overlap
end P1109.Referee
