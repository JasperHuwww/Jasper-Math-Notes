import OrbitMeetPrefix

namespace OrbitChain.Spacing.ReturnCost.Meet
variable {x y z s d m n e f k r W A B C b M : ℕ}

/-- After two steps the prime exceeds every modulus prime used by the
    three potential functions. The new virtual charge costs at most 3
    bits in floor log compared with the normalized price x*e/5. -/
theorem trim (hx : 5 ≤ x) (h : Up x y s e) (hw : x*e < 5*2^W)
    (hb : 1 ≤ B)
    (ht : ∀ {v m f}, Up v y m f → 29 < v → Nat.log 2 ((v+1)/2*f) ≤ W+3 → m+1 ≤ B) :
    s+1 ≤ B+2 := by
  by_cases hs : s < 2
  · omega
  obtain ⟨t,l,d,q,h1,h2,hd,ht',hrest⟩ := Wide.uncons h (by omega)
  obtain ⟨v,m,g,f,h3,h4,hg,hv,hend⟩ := Wide.uncons hrest (by omega)
  have ht1 : 11 ≤ t := by
    have hh := Nat.mul_le_mul_right x (show 2 ≤ 2*d by omega)
    have hp := (basic hrest).2.2.1
    have h9 : t ≠ 9 := by rintro rfl; exact (by decide : ¬Nat.Prime 9) hp
    have h10 : t ≠ 10 := by rintro rfl; exact (by decide : ¬Nat.Prime 10) hp
    omega
  have hv1 : 29 < v := by
    by_cases h2 : 2 ≤ g
    · have := Nat.mul_le_mul_right t (show 4 ≤ 2*g by omega)
      omega
    rw [show g=1 by omega] at hv
    have hp := (basic hrest).2.2.1
    have hp' := (basic hend).2.2.1
    by_contra! hle
    have h15 : t ≤ 15 := by omega
    interval_cases t <;> norm_num at hv <;> subst v <;> revert hp hp' <;> decide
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

theorem first379 (hx : 5 ≤ x) (h : Up x y s e) (he : x*e < 5*2^379) :
    s+1 ≤ 64938 :=
  trim (W:=379) (B:=64936) hx h he (by decide) (fun h hv hw => shortMarked h hv hw)

set_option exponentiation.threshold 65536 in
def limit : ℕ := 2^65407+2

set_option exponentiation.threshold 65536 in
theorem first596 (hx : 5 ≤ x) (h : Up x y s e) (he : x*e < 5*2^596) :
    s+1 ≤ limit :=
  trim (W:=596) (B:=2^65407) hx h he (Nat.two_pow_pos _) (fun h hv hw => longMarked h hv hw)

theorem close_first
    (hp : Up x y m e) (ht : 5*2^596 ≤ x*e) (hm : m ≤ M)
    (rest : Up y z s f) (hr : r ≤ x+m+s) :
    Wide.Crossed (2^596) (2^600) (speed 600) x (e*f) M r := by
  have h1 := (speed_conditions (by decide : 1 ≤ 600)).2.1
  have h2 := basic hp
  have hy : 3 < y := h2.2.2.2.1
  have h3 := h2.2.2.2.2.2.2.1
  obtain ⟨k,hk⟩ := greedy (le_refl 600) (by decide) (Up.nil hy (basic rest).2.2.1) h1 rest
    (by have := h2.2.2.2.2.1;omega : r ≤ y+0+s)
  rw [one_mul] at hk
  exact ⟨e,f,y,k,rfl,ht,by omega,h3.trans
    (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) hm)),hk⟩

theorem first_block (hx : 5 ≤ x)
    (pref : Up x y m e) (he : x*e < 5*2^596) (rest : Up y z s f) (hr : r ≤ m+s+3) :
    r ≤ limit+2 ∨ Wide.Crossed (2^596) (2^600) (speed 600) x (e*f) (limit) r := by
  induction rest generalizing m e with
  | nil _ _ =>
    have := first596 hx pref he
    left;omega
  | @cons y v z s d f hy hp hd hv hn ih =>
    have step := snoc pref hd hv (basic hn).2.2.1
    rw [← Nat.mul_assoc]
    by_cases hh : x*(e*d) < 5*2^596
    · exact ih step hh (by omega)
    · right
      exact close_first step (by omega)
        (first596 hx pref he) hn (by omega)

theorem first_split (hx : 5 ≤ x)
    (h : Up x y s e) (hr : r ≤ s+3) :
    r ≤ limit+2 ∨ Wide.Crossed (2^596) (2^600) (speed 600) x e (limit) r := by
  have hp := Up.nil (by omega : 3 < x) (basic h).2.2.1
  rw [← one_mul e]
  by_cases hh : x*1 < 5*2^596
  · exact first_block hx hp hh h (by omega)
  · exact Or.inr (close_first hp (by omega)
      (Nat.zero_le _) h (by omega))

#print axioms trim
#print axioms first379
#print axioms first596
#print axioms close_first
#print axioms first_block
#print axioms first_split

end OrbitChain.Spacing.ReturnCost.Meet
