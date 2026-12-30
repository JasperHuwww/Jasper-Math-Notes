import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Finite algebraic checks for the partial parity projection handoff.
    No prime estimates, population extraction or Rolle argument are assumed formalized. -/

namespace P1109.SidonPartialProjections

/-- Two ordered sides. The pairing inside each side is arbitrary. -/
theorem separated_product (x y u v : ℝ)
    (hx : 0 < x) (hy : 0 < y) (hu : x ≤ u) (hv : x ≤ v)
    (hu' : y ≤ u) (hv' : y ≤ v) :
    |x - y| * |u - v| < (x + v) * (y + u) := by
  have up : 0 < u := lt_of_lt_of_le hx hu
  have vp : 0 < v := lt_of_lt_of_le hx hv
  have a : |x - y| < u := abs_lt.mpr ⟨by linarith, by linarith⟩
  have b : |x - y| < v := abs_lt.mpr ⟨by linarith, by linarith⟩
  have c : |x - y| * |u - v| < u*v := by
    rcases le_total u v with h|h
    · exact mul_lt_mul_of_le_of_lt_of_nonneg_of_pos a.le
        (abs_lt.mpr ⟨by linarith, by linarith⟩) (abs_nonneg _) up
    · rw [mul_comm u v]
      exact mul_lt_mul_of_le_of_lt_of_nonneg_of_pos b.le
        (abs_lt.mpr ⟨by linarith, by linarith⟩) (abs_nonneg _) vp
  apply lt_trans c
  rw [mul_comm u v]
  exact mul_lt_mul_of_le_of_lt_of_nonneg_of_pos (by linarith) (by linarith) up.le (by linarith)

/-- Unrestricted interleaving would be false, even with one odd class mod four. -/
theorem interleaving_warning :
    ((101:ℤ)+101)*(1+1) < |(101:ℤ)-1| * |1-101| := by norm_num

theorem consecutive (k : ℤ) : 0 ≤ k*(k-1) := by
  rcases le_or_gt k 0 with h|h
  · exact mul_nonneg_of_nonpos_of_nonpos h (by omega)
  · exact mul_nonneg (by omega) (by omega)

/-- Twice m times one residue contribution is at most twice (m-1) times
    the smaller class size. -/
theorem local_matching (a b m : ℤ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hm : 0 ≤ m) :
    m*(a+b-(a-b)^2)-2*a*b ≤ 2*(m-1)*min a b := by
  rcases le_total a b with h|h
  · rw [min_eq_left h]
    nlinarith [mul_nonneg hm (consecutive (b-a)), consecutive a, mul_nonneg ha (sub_nonneg.mpr h)]
  · rw [min_eq_right h]
    nlinarith [mul_nonneg hm (consecutive (a-b)), consecutive b, mul_nonneg hb (sub_nonneg.mpr h)]

theorem constant_side (m k : ℤ) :
    2*(m-1)*k-m*(m-1)-k*(k-1) ≤ 0 := by
  nlinarith [consecutive (m-k)]

theorem mixed_two_classes (m a b : ℝ) :
    (m-1)*(a*b+(m-a)*(m-b)) -
      m/2*(a*(a-1)+(m-a)*(m-a-1)+b*(b-1)+(m-b)*(m-b-1)) =
    a*(m-a)+b*(m-b)-(m-1)*(a-b)^2 := by ring

theorem mixed_upper (m a b : ℝ) (hm : 1 ≤ m) :
    a*(m-a)+b*(m-b)-(m-1)*(a-b)^2 ≤ m^2/2 := by
  nlinarith [sq_nonneg (a-m/2), sq_nonneg (b-m/2),
    mul_nonneg (sub_nonneg.mpr hm) (sq_nonneg (a-b))]

theorem real_xor (a b : ℤ) (ha : a = 0 ∨ a = 1) (hb : b = 0 ∨ b = 1) :
    (a+b) % 2 = a+b-2*a*b := by
  rcases ha with rfl|rfl <;> rcases hb with rfl|rfl <;> norm_num

/-- Clearing a shared allocation and both unobserved products. -/
theorem partial_elimination (S T U V A B C D : ℤ) :
    U*D*(S*U*A-T*V*B)-V*B*(S*V*C-T*U*D) =
      S*(U^2*A*D-V^2*C*B) := by ring

#print axioms separated_product
#print axioms interleaving_warning
#print axioms consecutive
#print axioms local_matching
#print axioms constant_side
#print axioms mixed_two_classes
#print axioms mixed_upper
#print axioms real_xor
#print axioms partial_elimination
end P1109.SidonPartialProjections
