import OrbitCode
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Union
import Mathlib.Basic.Real.Basic
import Mathlib.Data.Nat.ModEq
import Mathlib.Tactic.Positivity

/- Counting consequences of an inverse-product bound. A terminal is
   fixed in fixed_terminal and free to vary in interval. -/
namespace OrbitChain.LocalCount
open Finset Code

variable {U : Finset ℕ} {W : Finset (List ℕ)} {A H b : ℕ}

theorem fixed_terminal (b : ℕ) {T : ℝ}
    (hd : ∀ w ∈ W, 0 < w.prod ∧ (w.prod:ℝ) ≤ T)
    (hu : ∀ u ∈ U, ∃ w ∈ W, u + offset w = w.prod * b) :
    (U.card:ℝ) ≤ T * ∑ w ∈ W, (1:ℝ) / w.prod := by
  have sub : U ⊆ W.image (fun w => w.prod*b - offset w) := by
    intro u h
    obtain ⟨w, hw, he⟩ := hu u h
    exact mem_image.mpr ⟨w,hw,by omega⟩
  have hc : (U.card:ℝ) ≤ W.card :=
    Nat.cast_le.mpr ((card_le_card sub).trans card_image_le)
  refine hc.trans ?_
  rw [mul_sum]
  calc
    (W.card:ℝ) = ∑ _w ∈ W, (1:ℝ) := by simp
    _ ≤ _ := sum_le_sum (fun w hw => by
      obtain ⟨hp,hb⟩ := hd w hw
      rw [← mul_div_assoc, mul_one]
      exact (one_le_div (by positivity)).mpr hb)

theorem one_class {d c : ℕ} (hd : 0 < d)
    (hu : ∀ u ∈ U, A ≤ u ∧ u < A + H ∧ d ∣ u+c) :
    U.card ≤ H/d+1 := by
  let f := fun u => (u-A)/d
  have key (u : ℕ) : d*f u ≤ u-A ∧ u-A < d*(f u+1) :=
    ⟨Nat.mul_div_le _ _, Nat.lt_mul_div_succ (u-A) hd⟩
  have sep (u v : ℕ) (h : u ∈ U) (k : v ∈ U) (he : f u = f v) : v ≤ u := by
    by_contra! hlt
    have ha := key u
    have hb := key v
    rw [← he,Nat.mul_succ] at hb
    obtain ⟨hl,_,h1⟩ := hu _ h
    obtain ⟨hr,_,h2⟩ := hu _ k
    have hdiv : d ∣ v-u := by
      rw [show v-u=v+c-(u+c) by omega]
      exact Nat.dvd_sub h2 h1
    have := Nat.le_of_dvd (by omega : 0 < v-u) hdiv
    omega
  have hf : Set.InjOn f U := fun u h v k he =>
    le_antisymm (sep v u k h he.symm) (sep u v h k he)
  have sub : U.image f ⊆ range (H/d+1) := by
    intro j hj
    obtain ⟨u,h,rfl⟩ := mem_image.mp hj
    obtain ⟨ha,hb,_⟩ := hu _ h
    exact mem_range.mpr (Nat.lt_succ_of_le (Nat.div_le_div_right (by omega : u-A ≤ H)))
  simpa only [card_image_iff.mpr hf,card_range] using card_le_card sub

