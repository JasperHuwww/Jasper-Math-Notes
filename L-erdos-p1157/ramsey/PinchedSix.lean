import Mathlib.Analysis.Matrix.Spectrum
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Cubic trace gap for a pinching. The remaining return-word and counting arguments
in pinched-six.md are separate hand proofs.
-/

open Matrix Unitary
open scoped Matrix
namespace Ramsey.PinchedSix

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

theorem cubic (D B : Matrix ι ι ℝ) (hz : trace (D * D * B) = 0) :
    trace ((D+B)^3) - trace (D^3) =
      3 * trace (D * B^2) + trace (B^3) := by
  simp only [pow_succ, pow_zero, one_mul, add_mul, mul_add, trace_add]
  rw [← Matrix.mul_assoc D B B]
  linarith only [hz, trace_mul_cycle D D B, trace_mul_cycle B D D,
    trace_mul_cycle D B B, trace_mul_cycle B D B, trace_mul_cycle B B D]

theorem entry (d b : ℝ) (hd : 0 ≤ d) (hg : 0 ≤ d + b) :
    |b|^3 ≤ 3 * (d * b^2) + b^3 := by
  rcases le_total 0 b with h | h
  · rw [abs_of_nonneg h]
    linarith only [mul_nonneg hd (sq_nonneg b)]
  · rw [abs_of_nonpos h]
    linarith only [mul_nonneg hg (sq_nonneg b),mul_nonneg hd (sq_nonneg b)]

theorem inBasis (D : Matrix ι ι ℝ) (b : ι → ℝ)
    (hd : D.PosSemidef) (hg : (D+diagonal b).PosSemidef)
    (hz : trace (D * D * diagonal b) = 0) :
    (∑ i, |b i|^3) ≤ trace ((D+diagonal b)^3) - trace (D^3) := by
  rw [cubic _ _ hz, diagonal_pow, diagonal_pow, trace_diagonal]
  simp only [trace, diag_apply, mul_diagonal, Pi.pow_apply, Finset.mul_sum,
    ← Finset.sum_add_distrib]
  exact Finset.sum_le_sum fun i _ =>
    entry (D i i) (b i) (hd.diag_nonneg) (by
      simpa only [Matrix.add_apply, diagonal_apply_eq] using (hg.diag_nonneg (i := i)))

theorem trace_unitary (U : unitary (Matrix ι ι ℝ)) (D : Matrix ι ι ℝ) :
    trace (conjStarAlgAut ℝ _ (star U) D) = trace D := by
  rw [conjStarAlgAut_star_apply, trace_mul_cycle]
  change trace ((U : Matrix ι ι ℝ) * ((star U : unitary _) : Matrix ι ι ℝ) * D) = _
  rw [Unitary.coe_mul_star_self, one_mul]

theorem positive_unitary (U : unitary (Matrix ι ι ℝ)) (X : Matrix ι ι ℝ)
    (hx : X.PosSemidef) :
    (conjStarAlgAut ℝ _ (star U) X).PosSemidef := by
  rw [conjStarAlgAut_star_apply, star_eq_conjTranspose]
  exact hx.conjTranspose_mul_mul_same (U : Matrix ι ι ℝ)

set_option maxHeartbeats 600000 in
theorem signedCubic (D B : Matrix ι ι ℝ) (hb : B.IsHermitian)
    (hd : D.PosSemidef) (hg : (D+B).PosSemidef) (hz : trace (D*D*B) = 0) :
    (∑ i, |hb.eigenvalues i|^3) ≤ trace ((D+B)^3) - trace (D^3) := by
  let U := hb.eigenvectorUnitary
  let F := conjStarAlgAut ℝ _ (star U)
  have he : F B = diagonal hb.eigenvalues := by
    simpa only [RCLike.ofReal_real_eq_id, Function.id_comp] using
      hb.conjStarAlgAut_star_eigenvectorUnitary
  have pos : ∀ X : Matrix ι ι ℝ, X.PosSemidef → (F X).PosSemidef :=
    positive_unitary U
  have tr : ∀ X : Matrix ι ι ℝ, trace (F X) = trace X := trace_unitary U
  have hg' := pos _ hg
  rw [map_add, he] at hg'
  have hz' : trace (F D * F D * diagonal hb.eigenvalues) = 0 := by
    rw [← he, ← map_mul, ← map_mul, tr, hz]
  have h := inBasis _ _ (pos D hd) hg' hz'
  rw [← he, ← map_add, ← map_pow, ← map_pow, tr, tr] at h
  exact h

