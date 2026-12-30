import OrbitWidePrefix

namespace OrbitChain.Spacing.ReturnCost.Wide
variable {x y z s d m n e f k r W A B C b M : ℕ}

theorem uncons (h : Up x y s e) (hl : 1 ≤ s) :
    ∃ t m d f : ℕ, s=m+1 ∧ e=d*f ∧ 1≤d ∧ t=2*d*x-1 ∧ Up t y m f := by
  cases h with
  | nil => omega
  | cons _ _ hd ht rest => exact ⟨_,_,_,_,rfl,rfl,hd,ht,rest⟩

/-- After two steps the prime exceeds every modulus prime used by the
    three potential functions. The new virtual charge costs at most 3
    bits in floor log compared with the normalized price x*e/5. -/
theorem trim (hx : 5 ≤ x) (h : Up x y s e) (hw : x*e < 5*2^W)
    (hb : 1 ≤ B)
    (ht : ∀ {v m f}, Up v y m f → 19 < v → Nat.log 2 ((v+1)/2*f) ≤ W+3 → m+1 ≤ B) :
    s+1 ≤ B+2 := by
  by_cases hs : s < 2
  · omega
  obtain ⟨t,l,d,q,h1,h2,hd,ht',hrest⟩ := uncons h (by omega)
  obtain ⟨v,m,g,f,h3,h4,hg,hv,hend⟩ := uncons hrest (by omega)
  have ht1 : 11 ≤ t := by
    have hh := Nat.mul_le_mul_right x (show 2 ≤ 2*d by omega)
    have hp := (basic hrest).2.2.1
    have h9 : t ≠ 9 := by rintro rfl; exact (by decide : ¬Nat.Prime 9) hp
    have h10 : t ≠ 10 := by rintro rfl; exact (by decide : ¬Nat.Prime 10) hp
    omega
  have hv1 : 19 < v := by
    have := Nat.mul_le_mul_right t (show 2 ≤ 2*g by omega)
    omega
  have hva : (v+1)/2 ≤ g*t := by rw [Nat.mul_assoc] at hv; omega
  have hh : (v+1)/2*f < 2^(W+3+1) := by
    calc
      _ ≤ g*(2*d*x)*f := Nat.mul_le_mul_right _ (hva.trans
        (Nat.mul_le_mul_left _ (show t ≤ 2*d*x by omega)))
      _ = 2*(x*e) := by rw [h2,h4];ring
      _ < _ := by rw [show W+3+1=W+4 by omega,pow_add];omega
  have hp := Nat.mul_pos (by omega : 0 < (v+1)/2) (basic hend).1
  have hl := Nat.log_lt_of_lt_pow hp.ne' hh
  have := ht hend hv1 (by omega)
  omega

theorem first341 (hx : 5 ≤ x) (h : Up x y s e) (he : x*e < 5*2^341) :
    s+1 ≤ 63234 :=
  trim (W:=341) (B:=63232) hx h he (by decide) (fun h hv hw => shortMarked h hv hw)

set_option exponentiation.threshold 65536 in
def limit : ℕ := 2^65363+2

set_option exponentiation.threshold 65536 in
theorem first588 (hx : 5 ≤ x) (h : Up x y s e) (he : x*e < 5*2^588) :
    s+1 ≤ limit :=
  trim (W:=588) (B:=2^65363) hx h he (Nat.two_pow_pos _) (fun h hv hw => longMarked h hv hw)

def Crossed (B A C x e M r : ℕ) : Prop :=
  ∃ D f y k : ℕ, e = D*f ∧ 5*B ≤ x*D ∧ 1 ≤ y ∧
    y ≤ x*D*2^M ∧ Blocks A C y f k r

theorem close_first
    (hp : Up x y m e) (ht : 5*2^588 ≤ x*e) (hm : m ≤ M)
    (rest : Up y z s f) (hr : r ≤ x+m+s) :
    Crossed (2^588) (2^345) (speed 345) x (e*f) M r := by
  have h1 := (speed_conditions (by decide : 1 ≤ 345)).2.1
  have h2 := basic hp
  have hy : 3 < y := h2.2.2.2.1
  have h3 := h2.2.2.2.2.2.2.1
  obtain ⟨k,hk⟩ := greedy (le_refl 345) (by decide) (Up.nil hy (basic rest).2.2.1) h1 rest
    (by have := h2.2.2.2.2.1;omega : r ≤ y+0+s)
  rw [one_mul] at hk
  exact ⟨e,f,y,k,rfl,ht,by omega,h3.trans
    (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) hm)),hk⟩

