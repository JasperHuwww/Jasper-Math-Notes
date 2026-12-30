import OrbitSignedSieve
import Mathlib.Analysis.SpecialFunctions.Log.Basic

/- A finite signed first-moment inequality and the single-step
   logarithmic cost of retaining an unrefreshed coordinate. -/
namespace OrbitChain.SignedSieve
open Finset

variable {ι β : Type} [DecidableEq ι] {s : Finset ι}
    {k : ℕ} {R : ℝ} {w h : ι → ℝ}

omit [DecidableEq ι] in
theorem centered_square (hw : ∀ i ∈ s, 0 ≤ w i ∧ w i ≤ 1)
    (hh : ∀ i ∈ s, h i = 0 ∨ h i = 1) :
    (∀ i ∈ s, |w i-h i| ≤ 1) ∧
    ∑ i ∈ s, (w i-h i)^2 ≤ 2*(∑ i ∈ s, w i) + |∑ i ∈ s, (w i-h i)| := by
  constructor
  · intro i hi
    have := hw i hi
    rw [abs_le]
    rcases hh i hi with e|e <;> constructor <;> linarith
  have h1 : (∑ i ∈ s, (w i-h i)^2) ≤ ∑ i ∈ s, (w i+h i) := by
    refine sum_le_sum ?_
    intro i hi
    obtain ⟨hl,hu⟩ := hw _ hi
    rcases hh i hi with e|e <;> rw [e] <;> nlinarith
  rw [sum_add_distrib] at h1
  rw [sum_sub_distrib]
  linarith [neg_le_abs ((∑ i ∈ s, w i)-(∑ i ∈ s, h i))]

theorem signed_point (hk : Even k) (hr : 1 ≤ R)
    (hw : ∀ i ∈ s, 0 ≤ w i ∧ w i ≤ 1)
    (hl : (∑ i ∈ s, w i) = k*R^2)
    (hb : 2*(k:ℝ) ≤ k*R^2)
    (hh : ∀ i ∈ s, h i = 0 ∨ h i = 1) (pass : Prop) [Decidable pass]
    (hp : pass → ∀ i ∈ s, h i=0) :
    (if pass then ((k:ℝ)*R^2/2)^k else 0) ≤
      (k.factorial:ℝ) * E s (fun i => w i-h i) k + (19*(k:ℝ)*R)^k := by
  split
  · next ht =>
    have hv := avoid_value (fun i => w i-h i) (s := s) (k := k)
      (by positivity : 0 ≤ (k:ℝ)*R^2/2)
      (fun i hi => by rw [hp ht _ hi,sub_zero]; exact hw _ hi)
      (by rw [sum_sub_distrib,sum_eq_zero (hp ht),hl];linarith)
    exact hv.trans (le_add_of_nonneg_right (by positivity))
  · obtain ⟨h0,h1⟩ := centered_square hw hh
    rw [hl,← mul_assoc] at h1
    have := scaled_negative (fun i => w i-h i) hk hr h0 h1
    linarith

theorem signed_mass [DecidableEq β] (hk : Even k) (hr : 1 ≤ R)
    (hw : ∀ i ∈ s, 0 ≤ w i ∧ w i ≤ 1)
    (hl : (∑ i ∈ s, w i) = k*R^2)
    (hb : 2*(k:ℝ) ≤ k*R^2)
    (I A : Finset β) (ha : A ⊆ I) (μ : β → ℝ)
    (hm : ∀ x ∈ I, 0 ≤ μ x) (ht : ∑ x ∈ I, μ x = 1)
    (hit : β → ι → ℝ) (hh : ∀ x ∈ I, ∀ i ∈ s, hit x i=0 ∨ hit x i=1)
    (hp : ∀ x ∈ A, ∀ i ∈ s, hit x i=0) :
    (∑ x ∈ A, μ x)*((k:ℝ)*R^2/2)^k ≤
      (k.factorial:ℝ)*(∑ x ∈ I, μ x * E s (fun i => w i-hit x i) k) +
      (19*(k:ℝ)*R)^k := by
  have H := sum_le_sum (s := I) fun x hx =>
    mul_le_mul_of_nonneg_left (signed_point hk hr hw hl hb (hh x hx)
      (x ∈ A) (hp x)) (hm x hx)
  simp only [mul_ite,mul_zero,← sum_filter,show I.filter (· ∈ A) = A by
      ext x; simp only [mem_filter]; exact and_iff_right_of_imp (fun h => ha h),
    ← sum_mul,mul_add,sum_add_distrib,ht,one_mul] at H
  exact H.trans_eq (by
    congr 1
    rw [mul_sum]
    exact sum_congr rfl fun _ _ => by ring)

theorem redraw_increment {q : ℝ} (hq : 1 < q) :
    (1-1/q) * Real.log (q/(q-1)) ≤ 1/q := by
  have hp : 0 < q := by linarith
  have hu : 0 < q-1 := by linarith
  have h1 := Real.log_le_sub_one_of_pos (div_pos hp hu)
  have hn : 0 ≤ 1-1/q := by rw [sub_nonneg,div_le_iff₀ hp]; linarith
  exact (mul_le_mul_of_nonneg_left h1 hn).trans_eq (by field_simp; ring)

#print axioms signed_mass
#print axioms redraw_increment
end OrbitChain.SignedSieve