omit [DecidableEq ι] in
theorem block_zero {α : Type*} (p : ι → α) (D B : Matrix ι ι ℝ)
    (hd : ∀ i j, p i ≠ p j → D i j = 0) (hb : ∀ i j, p i = p j → B i j = 0) :
    trace (D * D * B) = 0 := by
  simp only [trace, diag_apply, Matrix.mul_apply, Finset.sum_mul]
  refine Finset.sum_eq_zero fun i _ => Finset.sum_eq_zero fun j _ =>
    Finset.sum_eq_zero fun k _ => ?_
  by_cases h : p i = p k
  · by_cases g : p k = p j
    · rw [hb j i (h.trans g).symm, mul_zero]
    · rw [hd k j g, mul_zero, zero_mul]
  · rw [hd i k h, zero_mul, zero_mul]

variable {α : Type*} [Fintype α] [DecidableEq α]

omit [DecidableEq ι] [Fintype ι] [Fintype α] in
def pinch (p : ι → α) (G : Matrix ι ι ℝ) : Matrix ι ι ℝ :=
  Matrix.of fun i j => if p i = p j then G i j else 0

theorem pinch_pos (p : ι → α) {G : Matrix ι ι ℝ} (hg : G.PosSemidef) :
    (pinch p G).PosSemidef := by
  let L : α → Matrix ι ι ℝ := fun a => diagonal (fun i => if a = p i then 1 else 0)
  have he : pinch p G = ∑ a, (L a)ᴴ * G * L a := by
    ext i j
    have hs : ∀ a, (L a)ᴴ = L a := by
      intro a
      ext k l
      by_cases h : k = l
      · subst l
        simp [L]
      · simp [L, diagonal_apply_ne _ h, diagonal_apply_ne _ (Ne.symm h)]
    simp only [Matrix.sum_apply, hs, L, mul_diagonal, diagonal_mul, pinch, of_apply]
    simp [ite_mul, mul_ite]
    by_cases h : p i = p j
    · simp [h]
    · simp [h, Ne.symm h]
  rw [he]
  exact Matrix.posSemidef_sum _ fun a _ => hg.conjTranspose_mul_mul_same (L a)

/-- The gap dominates the absolute cubic moment of the off-block eigenvalues. -/
theorem pinch_gap (p : ι → α) {G : Matrix ι ι ℝ} (hg : G.PosSemidef) :
    (∑ i, |(hg.isHermitian.sub (pinch_pos p hg).isHermitian).eigenvalues i|^3)
        ≤ trace (G^3) - trace ((pinch p G)^3) := by
  have hd := pinch_pos p hg
  have hz : trace (pinch p G * pinch p G * (G - pinch p G)) = 0 := by
    refine block_zero p _ _ ?_ ?_
    · intro i j h
      simp only [pinch, of_apply, ite_eq_right h]
    · intro i j h
      simp only [Matrix.sub_apply, pinch, of_apply, ite_eq_left h, sub_self]
  have he : pinch p G + (G - pinch p G) = G := by rw [add_comm, sub_add_cancel]
  have gap := signedCubic _ _ (hg.isHermitian.sub hd.isHermitian) hd (by rw [he]; exact hg) hz
  rw [he] at gap
  exact gap

#print axioms cubic
#print axioms entry
#print axioms inBasis
#print axioms trace_unitary
#print axioms signedCubic
#print axioms block_zero
#print axioms pinch_pos
#print axioms pinch_gap
end Ramsey.PinchedSix
