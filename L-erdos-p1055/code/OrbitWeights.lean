import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Ring

namespace OrbitChain.Aggregate

noncomputable section

def tilt (n : ℕ) : ℝ := (n : ℝ) ^ ((33:ℝ) / 32)
def bonus : ℝ := (8:ℝ) ^ ((1:ℝ) / 32)
def F (p : ℕ) : ℝ := ((p:ℝ)-1)/(tilt p-1)
def value (i j : Bool) : ℝ :=
  1 - (if i then 597/10000 else 0) - (if j then 686/10000 else 0)
def localCost (i j : Bool) : ℝ :=
  1 - 597/10000 * (if i then 1/2 else 3285/10000) -
      686/10000 * (if j then 1/4 else 634/10000)

theorem tilt_pow (n : ℕ) : tilt n ^ 32 = (n:ℝ)^33 := by
  unfold tilt
  rw [← Real.rpow_mul_natCast (by positivity)]
  norm_num

theorem tilt_mul (n m : ℕ) : tilt (n*m) = tilt n * tilt m := by
  unfold tilt
  rw [Nat.cast_mul, Real.mul_rpow (by positivity) (by positivity)]

theorem tilt_pos {n : ℕ} (hn : 0 < n) : 0 < tilt n := by unfold tilt; positivity
theorem tilt_two : 2.04379 ≤ tilt 2 ∧ tilt 2 ≤ 2.04380 := by
  constructor
  · apply le_of_pow_le_pow_left₀ (n := 32) (by decide) (tilt_pos (by decide)).le
    rw [tilt_pow]; norm_num
  · apply le_of_pow_le_pow_left₀ (n := 32) (by decide) (by norm_num)
    rw [tilt_pow]; norm_num

theorem bonus_bound : bonus ≤ 1.0672 := by
  apply le_of_pow_le_pow_left₀ (n := 32) (by decide) (by norm_num)
  unfold bonus
  rw [← Real.rpow_mul_natCast (by positivity)]
  norm_num

theorem F_two : 0 ≤ F 2 ∧ F 2 ≤ 0.95805 := by
  unfold F
  have hh : 0 < tilt 2 - 1 := by linarith [tilt_two.1]
  rw [div_le_iff₀ hh]
  constructor <;> first | exact div_nonneg (by norm_num) hh.le | linarith [tilt_two.1]

theorem F_three : 0 ≤ F 3 ∧ F 3 ≤ 0.95022 := by
  have h : 3.10478 ≤ tilt 3 := by
    apply le_of_pow_le_pow_left₀ (n := 32) (by decide) (tilt_pos (by decide)).le
    rw [tilt_pow]; norm_num
  have hh : 0 < tilt 3 - 1 := by linarith
  unfold F
  rw [div_le_iff₀ hh]
  exact ⟨div_nonneg (by norm_num) hh.le, by linarith⟩

theorem F_five : 0 ≤ F 5 ∧ F 5 ≤ 0.93943 := by
  have h : 5.257905 ≤ tilt 5 := by
    apply le_of_pow_le_pow_left₀ (n := 32) (by decide) (tilt_pos (by decide)).le
    rw [tilt_pow]; norm_num
  have hh : 0 < tilt 5 - 1 := by linarith
  unfold F
  rw [div_le_iff₀ hh]
  exact ⟨div_nonneg (by norm_num) hh.le, by linarith⟩

theorem value_range (i j : Bool) : 0.87 ≤ value i j ∧ value i j ≤ 1 := by
  cases i <;> cases j <;> norm_num [value]

-- This coefficient multiplies the potential after summing all the branches.
theorem contraction (i j : Bool) :
    bonus * F 2 * (if i then F 3 else 1) * (if j then F 5 else 1) *
      localCost i j * 1.00005 ≤ 0.999 * value i j := by
  have hb : 0 ≤ bonus := by unfold bonus; positivity
  have h2 := F_two.1
  have h3 := F_three.1
  have h5 := F_five.1
  have hcost : 0 ≤ localCost i j := by cases i <;> cases j <;> norm_num [localCost]
  have hi : 0 ≤ (if i then F 3 else 1) := by split <;> positivity
  have hj : 0 ≤ (if j then F 5 else 1) := by split <;> positivity
  have hui : (if i then F 3 else 1) ≤ (if i then (0.95022:ℝ) else 1) := by
    split <;> first | exact F_three.2 | exact le_rfl
  have huj : (if j then F 5 else 1) ≤ (if j then (0.93943:ℝ) else 1) := by
    split <;> first | exact F_five.2 | exact le_rfl
  calc
    _ ≤ 1.0672 * 0.95805 * (if i then (0.95022:ℝ) else 1) *
        (if j then (0.93943:ℝ) else 1) * localCost i j * 1.00005 := by
      gcongr <;> first | exact F_two.2 | exact bonus_bound
    _ ≤ _ := by cases i <;> cases j <;> norm_num [localCost, value]

#print axioms contraction
end
end OrbitChain.Aggregate
