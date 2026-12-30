import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Ring

/-! Local verification of the amplification step and several scalar
    consequences in pasch-gaps §2. The group construction and trade
    classification are separate combinatorial arguments. -/
namespace Ramsey.PaschGaps
open Finset

/-- Each different endpoint costs at least m-h, each agreement at least h.
    The input inequalities come from the Hamming triangle inequality. -/
theorem amplify {X : Type} [Fintype X] (coincides : X → Prop)
    [DecidablePred coincides] (cost : X → ℤ)
    (m h : ℤ)
    (size : (Fintype.card X : ℤ) = m)
    (failures : ((univ.filter (fun x => ¬ coincides x)).card : ℤ) = h)
    (equalCase : ∀ x, coincides x → h ≤ cost x)
    (diffCase : ∀ x, ¬ coincides x → m - h ≤ cost x) :
    2*h*(m-h) ≤ ∑ x, cost x := by
  let I : X → ℤ := fun x => if ¬ coincides x then 1 else 0
  have count : (∑ x, I x) = h := by
    unfold I
    rw [← sum_filter]
    simpa using failures
  calc
    2*h*(m-h) = ∑ x, (h + (m-2*h)*I x) := by
      rw [sum_add_distrib, ← mul_sum, count, sum_const, card_univ, nsmul_eq_mul, size]
      ring
    _ ≤ ∑ x, cost x := by
      apply sum_le_sum
      intro x _
      by_cases good : coincides x
      · simpa [I, good] using equalCase x good
      · simp only [I, good, not_false_eq_true, ite_true, mul_one]
        linarith [diffCase x good]

theorem dichotomy (h m : ℤ) (large : 768 ≤ m)
    (bound : 2*h*(m-h) < 68*m) :
    21*h < m ∨ 20*m < 21*h := by
  by_contra! hbad
  have h₁ : 0 ≤ 21*h-m := by linarith
  have h₂ : 0 ≤ 20*m-21*h := by linarith
  nlinarith [mul_nonneg h₁ h₂, mul_nonneg (show 0 ≤ m by omega)
    (show 0 ≤ m-768 by omega)]

theorem counts (m row total : ℤ) (large : 768 ≤ m)
    (hrow : 20*row < 21*64) (hall : 20*total < 21*192) :
    10*row < m ∧ total < 202 ∧ 4*total < 3*m := by omega

theorem volumeBound (t n D : ℤ) (large : 767 ≤ n)
    (size : 6*t < 202) (small : D < 8*n - 136)
    (lower : t*(n-3) - 2*t*(t-1) ≤ D) :
    t ≤ 7 := by
  by_contra! h
  have hx : 0 ≤ t-8 := by omega
  have hy : 0 ≤ n-17-2*t := by omega
  nlinarith [mul_nonneg hx hy]

#print axioms amplify
#print axioms dichotomy
#print axioms counts
#print axioms volumeBound
end Ramsey.PaschGaps
