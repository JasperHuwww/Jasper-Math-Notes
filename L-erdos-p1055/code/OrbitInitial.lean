import OrbitMarked

/- A smaller tower offset via a first block charged to the starting prime. -/
namespace OrbitChain.Spacing

variable {x y z s d m n e f k r W A C b M : ℕ}

def firstLimit (W : ℕ) := 3*(W+1)^2+(W+1)

theorem initial_small (hs : Supply (W+1)) (h : Up x y m e) (hx : 5 ≤ x)
    (he : x*e < 5*2^W) : m+1 ≤ firstLimit W := by
  have hh : 5*((x+1)/2) ≤ 3*x := by omega
  have h1 := Nat.mul_le_mul_right e hh
  have h2 : (x+1)/2*e < 2^(W+1+1) := by
    rw [pow_succ,pow_succ]
    nlinarith
  have hp := Nat.mul_pos (by omega : 0 < (x+1)/2) (basic h).1
  have ht := Nat.log_lt_of_lt_pow hp.ne' h2
  exact finite_length hs h (by omega)

def Crossed (A C x e M r : ℕ) : Prop :=
  ∃ D f y k : ℕ, e = D*f ∧ 5*A ≤ x*D ∧ 1 ≤ y ∧
    y ≤ x*D*2^M ∧ Blocks A C y f k r

theorem close_first (hs : Supply W) (hw : 1 ≤ W)
    (hp : Up x y m e) (ht : 5*2^W ≤ x*e) (hm : m ≤ M)
    (rest : Up y z s f) (hr : r ≤ x+m+s) :
    Crossed (2^W) (scale W) x (e*f) M r := by
  have h1 := (scale_conditions hw).2.1
  have h2 := basic hp
  have hy : 3 < y := h2.2.2.2.1
  have h3 := h2.2.2.2.2.2.2.1
  obtain ⟨k,hk⟩ := greedy hs hw (Up.nil hy (basic rest).2.2.1) h1 rest
    (by have := h2.2.2.2.2.1;omega : r ≤ y+0+s)
  rw [one_mul] at hk
  exact ⟨e,f,y,k,rfl,ht,by omega,h3.trans
    (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) hm)),hk⟩

theorem first_block (hs : Supply (W+1)) (hw : 1 ≤ W) (hx : 5 ≤ x)
    (pref : Up x y m e) (he : x*e < 5*2^W) (rest : Up y z s f) (hr : r ≤ m+s+3) :
    r ≤ firstLimit W+2 ∨ Crossed (2^W) (scale W) x (e*f) (firstLimit W) r := by
  induction rest generalizing m e with
  | nil _ _ =>
    have := initial_small hs pref hx he
    left;omega
  | @cons y v z s d f hy hp hd hv hn ih =>
    have step := snoc pref hd hv (basic hn).2.2.1
    rw [← Nat.mul_assoc]
    by_cases hh : x*(e*d) < 5*2^W
    · exact ih step hh (by omega)
    · right
      exact close_first (supply_mono hs (Nat.le_succ W)) hw step (by omega)
        (initial_small hs pref hx he) hn (by omega)

theorem first_split (hs : Supply (W+1)) (hw : 1 ≤ W) (hx : 5 ≤ x)
    (h : Up x y s e) (hr : r ≤ s+3) :
    r ≤ firstLimit W+2 ∨ Crossed (2^W) (scale W) x e (firstLimit W) r := by
  have hp := Up.nil (by omega : 3 < x) (basic h).2.2.1
  rw [← one_mul e]
  by_cases hh : x*1 < 5*2^W
  · exact first_block hs hw hx hp hh h (by omega)
  · exact Or.inr (close_first (supply_mono hs (Nat.le_succ W)) hw hp (by omega)
      (Nat.zero_le _) h (by omega))

theorem shifted (h : Crossed A C x e M r) (hc : 2 ≤ C) (ha : 2 ≤ A)
    (hu : A ≤ 2^(C-1)) (hseed : 20*(C*A*2^M)*A ≤ tower (b+1)) :
    ∃ d : ℕ, r ≤ tower (b+d) ∧ 5*A^d ≤ x*e := by
  obtain ⟨D,f,y,k,rfl,hl,hy,hlim,hk⟩ := h
  let m := 5*A^(k+1)
  have hm : 0 < m := Nat.mul_pos (by decide) (pow_pos (by omega) _)
  have he : m ≤ x*(D*f) := by
    have := Nat.mul_le_mul hl (product_min hk)
    unfold m
    rw [pow_succ]
    nlinarith
  let t := Nat.log A (x*(D*f)/m)
  have hp : 1 ≤ x*(D*f)/m := (Nat.le_div_iff_mul_le hm).mpr (by simpa)
  have ht : A^t ≤ x*(D*f)/m := Nat.pow_log_le_self _ (by omega)
  have ht' := (Nat.le_div_iff_mul_le hm).mp ht
  have hr : x*(D*f)/m < A^(t+1) := Nat.lt_pow_succ_log_self ha _
  have hx := (Nat.div_lt_iff_lt_mul hm).mp hr
  let v := 5*A^(t+1)*A*2^M
  have hb : y*f ≤ v*A^k := by
    unfold m at hx
    apply (Nat.mul_le_mul_right f hlim).trans
    unfold v
    rw [pow_succ A k] at hx
    have := Nat.mul_le_mul_right (2^M) hx.le
    nlinarith
  have hca : 2 ≤ C*A*2^M := (hc.trans (Nat.le_mul_of_pos_right _ (by omega : 0 < A))).trans
    (Nat.le_mul_of_pos_right _ (Nat.two_pow_pos M))
  have h1 := seed hca ha hseed t
  have hv : 4*C*v ≤ tower (b+1+t) := by
    apply le_trans _ h1
    unfold v
    exact le_of_eq (by ring)
  refine ⟨1+t+k,?_,?_⟩
  · rw [← Nat.add_assoc,← Nat.add_assoc]
    exact scaled hk hc (by omega) hu hy hb hv
  · unfold m at ht'
    rw [show 1+t+k=t+(k+1) by omega,pow_add]
    nlinarith

