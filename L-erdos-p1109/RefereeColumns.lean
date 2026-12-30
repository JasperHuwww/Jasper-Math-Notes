import Mathlib.Basic.Real.Basic
import Mathlib.Analysis.Convex.Combination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
Independent kernel check of the column budget algebra in
lsplus-orientations.md, §5. Delete pinned and inactive deterministic coordinates
from a convex slice before applying either lemma. A dummy zero-hit component
with the remaining mass (if any) models slack. The lemmas are conditional on
the smaller boxes and a dominating overlap count, not on feasibility of the
desired normalized columns. They do not prove the Gram or arithmetic steps.
-/
namespace P1109.Referee
open Finset
variable {V T I : Type*}

def Box (P : Set ((V → ℝ) × (T → ℝ))) (z : T → ℝ) (u : V → ℝ) : Prop :=
  ∀ y : V → ℝ, (∀ j, 0 ≤ y j) → (∀ j, y j ≤ u j) → (y, z) ∈ P

/-- Each component i has cost d(i) and maximum coordinate hits(i,j)/d(i).
    The weighted sum pays once per hit, even for overlapping supports. -/
theorem selected {P : Set ((V → ℝ) × (T → ℝ))} (hc : Convex ℝ P)
    (z : T → ℝ) (s : Finset I) (d : I → ℝ) (hits : I → V → ℝ)
    (D : ℝ) (Z : V → ℝ) (hD : 0 < D) (hd : ∀ i ∈ s, 0 < d i)
    (hmass : ∑ i ∈ s, d i = D) (hh : ∀ i ∈ s, ∀ j, 0 ≤ hits i j)
    (hcover : ∀ j, Z j ≤ ∑ i ∈ s, hits i j)
    (hbox : ∀ i ∈ s, Box P z (fun j => hits i j / d i)) :
    Box P z (fun j => Z j / D) := by
  intro y hy hu
  let a (j : V) := ∑ i ∈ s, hits i j
  let c (j : V) := y j * D / a j
  have ha (j : V) : y j * D ≤ a j :=
    ((le_div_iff₀ hD).mp (hu j)).trans (hcover j)
  have han (j : V) : 0 ≤ a j := (mul_nonneg (hy j) hD.le).trans (ha j)
  have hc0 (j : V) : 0 ≤ c j := div_nonneg (mul_nonneg (hy j) hD.le) (han j)
  have hc1 (j : V) : c j ≤ 1 := by
    rcases (han j).eq_or_lt with he|hl
    · simp [c, ← he]
    · exact (div_le_iff₀ hl).mpr (by simpa using ha j)
  have hca (j : V) : c j * a j = y j * D := by
    rcases (han j).eq_or_lt with he|hl
    · rw [← he, mul_zero]
      exact le_antisymm (mul_nonneg (hy j) hD.le) ((ha j).trans he.ge)
    · exact div_mul_cancel₀ _ hl.ne'
  let w (i : I) := d i / D
  let p (i : I) : (V → ℝ) × (T → ℝ) := (fun j => c j * (hits i j / d i), z)
  have hw (i : I) (hi : i ∈ s) : 0 ≤ w i := div_nonneg (hd i hi).le hD.le
  have hsum : ∑ i ∈ s, w i = 1 := by
    simp only [w, div_eq_mul_inv, ← sum_mul, hmass, mul_inv_cancel₀ hD.ne']
  have hp (i : I) (hi : i ∈ s) : p i ∈ P := by
    apply hbox i hi
    · exact fun j => mul_nonneg (hc0 j) (div_nonneg (hh i hi j) (hd i hi).le)
    · exact fun j => mul_le_of_le_one_left (div_nonneg (hh i hi j) (hd i hi).le) (hc1 j)
  have heq : ∑ i ∈ s, w i • p i = (y,z) := by
    ext j
    · simp only [Prod.fst_sum, Prod.smul_fst, Finset.sum_apply (M := fun _ : V => ℝ), Pi.smul_apply, smul_eq_mul, p]
      calc
        _ = ∑ i ∈ s, (c j / D) * hits i j := by
          refine sum_congr rfl fun i hi => ?_
          have hdi := hd i hi
          dsimp [w]
          field_simp
        _ = y j := by
          rw [← mul_sum, div_mul_eq_mul_div, show ∑ i ∈ s, hits i j = a j from rfl, hca]
          exact mul_div_cancel_right₀ _ hD.ne'
    · simp only [Prod.snd_sum, Prod.smul_snd, Finset.sum_apply (M := fun _ : T => ℝ), Pi.smul_apply, smul_eq_mul, p,
        ← sum_mul, hsum, one_mul]
  rw [← heq]
  exact hc.sum_mem hw hsum hp

/-- The excluded column can spend the seed reserve J without losing test
    consistency. The case J=1 includes an ordinary complementary column. -/
theorem excluded {P : Set ((V → ℝ) × (T → ℝ))} (hc : Convex ℝ P)
    (z zplus w : T → ℝ) (d D J : ℝ) (Z : V → ℝ)
    (hd : 0 < d) (hJ : 1 ≤ J) (hD : d + J ≤ D)
    (hZ : ∀ j, 0 ≤ Z j) (hz : ∀ l, J * z l = zplus l + (J-1)*w l)
    (hbox : Box P z (fun _ => 1/d)) (hw : (0,w) ∈ P) :
    Box P (fun l => (D*z l-zplus l)/(D-1)) (fun j => (D-Z j)/(D*(D-1))) := by
  intro y hy hu
  have h0 : 0 < D := by linarith
  have h1 : 0 < D-1 := by linarith
  have h2 : 0 < D-J := by linarith
  let a := (D-J)/(D-1)
  let b := (J-1)/(D-1)
  have ha : 0 < a := div_pos h2 h1
  have hb : 0 ≤ b := div_nonneg (sub_nonneg.mpr hJ) h1.le
  have hab : a + b = 1 := by
    rw [show a+b = (D-J)/(D-1)+(J-1)/(D-1) from rfl, ← add_div]
    exact (div_eq_iff h1.ne').mpr (by ring)
  have hx : ((fun j => y j / a), z) ∈ P := by
    apply hbox
    · exact fun j => div_nonneg (hy j) ha.le
    · intro j
      refine (div_le_iff₀ ha).mpr ((hu j).trans ?_)
      calc
        _ ≤ D / (D*(D-1)) :=
          div_le_div_of_nonneg_right (sub_le_self _ (hZ j)) (mul_pos h0 h1).le
        _ = 1/(D-1) := by field_simp
        _ ≤ 1 / d * a := by
          dsimp [a]
          field_simp
          linarith
  have heq : a • ((fun j => y j / a), z) + b • ((0 : V → ℝ),w) =
      (y, fun l => (D*z l-zplus l)/(D-1)) := by
    ext j
    · simp [mul_div_cancel₀ _ ha.ne']
    · simp only [Prod.snd_add, Prod.smul_snd, Pi.add_apply, Pi.smul_apply, smul_eq_mul, a, b]
      rw [div_mul_eq_mul_div, div_mul_eq_mul_div, ← add_div]
      congr 1
      linarith [hz j]
  rw [← heq]
  exact hc hx hw ha.le hb hab

#print axioms selected
#print axioms excluded
end P1109.Referee
