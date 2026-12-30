import OrbitWideJoin
namespace OrbitChain.Spacing.ReturnCost.Wide
open OrbitChain.Contact

variable {Q R P x y u v j r i n t d a b : ℕ} {D : ℕ → ℕ}
variable {L X : ℕ → ℕ} {E : ℕ → ℕ → ℕ}

theorem big (hp : Marked n L X E) (hb : 19 < X 1) (hj : j ≤ n) (hj' : 0 < j) : 19 < X j := by
  induction j with
  | zero => omega
  | succ j ih =>
    by_cases h : j=0
    · rwa [h]
    have := ih (by omega) (by omega)
    obtain ⟨hl,he⟩ := hp.link j hj
    have := Nat.le_mul_of_pos_left (X j-1) (Nat.two_pow_pos (L j))
    have := Nat.le_mul_of_pos_left (1+2^(L j)*(X j-1)) (by omega : 0 < 2 * E j (j+1))
    have := Nat.mul_le_mul_right (1+2^(L j)*(X j-1)) (show 2 ≤ 2*E j (j+1) by omega)
    omega

theorem reach (hc : Clean P Q) (hP : P ≤ 19) (h : check Q R D = true)
    (hp : Marked n L X E) (hb : 19 < X 1) (hij : i < j) (hj : j ≤ n)
    (hdiv : Q ∣ X i-1) : D (X j % Q) ≤ E i j := by
  induction j with
  | zero => omega
  | succ j ih =>
    obtain ⟨hd,he⟩ := hp.link j hj
    let z := 1+2^(L j)*(X j-1)
    change X (j+1) = 2*E j (j+1)*z-1 at he
    have hz : X j ≤ z := by
      unfold z
      have := Nat.le_mul_of_pos_left (X j-1) (Nat.two_pow_pos (L j)); omega
    rw [he]
    rcases (show i ≤ j by omega).eq_or_lt with rfl|hlt
    · have hq := (info h).1
      have hd' : Q ∣ z-1 := by unfold z;rw [Nat.add_sub_cancel_left];exact dvd_mul_of_dvd_right hdiv _
      have hmod : z%Q = 1 := by
        have h1 := Nat.dvd_iff_mod_eq_zero.mp hd'
        have hh := Nat.add_mod (z-1) 1 Q
        rw [Nat.sub_add_cancel (by unfold z;omega),h1,zero_add,Nat.mod_mod,Nat.mod_eq_of_lt hq] at hh
        exact hh
      exact start h (by unfold z;omega) hmod hd
    · have hgt : P < X j := hP.trans_lt (big hp hb (by omega) (by omega))
      have hj' := hp.pure j (by omega) (by omega)
      have hm := pure_cost hc h hgt hj'
      have ht := step h (by omega) (hc z (hj'.2 _ le_rfl) (hgt.trans_le hz)) (by omega : 1 ≤ E j (j+1))
      rw [hp.mult i j _ hlt (by omega) hj,Nat.mul_comm (E i j)]
      exact ht.trans (Nat.mul_le_mul_left _ (hm.trans (ih hlt (by omega))))

theorem initial_return (S : Finset ℕ) (hS : ∀ p ∈ S, p.Prime ∧ p ≤ P ∧ Sweep p)
    (hQ : Q = ∏ p ∈ S, p) (hP : P ≤ 19) (h : check Q R D = true)
    (hp : Marked n L X E) (hb : 19 < X 1) (hij : i < j) (hj : j ≤ n)
    (ha : 3 ≤ min (L i) (L j)) (ha' : P ≤ min (L i) (L j)+2) :
    R ≤ E i j := by
  have hc : Clean P Q := clean_of_product S
    (fun p hh => ⟨(hS p hh).1.pos,(hS p hh).2.1⟩) hQ
  have hd {l x : ℕ} (ht : Pure l x) (h1 : 3 ≤ l) (h2 : P ≤ l+2) : Q ∣ x-1 := by
    rw [hQ]
    apply sweep_product S _ ht.2
    intro p hu
    obtain ⟨h3,h4,h5⟩ := hS p hu
    exact ⟨h3,h4.trans_lt (enough ht hP h2 h1),h4.trans h2,h5⟩
  have hi : Q ∣ X i-1 := by
    by_cases hi : i=0
    · simp [hi,hp.first]
    exact hd (hp.pure i (by omega) (by omega)) (by omega) (by omega)
  have he := hd (hp.pure j (by omega) hj) (by omega) (by omega)
  have hh := reach hc hP h hp hb hij hj hi
  obtain ⟨hq,_,hd'⟩ := info h
  have hv := Nat.add_mod (X j-1) 1 Q
  have := big hp hb hj (by omega)
  rw [Nat.sub_add_cancel (by omega),Nat.dvd_iff_mod_eq_zero.mp he,zero_add,
    Nat.mod_mod,Nat.mod_eq_of_lt hq] at hv
  rwa [hv,hd'] at hh

theorem initial165 (hp : Marked n L X E) (hb : 19 < X 1) (hij : i < j) (hj : j ≤ n)
    (ha : 9 ≤ min (L i) (L j)) : 48 ≤ E i j := by
  apply initial_return (P:=11) {3,5,11} _ (by decide +kernel) (by decide) test165 hp hb hij hj (by omega) (by omega)
  intro p h
  simp at h
  rcases h with rfl|rfl|rfl <;> exact ⟨by decide,by decide,by decide +kernel⟩


theorem initial2145 (hp : Marked n L X E) (hb : 19 < X 1) (hij : i < j) (hj : j ≤ n)
    (ha : 11 ≤ min (L i) (L j)) : 540 ≤ E i j := by
  apply initial_return (P:=13) {3,5,11,13} _ (by decide +kernel) (by decide) test2145 hp hb hij hj (by omega) (by omega)
  intro p h
  simp at h
  rcases h with rfl|rfl|rfl|rfl <;> exact ⟨by decide,by decide,by decide +kernel⟩


theorem initial40755 (hp : Marked n L X E) (hb : 19 < X 1) (hij : i < j) (hj : j ≤ n)
    (ha : 17 ≤ min (L i) (L j)) : 5400 ≤ E i j := by
  apply initial_return (P:=19) {3,5,11,13,19} _ (by decide +kernel) (by decide) test40755 hp hb hij hj (by omega) (by omega)
  intro p h
  simp at h
  rcases h with rfl|rfl|rfl|rfl|rfl <;> exact ⟨by decide,by decide,by decide +kernel⟩


theorem restrict (h : Marked n L X E) (hb : 19 < X 1) (hij : i < j) (hj : j ≤ n)
    (hw : Nat.log 2 (E i j) ≤ 344) (ht : inner L i j ≤ I (Nat.log 2 (E i j))) :
    min (L i) (L j) ≤ H (Nat.log 2 (E i j)) := by
  have left : X i = 1 ∨ Pure (L i) (X i) := by
    by_cases hi : i=0
    · exact Or.inl (hi.symm ▸ h.first)
    exact Or.inr (h.pure i (by omega) (by omega))
  refine bound_pair left (h.pure j (by omega) hj) (by omega) (marked_budget h hij hj)
    hw (Nat.lt_pow_succ_log_self (by decide) _) (marked_connect h hij hj) ?_ ht
  intro hlt
  let w := Nat.log 2 (E i j)
  have hpos : 1 ≤ w := (by omega : 1 ≤ j-i).trans (marked_budget h hij hj)
  have hw : w < 12 := hlt
  have hc : E i j < 2^(w+1) := Nat.lt_pow_succ_log_self (by decide) _
  by_cases h3 : w ≤ 3
  · have hsmall : I w = 0 := by interval_cases w <;> decide +kernel
    have hh : inner L i j ≤ 0 := ht.trans hsmall.le
    have hcap : H w = FiniteCost.H w := by interval_cases w <;> decide +kernel
    change min _ _ ≤ H w
    rw [hcap]
    exact FiniteCost.bound_pair left (h.pure j (by omega) hj) (by omega)
      (marked_budget h hij hj) (by omega : w ≤ 255) hc (marked_connect h hij hj) (hh.trans (Nat.zero_le _))
  by_contra! hn
  change H w < min _ _ at hn
  by_cases h4 : w = 4
  · have ht4 : H 4 = 8 := by decide +kernel
    rw [h4] at hn
    have := initial165 h hb hij hj (by omega)
    have := hc.trans_le (Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : w+1 ≤ 5))
    omega
  by_cases h8 : w ≤ 8
  · have hg := (mono (by omega : 5 ≤ w) (by omega : w ≤ 344)).2
    have hh : H 5 = 10 := by decide +kernel
    have := initial2145 h hb hij hj (by omega)
    have := hc.trans_le (Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : w+1 ≤ 9))
    omega
  have hg := (mono (by omega : 9 ≤ w) (by omega : w ≤ 344)).2
  have hh : H 9 = 16 := by decide +kernel
  have := initial40755 h hb hij hj (by omega)
  have := hc.trans_le (Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : w+1 ≤ 12))
  omega

#print axioms big
#print axioms reach
#print axioms initial_return
#print axioms initial165
#print axioms initial2145
#print axioms initial40755
#print axioms restrict

end OrbitChain.Spacing.ReturnCost.Wide
