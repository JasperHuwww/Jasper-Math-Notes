import OrbitFlankPrefix

namespace OrbitChain.Spacing.ReturnCost.Flank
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

theorem first {W : ℕ} (hw : W ≤ 644) (hx : 5 ≤ x) (h : Up x y s e)
    (he : x*e < 5*2^W) : s+1 ≤ T (W+3)+(W+3)+2 :=
  trim (W:=W) (B:=T (W+3)+(W+3)) hx h he (by omega)
    (fun h hv hf => shortMarked h hv hf (by omega))

theorem first388 (hx : 5 ≤ x) (h : Up x y s e) (he : x*e < 5*2^388) :
    s+1 ≤ 64985 :=
  (first (by decide : 388 ≤ 644) hx h he).trans (by decide +kernel)

def limit : ℕ := 186359

theorem first644 (hx : 5 ≤ x) (h : Up x y s e) (he : x*e < 5*2^644) :
    s+1 ≤ limit :=
  (first (le_refl 644) hx h he).trans (by decide +kernel)

theorem close_first
    (hp : Up x y m e) (ht : 5*2^644 ≤ x*e) (hm : m ≤ M)
    (rest : Up y z s f) (hr : r ≤ x+m+s) :
    Wide.Crossed (2^644) (2^648) (speed 648) x (e*f) M r := by
  have h1 := (speed_conditions (by decide : 1 ≤ 648)).2.1
  have h2 := basic hp
  have hy : 3 < y := h2.2.2.2.1
  have h3 := h2.2.2.2.2.2.2.1
  obtain ⟨k,hk⟩ := greedy (le_refl 648) (by decide) (Up.nil hy (basic rest).2.2.1) h1 rest
    (by have := h2.2.2.2.2.1;omega : r ≤ y+0+s)
  rw [one_mul] at hk
  exact ⟨e,f,y,k,rfl,ht,by omega,h3.trans
    (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) hm)),hk⟩

theorem first_block (hx : 5 ≤ x)
    (pref : Up x y m e) (he : x*e < 5*2^644) (rest : Up y z s f) (hr : r ≤ m+s+3) :
    r ≤ limit+2 ∨ Wide.Crossed (2^644) (2^648) (speed 648) x (e*f) (limit) r := by
  induction rest generalizing m e with
  | nil _ _ =>
    have := first644 hx pref he
    left;omega
  | @cons y v z s d f hy hp hd hv hn ih =>
    have step := snoc pref hd hv (basic hn).2.2.1
    rw [← Nat.mul_assoc]
    by_cases hh : x*(e*d) < 5*2^644
    · exact ih step hh (by omega)
    · right
      exact close_first step (by omega)
        (first644 hx pref he) hn (by omega)

theorem first_split (hx : 5 ≤ x)
    (h : Up x y s e) (hr : r ≤ s+3) :
    r ≤ limit+2 ∨ Wide.Crossed (2^644) (2^648) (speed 648) x e (limit) r := by
  have hp := Up.nil (by omega : 3 < x) (basic h).2.2.1
  rw [← one_mul e]
  by_cases hh : x*1 < 5*2^644
  · exact first_block hx hp hh h (by omega)
  · exact Or.inr (close_first hp (by omega)
      (Nat.zero_le _) h (by omega))

#print axioms trim
#print axioms first
#print axioms first388
#print axioms first644
#print axioms close_first
#print axioms first_block
#print axioms first_split

end OrbitChain.Spacing.ReturnCost.Flank
