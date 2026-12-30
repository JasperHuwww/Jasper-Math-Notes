import OrbitParityStock
import OrbitParityJoin
import OrbitFlankRules
namespace OrbitChain.Spacing.ReturnCost.Duration.Parity
open OrbitChain.Contact

section
variable {a b w h x y t : ℕ}

private theorem applyAt (hc : testAt a b w t = true)
    (ht : h ≤ t) (h3 : 3 ≤ h ↔ 3 ≤ t) (h9 : 9 ≤ h ↔ 9 ≤ t) (h11 : 11 ≤ h ↔ 11 ≤ t)
    (hx : 0 < x) (hy : 0 < y) (ha : x ≤ side a h) (hb : y ≤ side b h) :
    x+y+h ≤ G w := by
  have he (v : ℕ) : side v h = side v t := by simp only [side,h3,h9,h11]
  rw [he] at ha hb
  unfold testAt at hc
  have := of_decide_eq_true hc
  omega

private theorem ordered (hab : a ≤ b) (hw : a+b ≤ 771) :
    T a + T b ≤ T (a+b) ∧ (∀ h x y : ℕ, h ≤ H a → 0 < x → 0 < y →
      x ≤ side a h → y ≤ side b h → x+y+h ≤ G (a+b)) := by
  have hh := List.all_eq_true.mp joins (a+b) (List.mem_range.mpr (by omega))
  unfold joinCheck at hh
  have he := List.all_eq_true.mp hh a (List.mem_range.mpr (by omega))
  simp only [Nat.add_sub_cancel_left,Bool.and_eq_true,decide_eq_true_eq] at he
  refine ⟨he.1,?_⟩
  intro h x y ht hx hy ha hb
  have hd := he.2
  split at hd
  · have := of_decide_eq_true hd
    have hu (v : ℕ) : side v h ≤ G v := by
      unfold side
      split_ifs <;> omega
    exact (Nat.add_le_add (Nat.add_le_add (ha.trans (hu a)) (hb.trans (hu b))) ht).trans this
  · simp only [small,Bool.and_eq_true] at hd
    obtain ⟨⟨⟨hc2,hc8⟩,hc10⟩,hc⟩ := hd
    by_cases h2 : h ≤ 2
    · exact applyAt hc2 (by omega) (by omega) (by omega) (by omega) hx hy ha hb
    by_cases h8 : h ≤ 8
    · exact applyAt hc8 (by omega) (by omega) (by omega) (by omega) hx hy ha hb
    by_cases h10 : h ≤ 10
    · exact applyAt hc10 (by omega) (by omega) (by omega) (by omega) hx hy ha hb
    exact applyAt hc ht (by omega) (by omega) (by omega) hx hy ha hb

theorem super (hab : a+b ≤ w) (hw : w ≤ 771) : T a + T b ≤ T w := by
  apply le_trans _ (mono hab hw).2.2
  rcases le_total a b with h|h
  · exact (ordered h (hab.trans hw)).1
  rw [Nat.add_comm a, Nat.add_comm (T a)]
  exact (ordered h (by omega)).1

theorem combined (hab : a+b ≤ w) (hw : w ≤ 771) (h1 : h ≤ H a) (h2 : h ≤ H b)
    (hx : 0 < x) (hy : 0 < y) (ha : x ≤ side a h) (hb : y ≤ side b h) :
    x+y+h ≤ G w := by
  apply le_trans _ (mono hab hw).1
  rcases le_total a b with hh|hh
  · exact (ordered hh (hab.trans hw)).2 h x y h1 hx hy ha hb
  rw [Nat.add_comm a, Nat.add_comm x]
  exact (ordered hh (by omega)).2 h y x h2 hy hx hb ha


#print axioms super
#print axioms combined
end

variable {i j k n w t : ℕ} {L X x : ℕ → ℕ} {E c : ℕ → ℕ → ℕ}

theorem earlyH (hw : w < 16) : H w = Flank.H w :=
  of_decide_eq_true (List.all_eq_true.mp early w (List.mem_range.mpr hw))

theorem join_bound (hp : Flank.Clip i n L X E) (hij : i < j) (hj : j ≤ n)
    (hr : j-i ≤ w) (hw : w ≤ 771) (he : E i j < 2^(w+1))
    (hpath : Across (1+2^(L i)*(X i-1)) (j-i+inner L i j) (E i j) (X j))
    (h8 : 11 ≤ min (L i) (L j) → 540 ≤ E i j)
    (h9 : 17 ≤ min (L i) (L j) → 5400 ≤ E i j)
    (h12 : 27 ≤ min (L i) (L j) → 92160 ≤ E i j)
    (ht : w < 16 → inner L i j ≤ Flank.I w) (hm : span L i j ≤ G w) :
    min (L i) (L j) ≤ H w := by
  refine bound_pair hp.left (hp.rest j hij hj).2 (by omega) hw he hpath ?_ hm
  intro hlt
  rw [earlyH hlt]
  exact Flank.join_bound hp hij hj hr (by omega) he hpath h8 h9 h12 (ht hlt)

theorem side_bound (hp : PathData n L X E) (hi : i < j) (hj : j ≤ n)
    (he : E i j < 2^(w+1)) (ht : t ≤ min (L i) (L j))
    (hm : span L i j ≤ G w) : span L i j ≤ side w t := by
  unfold side
  split
  · refine le_min hm ?_
    split
    · subst w
      exact cap12 hp hi hj (by omega) he
    · exact cap2145 hp hi hj (by omega) (by omega) he
  split
  · exact le_min hm (cap165 hp hi hj (by omega) (by omega) he)
  split
  · exact le_min hm (cap15 hp hi hj (by omega) (by omega) he)
  exact hm

