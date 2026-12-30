import Mathlib.Data.Int.ModEq
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Module

/-!
Selected finite steps of freiman-information.md, exact-lift-dimension.md and
lift-tensor-ranks.md. This file does not establish a moment bound, the
relative entropy inequality, a lattice volume estimate or an asymptotic result.
-/
namespace P1109.FreimanInformation

/-- If the high slot is at least t, either another slot is large or all
three others exceed the lower threshold. Arguments are absolute values. -/
theorem tail_split (t a b c d : ℝ) (ha : t ≤ a) (hs : a ≤ b + c + d) :
    5*t/12 < b ∨ 5*t/12 < c ∨ 5*t/12 < d ∨
    (t/6 ≤ b ∧ t/6 ≤ c ∧ t/6 ≤ d) := by
  by_cases hb : 5*t/12 < b
  · exact Or.inl hb
  by_cases hc : 5*t/12 < c
  · exact Or.inr (Or.inl hc)
  by_cases hd : 5*t/12 < d
  · exact Or.inr (Or.inr (Or.inl hd))
  exact Or.inr (Or.inr (Or.inr ⟨by linarith, by linarith, by linarith⟩))

/-- The expected contributions of both predictors in one standardized
direction. b is the cross covariance, a is the same-side covariance. -/
theorem predictor_gain (a b δ : ℝ) (eq : 1+a = 2*b) (ha : a ≤ 2*δ-1) :
    2/9 - (δ-1/3)/6 ≤ (-a/3 - 1/18) + (b - (1+a)/4) := by
  linarith

/-- Among four slots, exactly three equal atom values is impossible. -/
theorem slot_count (a b c d x : ℤ) (eq : a+b = c+d) :
    (if a = x then 1 else 0 : ℕ) + (if b = x then 1 else 0) +
    (if c = x then 1 else 0) + (if d = x then 1 else 0) ≤
    2 + 2 * (if a = x ∧ b = x ∧ c = x ∧ d = x then 1 else 0) := by
  split_ifs <;> omega

/-- Actual integer equality for a short four-term equation modulo q. -/
theorem no_wrap (a b c d q : ℤ)
    (ha : 4*a.natAbs < q) (hb : 4*b.natAbs < q)
    (hc : 4*c.natAbs < q) (hd : 4*d.natAbs < q)
    (he : a+b ≡ c+d [ZMOD q]) : a+b = c+d := by
  have hh : c+d-(a+b) = 0 :=
    Int.eq_zero_of_dvd_of_natAbs_lt_natAbs he.dvd (by omega)
  omega

/-- Every input sum equality survives its short affine lift. -/
theorem affine_lift {B : Type*} (X Y : B → ℤ) (q u v : ℤ)
    (h : ∀ i, Y i ≡ u * X i - v [ZMOD q])
    (hs : ∀ i, 4*(Y i).natAbs < q)
    (a b c d : B) (e : X a + X b = X c + X d) :
    Y a + Y b = Y c + Y d := by
  apply no_wrap _ _ _ _ q (hs a) (hs b) (hs c) (hs d)
  have he : u * X a - v + (u * X b - v) = u * X c - v + (u * X d - v) := by
    have hmul := congrArg (fun z : ℤ => u * z) e
    simp only [mul_add] at hmul
    linarith
  apply ((h a).add (h b)).trans
  rw [he]
  exact ((h c).add (h d)).symm

variable {G : Type*} [AddCommGroup G]

/-- Cancel the unit multiplier in the quotient by the span lattice. -/
theorem unit_divisibility (x y : G) (a b m n : ℤ)
    (bez : a*m + b*n = 1) (h : a • x = n • y) :
    ∃ z : G, x = n • z := by
  refine ⟨m • y + b • x, ?_⟩
  calc
    x = (a*m+b*n) • x := by rw [bez, one_smul]
    _ = m • (a • x) + n • (b • x) := by module
    _ = n • (m • y + b • x) := by rw [h]; module

/-- Merge two coprime divisibilities, valid even with torsion. -/
theorem merge_divisibility (x y z : G) (a b m n : ℤ)
    (bez : a*m + b*n = 1) (hm : x = m • y) (hn : x = n • z) :
    ∃ w : G, x = (m*n) • w := by
  refine ⟨a • z + b • y, ?_⟩
  calc
    x = (a*m + b*n) • x := by rw [bez, one_smul]
    _ = (a*m) • x + (b*n) • x := by rw [add_smul]
    _ = (a*m) • (n • z) + (b*n) • (m • y) := by rw [← hn, ← hm]
    _ = (m*n) • (a • z + b • y) := by module

#print axioms tail_split
#print axioms predictor_gain
#print axioms slot_count
#print axioms no_wrap
#print axioms affine_lift
#print axioms unit_divisibility
#print axioms merge_divisibility

end P1109.FreimanInformation
