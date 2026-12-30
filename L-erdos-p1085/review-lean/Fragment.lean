import Mathlib

/-!
One round of the spread argument, P1 §3. Given domination of the law
of W ∪ S_i by D times the law of W, bound the mass discarded by minimization.
For a Bernoulli(u) set take D = u^(-l), and take b to bound the mass
containing any fixed subset of size greater than k = floor(l/2).
-/
namespace P1085Review
open Finset
variable {α ι : Type*} [DecidableEq α] [Fintype ι]

theorem overlap_mass (S : ι → Finset α) (w : ι → ℝ) (hw : ∀ i, 0 ≤ w i)
    (k : ℕ) (b : ℝ) (hb : 0 ≤ b)
    (spread : ∀ T : Finset α, k < T.card → (∑ i, if T ⊆ S i then w i else 0) ≤ b)
    (C : Finset α) :
    (∑ i, if k < (C ∩ S i).card then w i else 0) ≤ 2 ^ C.card * b := by
  let f (i : ι) (T : Finset α) : ℝ := if k < T.card ∧ T ⊆ S i then w i else 0
  have nn (i : ι) (T : Finset α) : 0 ≤ f i T := by
    unfold f
    split <;> simp [hw]
  calc
    _ ≤ ∑ i, ∑ T ∈ C.powerset, f i T := by
      refine sum_le_sum fun i _ => ?_
      split
      · next h =>
          have hm : C ∩ S i ∈ C.powerset := mem_powerset.mpr inter_subset_left
          have h1 := single_le_sum (f := f i) (fun T _ => nn i T) hm
          simpa only [f, ite_eq_left (And.intro h (inter_subset_right : C ∩ S i ⊆ S i))] using h1
      · exact sum_nonneg fun T _ => nn i T
    _ = ∑ T ∈ C.powerset, ∑ i, f i T := sum_comm
    _ ≤ C.powerset.card • b := by
      refine sum_le_card_nsmul _ _ _ fun T _ => ?_
      by_cases h : k < T.card
      · simpa [f, h] using spread T h
      · simp [f, h, hb]
    _ = _ := by simp [nsmul_eq_mul]

variable [Fintype α]

theorem discarded_mass (S : ι → Finset α) (w : ι → ℝ) (hw : ∀ i, 0 ≤ w i)
    (k l : ℕ) (b D : ℝ) (hb : 0 ≤ b) (hD : 0 ≤ D)
    (spread : ∀ T : Finset α, k < T.card → (∑ i, if T ⊆ S i then w i else 0) ≤ b)
    (μ : Finset α → ℝ) (hμ : ∀ W, 0 ≤ μ W) (prob : (∑ W, μ W) = 1)
    (dom : ∀ i (f : Finset α → ℝ), (∀ V, 0 ≤ f V) →
      (∑ W, μ W * f (W ∪ S i)) ≤ D * ∑ V, μ V * f V)
    (C : Finset α → Finset α) (size : ∀ V, (C V).card ≤ l)
    (canon : ∀ i W, ∃ j, S j = C (W ∪ S i) ∧ S j ⊆ W ∪ S i)
    (bad : ι → Finset α → Prop) [∀ i W, Decidable (bad i W)]
    (discard : ∀ i W, bad i W → ∀ j, S j ⊆ W ∪ S i → k < (S j \ W).card) :
    (∑ i, ∑ W, μ W * (if bad i W then w i else 0)) ≤ D * (2 ^ l * b) := by
  let f (i : ι) (V : Finset α) : ℝ :=
    if k < (C V ∩ S i).card then w i else 0
  have nn (i : ι) (V : Finset α) : 0 ≤ f i V := by
    unfold f
    split <;> simp [hw]
  calc
    _ ≤ ∑ i, D * ∑ V, μ V * f i V := by
      refine sum_le_sum fun i _ => le_trans ?_ (dom i (f i) (nn i))
      refine sum_le_sum fun W _ => mul_le_mul_of_nonneg_left ?_ (hμ W)
      split
      · next hd =>
          obtain ⟨j,hj,hsub⟩ := canon i W
          have hs : S j \ W ⊆ C (W ∪ S i) ∩ S i := by
            intro a ha
            obtain ⟨h₁,h₂⟩ := mem_sdiff.mp ha
            exact mem_inter.mpr ⟨hj ▸ h₁, (mem_union.mp (hsub h₁)).resolve_left h₂⟩
          have h := lt_of_lt_of_le (discard i W hd j hsub) (card_le_card hs)
          simp only [f, ite_eq_left h, le_refl]
      · exact nn i _
    _ = D * ∑ V, μ V * ∑ i, f i V := by
      rw [← mul_sum, sum_comm]
      simp only [mul_sum]
    _ ≤ D * ∑ V, μ V * (2 ^ l * b) := by
      refine mul_le_mul_of_nonneg_left (sum_le_sum fun V _ =>
        mul_le_mul_of_nonneg_left ?_ (hμ V)) hD
      exact (overlap_mass S w hw k b hb spread (C V)).trans
        (mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) (size V)) hb)
    _ = _ := by rw [← sum_mul, prob, one_mul]

#print axioms overlap_mass
#print axioms discarded_mass
end P1085Review
