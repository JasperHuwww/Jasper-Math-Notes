import OrbitParityPrefix
import OrbitFlankFirst

namespace OrbitChain.Spacing.ReturnCost.Duration.Parity
variable {x y z s d m n e f k r W A B C b M : ℕ}

theorem first {W : ℕ} (hw : W ≤ 768) (hx : 5 ≤ x) (h : Up x y s e)
    (he : x*e < 5*2^W) : s+1 ≤ T (W+3)+2 :=
  Flank.trim (W:=W) (B:=T (W+3)) hx h he (by
    have hv : 1 ≤ T 1 := by decide +kernel
    exact hv.trans (monoT (by omega) (by omega)))
    (fun h hv hf => shortMarked h hv hf (by omega))

def limit : ℕ := 187252

theorem first768 (hx : 5 ≤ x) (h : Up x y s e) (he : x*e < 5*2^768) :
    s+1 ≤ limit :=
  (first (le_refl 768) hx h he).trans (by decide +kernel)

theorem close_first
    (hp : Up x y m e) (ht : 5*2^768 ≤ x*e) (hm : m ≤ M)
    (rest : Up y z s f) (hr : r ≤ x+m+s) :
    Wide.Crossed (2^768) (2^772) (speed 772) x (e*f) M r := by
  have h1 := (speed_conditions (by decide : 1 ≤ 772)).2.1
  have h2 := basic hp
  have hy : 3 < y := h2.2.2.2.1
  have h3 := h2.2.2.2.2.2.2.1
  obtain ⟨k,hk⟩ := greedy (le_refl 772) (by decide) (Up.nil hy (basic rest).2.2.1) h1 rest
    (by have := h2.2.2.2.2.1;omega : r ≤ y+0+s)
  rw [one_mul] at hk
  exact ⟨e,f,y,k,rfl,ht,by omega,h3.trans
    (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) hm)),hk⟩

theorem first_block (hx : 5 ≤ x)
    (pref : Up x y m e) (he : x*e < 5*2^768) (rest : Up y z s f) (hr : r ≤ m+s+3) :
    r ≤ limit+2 ∨ Wide.Crossed (2^768) (2^772) (speed 772) x (e*f) (limit) r := by
  induction rest generalizing m e with
  | nil _ _ =>
    have := first768 hx pref he
    left;omega
  | @cons y v z s d f hy hp hd hv hn ih =>
    have step := snoc pref hd hv (basic hn).2.2.1
    rw [← Nat.mul_assoc]
    by_cases hh : x*(e*d) < 5*2^768
    · exact ih step hh (by omega)
    · right
      exact close_first step (by omega)
        (first768 hx pref he) hn (by omega)

theorem first_split (hx : 5 ≤ x)
    (h : Up x y s e) (hr : r ≤ s+3) :
    r ≤ limit+2 ∨ Wide.Crossed (2^768) (2^772) (speed 772) x e (limit) r := by
  have hp := Up.nil (by omega : 3 < x) (basic h).2.2.1
  rw [← one_mul e]
  by_cases hh : x*1 < 5*2^768
  · exact first_block hx hp hh h (by omega)
  · exact Or.inr (close_first hp (by omega)
      (Nat.zero_le _) h (by omega))

#print axioms first
#print axioms first768
#print axioms close_first
#print axioms first_block
#print axioms first_split

end OrbitChain.Spacing.ReturnCost.Duration.Parity