structure Rules (n : ℕ) (L : ℕ → ℕ) (c : ℕ → ℕ → ℕ) : Prop where
  limit : ∀ i j, i < j → j ≤ n → c i j ≤ 771
  positive : ∀ i j, i < j → j ≤ n → 1 ≤ c i j
  combine : ∀ i k j, i < k → k < j → j ≤ n → c i k + c k j ≤ c i j
  restrict : ∀ i j, i < j → j ≤ n → (c i j < 16 → inner L i j ≤ Flank.I (c i j)) →
    span L i j ≤ G (c i j) → min (L i) (L j) ≤ H (c i j)
  cap : ∀ i j t, i < j → j ≤ n → t ≤ min (L i) (L j) →
    span L i j ≤ G (c i j) → span L i j ≤ side (c i j) t

theorem bounded (h : Rules n L c) (hij : i < j) (hjn : j ≤ n)
    (hmax : ∀ k, i < k → k < j → L k ≤ min (L i) (L j)) :
    (c i j < 16 → inner L i j ≤ Flank.I (c i j)) ∧
    span L i j ≤ G (c i j) ∧ min (L i) (L j) ≤ H (c i j) := by
  induction d : j-i using Nat.strong_induction_on generalizing i j with
  | ind d ih =>
    suffices hr : (c i j < 16 → inner L i j ≤ Flank.I (c i j)) ∧
        span L i j ≤ G (c i j) from
      ⟨hr.1,hr.2,h.restrict i j hij hjn hr.1 hr.2⟩
    have hu := h.limit i j hij hjn
    by_cases hi : i+1 < j
    · obtain ⟨k,hik,hkj,hm⟩ := pivot L hi
      have he := hmax k hik hkj
      obtain ⟨h0,h1,h2⟩ := ih (k-i) (by omega) hik (hkj.le.trans hjn)
        (fun t ht ht' => by have := hm t ht (by omega);omega) rfl
      obtain ⟨h5,h3,h4⟩ := ih (j-k) (by omega) hkj hjn
        (fun t ht ht' => by have := hm t (by omega) ht';omega) rfl
      have hc := h.combine i k j hik hkj hjn
      constructor
      · intro hw
        have hf := (Flank.combine hc (by omega)).1
        rw [earlyH (by omega : c i k < 16)] at h2
        rw [earlyH (by omega : c k j < 16)] at h4
        rw [split L hik hkj]
        have := h0 (by omega)
        have := h5 (by omega)
        omega
      · have ha := h.cap i k (L k) hik (by omega) (by omega) h1
        have hb := h.cap k j (L k) hkj hjn (by omega) h3
        have hh := combined hc hu (by omega) (by omega)
          (by unfold span;omega) (by unfold span;omega) ha hb
        rw [cut L hik hkj]
        omega
    · have hje : j=i+1 := by omega
      subst j
      constructor
      · have he : Finset.Ioo i (i+1) = ∅ := by ext t;simp
        simp [inner,he]
      · rw [single]
        exact le_trans (by decide +kernel : 1 ≤ G 1) (mono (h.positive _ _ hij hjn) hu).1

theorem dominated (h : Rules n L c) (hij : i < j) (hjn : j ≤ n)
    (hmax : ∀ k, i < k → k < j → L k ≤ min (L i) (L j)) :
    span L i j + min (L i) (L j) ≤ T (c i j) := by
  obtain ⟨_,hl,hr⟩ := bounded h hij hjn hmax
  unfold T
  omega

/-- Count all jumps as well as all pure steps outside one maximal run. -/
theorem except_one (h : Rules n L c) (hij : i < j) (hjn : j ≤ n)
    {B : ℕ} (hm : ∀ k, i ≤ k → k ≤ j → L k ≤ B) :
    L i + span L i j + L j ≤ B + T (c i j) := by
  induction d : j-i using Nat.strong_induction_on generalizing i j B with
  | ind d ih =>
    have h1 := hm i le_rfl hij.le
    have h2 := hm j hij.le le_rfl
    by_cases hmax : ∀ k, i < k → k < j → L k ≤ min (L i) (L j)
    · have := dominated h hij hjn hmax
      omega
    push Not at hmax
    obtain ⟨t,ht,ht',ht''⟩ := hmax
    obtain ⟨k,hik,hkj,hk⟩ := pivot L (show i+1 < j by omega)
    have h3 := hm k hik.le hkj.le
    have h4 := hk t ht ht'
    have hc := h.combine i k j hik hkj hjn
    have hsq := super hc (h.limit i j hij hjn)
    have hle (r : ℕ) (hl : i ≤ r) (hr : r ≤ k) : L r ≤ max (L i) (L k) := by
      rcases hl.eq_or_lt with rfl|ha
      · omega
      have := hk r ha (hr.trans_lt hkj)
      omega
    have hre (r : ℕ) (hl : k ≤ r) (hr : r ≤ j) : L r ≤ max (L k) (L j) := by
      rcases hr.eq_or_lt with rfl|ha
      · omega
      have := hk r (hik.trans_le hl) ha
      omega
    have hleft := ih (k-i) (by omega) hik (hkj.le.trans hjn) hle rfl
    have hright := ih (j-k) (by omega) hkj hjn hre rfl
    rw [cut L hik hkj]
    omega



#print axioms join_bound
#print axioms side_bound
#print axioms bounded
#print axioms dominated
#print axioms except_one
end OrbitChain.Spacing.ReturnCost.Duration.Parity
