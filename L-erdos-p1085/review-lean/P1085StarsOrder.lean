import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local finite checks for the constant-sign star proof. -/
namespace P1085Review
open Finset

/-- The height test on each of the two branches separates the
test depending on the ordinate from the affine test on centers. -/
theorem arc_branch_test (x y u v p q z : ℝ)
    (harc : (x-u)^2+(z-v)^2 = (p-u)^2+(q-v)^2) :
    (v < z → v ≤ y →
      (y ≤ z ↔ (x-p)^2+(y-q)^2 - 2*((x-p)*(u-p)+(y-q)*(v-q)) ≤ 0)) ∧
    (z < v → y ≤ v →
      (y ≤ z ↔ 0 ≤ (x-p)^2+(y-q)^2 - 2*((x-p)*(u-p)+(y-q)*(v-q)))) := by
  have he : (x-p)^2+(y-q)^2 - 2*((x-p)*(u-p)+(y-q)*(v-q)) =
      (y-z)*(y+z-2*v) := by linarith only [harc]
  rw [he]
  constructor
  · intro h g
    have pos : 0 < y+z-2*v := by linarith
    constructor
    · intro hy
      exact mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr hy) pos.le
    · intro hy
      by_contra! h'
      exact (mul_pos (sub_pos.mpr h') pos).not_ge hy
  · intro h g
    have hn : y+z-2*v < 0 := by linarith
    constructor
    · intro hy
      exact mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr hy) hn.le
    · intro hy
      by_contra! h'
      exact (mul_neg_of_pos_of_neg (sub_pos.mpr h') hn).not_ge hy

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

private def flipRow (a : ι) (s : ι → Bool) : ι → Bool :=
  fun i => if i = a then !(s i) else s i

private def flipEquiv (a : ι) : (ι → Bool) ≃ (ι → Bool) where
  toFun := flipRow a
  invFun := flipRow a
  left_inv := by
    intro s
    funext i
    by_cases h : i = a <;> simp [flipRow,h]
  right_inv := by
    intro s
    funext i
    by_cases h : i = a <;> simp [flipRow,h]

private theorem weightedFlip (a : ι) (F : (ι → Bool) → ℝ) :
    (∑ s, F (flipRow a s)) = ∑ s, F s :=
  Equiv.sum_comp (flipEquiv a) F

/-- Put one weight on each ordered pair of distinct rows.
The same colors work simultaneously over all columns. -/
theorem global_row_colors (w : ι → ι → ℝ) (hw : ∀ a, w a a = 0) :
    ∃ s : ι → Bool, (∑ a, ∑ b, w a b) ≤
      4 * ∑ a, ∑ b, if s a = true ∧ s b = false then w a b else 0 := by
  let f (a b : ι) (s : ι → Bool) := if s a = true ∧ s b = false then w a b else 0
  have h (a b : ι) : (∑ _s : ι → Bool, w a b) = 4 * ∑ s, f a b s := by
    by_cases hab : a = b
    · subst b
      simp [f,hw]
    have aux (s : ι → Bool) : w a b =
        f a b s + f a b (flipRow a s) + f a b (flipRow b s) +
        f a b (flipRow a (flipRow b s)) := by
      cases ha : s a <;> cases hb : s b <;>
        simp [f,flipRow,ha,hb,hab,Ne.symm hab]
    have tot := sum_congr (s₁ := univ) rfl (fun s _ => aux s)
    simp only [sum_add_distrib] at tot
    rw [weightedFlip a (f a b), weightedFlip b (f a b),
        weightedFlip b (fun s => f a b (flipRow a s)), weightedFlip a (f a b)] at tot
    linarith only [tot]
  have eq : (∑ _s : ι → Bool, ∑ a, ∑ b, w a b) =
      ∑ s, 4 * ∑ a, ∑ b, f a b s := by
    rw [sum_comm, ← mul_sum, sum_comm (f := fun s a => ∑ b, f a b s), mul_sum]
    refine sum_congr rfl fun a _ => ?_
    rw [sum_comm, sum_comm (f := fun s b => f a b s), mul_sum]
    exact sum_congr rfl fun b _ => h a b
  by_contra! hn
  exact eq.not_gt (sum_lt_sum_of_nonempty univ_nonempty fun s _ => hn s)

#print axioms arc_branch_test
#print axioms global_row_colors
end P1085Review