theorem first_block (hx : 5 ≤ x)
    (pref : Up x y m e) (he : x*e < 5*2^588) (rest : Up y z s f) (hr : r ≤ m+s+3) :
    r ≤ limit+2 ∨ Crossed (2^588) (2^345) (speed 345) x (e*f) (limit) r := by
  induction rest generalizing m e with
  | nil _ _ =>
    have := first588 hx pref he
    left;omega
  | @cons y v z s d f hy hp hd hv hn ih =>
    have step := snoc pref hd hv (basic hn).2.2.1
    rw [← Nat.mul_assoc]
    by_cases hh : x*(e*d) < 5*2^588
    · exact ih step hh (by omega)
    · right
      exact close_first step (by omega)
        (first588 hx pref he) hn (by omega)

theorem first_split (hx : 5 ≤ x)
    (h : Up x y s e) (hr : r ≤ s+3) :
    r ≤ limit+2 ∨ Crossed (2^588) (2^345) (speed 345) x e (limit) r := by
  have hp := Up.nil (by omega : 3 < x) (basic h).2.2.1
  rw [← one_mul e]
  by_cases hh : x*1 < 5*2^588
  · exact first_block hx hp hh h (by omega)
  · exact Or.inr (close_first hp (by omega)
      (Nat.zero_le _) h (by omega))

theorem shifted (h : Crossed B A C x e M r) (hB : 1 ≤ B) (hc : 2 ≤ C) (ha : 2 ≤ A)
    (hu : A ≤ 2^(C-1)) (hseed : 20*(C*B*2^M)*A ≤ tower b) :
    ∃ d : ℕ, r ≤ tower (b+d) ∧ 5*B*A^d ≤ x*e := by
  obtain ⟨D,f,y,k,rfl,hl,hy,hlim,hk⟩ := h
  let m := 5*B*A^k
  have hm : 0 < m := Nat.mul_pos (by omega) (pow_pos (by omega) _)
  have he : m ≤ x*(D*f) := by
    have := Nat.mul_le_mul hl (product_min hk)
    unfold m
    simpa only [Nat.mul_assoc] using this
  let t := Nat.log A (x*(D*f)/m)
  have hp : 1 ≤ x*(D*f)/m := (Nat.le_div_iff_mul_le hm).mpr (by simpa)
  have ht : A^t ≤ x*(D*f)/m := Nat.pow_log_le_self _ (by omega)
  have ht' := (Nat.le_div_iff_mul_le hm).mp ht
  have hr : x*(D*f)/m < A^(t+1) := Nat.lt_pow_succ_log_self ha _
  have hx := (Nat.div_lt_iff_lt_mul hm).mp hr
  let v := 5*A^(t+1)*B*2^M
  have hb : y*f ≤ v*A^k := by
    unfold m at hx
    apply (Nat.mul_le_mul_right f hlim).trans
    unfold v
    have := Nat.mul_le_mul_right (2^M) hx.le
    nlinarith
  have hca : 2 ≤ C*B*2^M := (hc.trans (Nat.le_mul_of_pos_right _ (by omega : 0 < B))).trans
    (Nat.le_mul_of_pos_right _ (Nat.two_pow_pos M))
  have h1 := seed hca ha hseed t
  have hv : 4*C*v ≤ tower (b+t) := by
    apply le_trans _ h1
    unfold v
    exact le_of_eq (by ring)
  refine ⟨t+k,?_,?_⟩
  · rw [← Nat.add_assoc]
    exact scaled hk hc (by omega) hu hy hb hv
  · unfold m at ht'
    rw [pow_add]
    nlinarith

#print axioms uncons
#print axioms trim
#print axioms first341
#print axioms first588
#print axioms close_first
#print axioms first_block
#print axioms first_split
#print axioms shifted

end OrbitChain.Spacing.ReturnCost.Wide
