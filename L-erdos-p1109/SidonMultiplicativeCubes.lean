import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Group.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite forcing steps for sidon-multiplicative-cubes.md. -/
namespace P1109.SidonMultiplicativeCubes
open Finset

section Growth
variable {G : Type*} [Group G] [DecidableEq G]

def shifts (u : G) (T : Finset G) := T.image (fun x => u*x)

def products : List G → Finset G
  | [] => {1}
  | u :: l => products l ∪ shifts u (products l)

theorem shift_card (u : G) (T : Finset G) : (shifts u T).card = T.card := by
  apply card_image_of_injective
  exact fun _ _ h => mul_left_cancel h

theorem shift_mul (u v : G) (T : Finset G) :
    shifts (u*v) T = shifts u (shifts v T) := by
  unfold shifts
  rw [image_image]
  simp only [mul_assoc, Function.comp_def]

theorem shift_triangle (u v : G) (T : Finset G) :
    (shifts (u*v) T \ T).card ≤ (shifts u T \ T).card + (shifts v T \ T).card := by
  rw [shift_mul]
  have h : shifts u (shifts v T) \ T ⊆ (shifts u T \ T) ∪ shifts u (shifts v T \ T) := by
    intro x hx
    obtain ⟨hx, hx'⟩ := mem_sdiff.mp hx
    obtain ⟨y, hy, rfl⟩ := mem_image.mp hx
    by_cases h : y ∈ T
    · exact mem_union_left _ (mem_sdiff.mpr ⟨mem_image.mpr ⟨y,h,rfl⟩,hx'⟩)
    · exact mem_union_right _ (mem_image.mpr ⟨y,mem_sdiff.mpr ⟨hy,h⟩,rfl⟩)
  exact (card_le_card h).trans (by
    apply (card_union_le _ _).trans
    rw [shift_card])

theorem shift_path (l : List G) (T : Finset G) (B : ℕ)
    (h : ∀ u ∈ l, (shifts u T \ T).card ≤ B) :
    (shifts l.prod T \ T).card ≤ l.length * B := by
  induction l with
  | nil => simp [shifts]
  | cons u l ih =>
    rw [List.prod_cons, List.length_cons, Nat.add_mul, one_mul, Nat.add_comm]
    exact (shift_triangle u l.prod T).trans
      (Nat.add_le_add (h u (by simp)) (ih fun v hv => h v (by simp [hv])))

/-- A word reaching a disjoint translate must contain a step with large boundary. -/
theorem expanding_step (l : List G) (T : Finset G) (B : ℕ)
    (hdis : Disjoint (shifts l.prod T) T) (hsize : l.length * B < T.card) :
    ∃ u ∈ l, B < (shifts u T \ T).card := by
  by_contra hn
  have ht := shift_path l T B (fun u hu => le_of_not_gt fun h => hn ⟨u,hu,h⟩)
  rw [sdiff_eq_self_of_disjoint hdis, shift_card] at ht
  exact hsize.not_ge ht

theorem one_products (l : List G) : (1:G) ∈ products l := by
  induction l with
  | nil => simp [products]
  | cons u l ih => exact mem_union_left _ ih

theorem opposite_growth (l : List G) (z : G)
    (hgen : ∀ u ∈ l, ∃ n : ℕ, u^n = z)
    (hdis : Disjoint (products l) (shifts z (products l))) :
    l.length + 1 ≤ (products l).card := by
  induction l with
  | nil => simp [products]
  | cons u l ih =>
    have sub : products l ⊆ products (u::l) := subset_union_left
    have old := ih (fun v hv => hgen v (by simp [hv]))
      (hdis.mono sub (image_subset_image sub))
    have step : products l ⊂ products (u::l) := by
      refine ⟨sub, ?_⟩
      intro back
      obtain ⟨n, hn⟩ := hgen u (by simp)
      have allpow : ∀ k : ℕ, u^k ∈ products l := by
        intro k
        induction k with
        | zero => simpa using one_products l
        | succ k hk =>
          rw [pow_succ']
          exact back (mem_union_right _ (mem_image.mpr ⟨_,hk,rfl⟩))
      apply disjoint_left.mp hdis (sub (hn ▸ allpow n : z ∈ products l))
      exact mem_image.mpr ⟨1,one_products (u::l),mul_one _⟩
    exact Nat.succ_le_of_lt (lt_of_le_of_lt old (card_lt_card step))

theorem force_pair [Fintype G] (l : List G) (z : G)
    (hgen : ∀ u ∈ l, ∃ n : ℕ, u^n = z)
    (h : Fintype.card G < 2*(l.length+1)) :
    ∃ x ∈ products l, z*x ∈ products l := by
  by_contra hn
  have hd : Disjoint (products l) (shifts z (products l)) := by
    apply disjoint_left.mpr
    intro y hy hy'
    obtain ⟨x,hx,rfl⟩ := mem_image.mp hy'
    exact hn ⟨x,hx,hy⟩
  have p := opposite_growth l z hgen hd
  have t := card_le_univ (products l ∪ shifts z (products l))
  rw [card_union_of_disjoint hd, shift_card] at t
  omega

end Growth

#print axioms shift_card
#print axioms shift_mul
#print axioms shift_triangle
#print axioms shift_path
#print axioms expanding_step
#print axioms one_products
#print axioms opposite_growth
#print axioms force_pair
end P1109.SidonMultiplicativeCubes