theorem interval {T : ℝ}
    (hd : ∀ w ∈ W, 0 < w.prod ∧ (w.prod:ℝ) ≤ T)
    (hu : ∀ u ∈ U, A ≤ u ∧ u < A + H ∧ ∃ w ∈ W, w.prod ∣ u+offset w) :
    (U.card:ℝ) ≤ ((H:ℝ)+T) * ∑ w ∈ W, (1:ℝ) / w.prod := by
  let F := fun w : List ℕ => U.filter (fun u => w.prod ∣ u+offset w)
  have sub : U ⊆ W.biUnion F := by
    intro u h
    obtain ⟨_,_,w,hw,hv⟩ := hu _ h
    exact mem_biUnion.mpr ⟨w,hw,mem_filter.mpr ⟨h,hv⟩⟩
  have ht := (card_le_card sub).trans card_biUnion_le
  have hs : (U.card:ℝ) ≤ ∑ w ∈ W, ((F w).card:ℝ) := by exact_mod_cast ht
  refine hs.trans ?_
  rw [mul_sum]
  apply sum_le_sum
  intro w hw
  obtain ⟨hp,hb⟩ := hd w hw
  have hc := one_class (A := A) (H := H) (c := offset w) (U := F w) hp (by
    intro u h
    obtain ⟨h1,h2⟩ := mem_filter.mp h
    exact ⟨(hu _ h1).1,(hu _ h1).2.1,h2⟩)
  have h1 : (1:ℝ) ≤ T/w.prod :=
    (one_le_div (by positivity)).mpr hb
  have h2 : ((H/w.prod:ℕ):ℝ) ≤ (H:ℝ)/w.prod := by
    apply (le_div_iff₀ (by positivity)).mpr
    exact_mod_cast Nat.div_mul_le_self H w.prod
  rw [← mul_div_assoc,mul_one,add_div]
  have h3 : ((F w).card:ℝ) ≤ ((H/w.prod:ℕ):ℝ)+1 := by exact_mod_cast hc
  linarith


def segment (a : ℕ → ℕ) (i : ℕ) : ℕ → List ℕ
  | 0 => []
  | l+1 => a i :: segment a (i+1) l

theorem segment_product (a : ℕ → ℕ) (i l : ℕ) :
    (segment a i l).prod = ∏ j ∈ range l, a (i+j) := by
  induction l generalizing i with
  | zero => simp [segment]
  | succ l ih =>
    rw [segment,List.prod_cons,ih,prod_range_succ',Nat.add_zero,Nat.mul_comm]
    congr 1
    exact prod_congr rfl fun j _ => congrArg a (by omega)

theorem segment_top {u a : ℕ → ℕ} {n : ℕ}
    (hu : ∀ i < n, u i + 1 = a i * u (i+1)) (i l : ℕ) (hl : i+l ≤ n) :
    u i + offset (segment a i l) = (segment a i l).prod * u (i+l) := by
  induction l generalizing i with
  | zero => simp [segment,offset]
  | succ l ih =>
    rw [segment,List.prod_cons,offset,← Nat.add_assoc,hu i (by omega),
      ← Nat.mul_add,ih (i+1) (by omega),← Nat.mul_assoc,
      show i+1+l = i+l.succ by omega]

theorem prefix_budget {a : ℕ → ℕ} {l n M : ℕ} (hl : l ≤ n)
    (ha : ∀ i < n, 2 ≤ a i)
    (hb : 2^n * (∏ i ∈ range n, a i) < M) :
    2^(n+(n-l)) * (segment a 0 l).prod < M := by
  have he : (∏ i ∈ range n, a i) =
      (∏ i ∈ range l, a i) * ∏ j ∈ range (n-l), a (l+j) := by
    rw [← prod_range_add,Nat.add_sub_of_le hl]
  have hs : 2^(n-l) ≤ ∏ j ∈ range (n-l), a (l+j) := by
    calc
      _ = ∏ _j ∈ range (n-l), (2:ℕ) := by simp
      _ ≤ _ := prod_le_prod (fun j hj => ha (l+j) (by have := mem_range.mp hj; omega))
  rw [he] at hb
  rw [pow_add,Nat.mul_assoc,segment_product]
  simp only [Nat.zero_add]
  rw [Nat.mul_comm (2^(n-l))]
  exact lt_of_le_of_lt (Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ hs)) hb

end OrbitChain.LocalCount
#print axioms OrbitChain.LocalCount.fixed_terminal
#print axioms OrbitChain.LocalCount.interval
#print axioms OrbitChain.LocalCount.segment_top
#print axioms OrbitChain.LocalCount.prefix_budget