theorem improved_product (hs : Supply (W+1)) (hw : 1 ≤ W)
    (hsmall : firstLimit W+2 ≤ tower b)
    (hbig : 3*W^2+4*W+firstLimit W+8 ≤ tower b)
    (hx : 5 ≤ x) (h : Up x y s e) (hr : r ≤ s+3) :
    ∃ d : ℕ, r ≤ tower (b+d) ∧ 5*(2^W)^d ≤ x*e := by
  rcases first_split hs hw hx h hr with h1|h1
  · refine ⟨0,h1.trans hsmall,?_⟩
    rw [pow_zero,mul_one]
    exact hx.trans (Nat.le_mul_of_pos_right _ (basic h).1)
  obtain ⟨hc,ha,hu⟩ := scale_conditions hw
  apply shifted h1 hc ha hu
  rw [tower,scale]
  apply le_trans (Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (by decide : 20 ≤ 2^5)))
  rw [← pow_add,← pow_add,← pow_add,← pow_add]
  exact Nat.pow_le_pow_right (by decide) (by omega)

theorem shifted_class {p : ℕ} {a : ℕ+} (hs : Supply (W+1)) (hw : 1 ≤ W)
    (hbig : 3*W^2+4*W+firstLimit W+8 ≤ tower b)
    (hr : 2 ≤ (a : ℕ)) (hp : p.Prime) (h : IsOfClass a p) :
    2^((a : ℕ)+1+W*(Lstar a-b)) < p := by
  have hl : 5 ≤ p := by
    induction a generalizing p with
    | one => exact False.elim ((by decide : ¬2 ≤ ((1 : ℕ+) : ℕ)) hr)
    | succ r _ => exact (next_prime hp h).1
  obtain ⟨x,e,hx,he⟩ := class_path hp hl h
  obtain ⟨d,h1,h2⟩ := improved_product hs hw (by omega) hbig hx he
    (by omega : (a : ℕ) ≤ (a : ℕ)-1+3)
  have hL : Lstar a ≤ b+d := by
    apply Nat.sInf_le
    change (a : ℕ) ≤ Nat.rec 1 (fun _ t => 2^t) (b+d)
    rwa [← tower_rec]
  have ht := (basic he).2.2.2.2.2.2.2
  have hh := Nat.mul_le_mul_right e (show 4*x ≤ 5*(x-1) by omega)
  have hf : 4*(2^W)^d ≤ (x-1)*e := by nlinarith
  have h0 := Nat.mul_le_mul_left (2^((a : ℕ)-1)) hf
  have ht' : 2^((a : ℕ)-1)*(x-1)*e < p := by omega
  have hg : 2^((a : ℕ)+1+W*d) < p := by
    rw [show (a : ℕ)+1+W*d=(a : ℕ)-1+(2+W*d) by omega,pow_add,pow_add,pow_mul]
    exact h0.trans_lt (by rwa [← Nat.mul_assoc])
  have := Nat.mul_le_mul_left W (by omega : Lstar a-b ≤ d)
  exact lt_of_le_of_lt (Nat.pow_le_pow_right (by decide) (by omega)) hg

theorem class_103 (a : ℕ+) (hr : 2 ≤ (a : ℕ)) (p : ℕ) (hp : p.Prime)
    (h : IsOfClass a p) : 2^((a : ℕ)+1+103*(Lstar a-4)) < p :=
  shifted_class (supply_mono supply_144 (by decide : 103+1 ≤ 144))
    (by decide) (by decide +kernel) hr hp h

set_option exponentiation.threshold 65536 in
theorem class_2047 (hs : Supply 2048) (a : ℕ+) (hr : 2 ≤ (a : ℕ)) (p : ℕ)
    (hp : p.Prime) (h : IsOfClass a p) : 2^((a : ℕ)+1+2047*(Lstar a-5)) < p := by
  apply shifted_class hs (by decide) _ hr hp h
  have ht : 25 ≤ tower 4 := by decide +kernel
  change _ ≤ 2^(tower 4)
  exact (show 3*2047^2+4*2047+firstLimit 2047+8 ≤ 2^25 by decide).trans
    (Nat.pow_le_pow_right (by decide) ht)

#print axioms initial_small
#print axioms close_first
#print axioms first_block
#print axioms first_split
#print axioms shifted
#print axioms improved_product
#print axioms shifted_class
#print axioms class_103
#print axioms class_2047

end OrbitChain.Spacing
