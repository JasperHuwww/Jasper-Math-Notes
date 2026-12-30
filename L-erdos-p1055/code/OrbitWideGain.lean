import OrbitWideFirst

namespace OrbitChain.Spacing.ReturnCost.Wide
open OrbitChain.Global

variable {x y s e r W p : ℕ}

theorem seed_aux {A B M b : ℕ} (ht : 5+(T (A-1)+2*A+3+B+M)+A ≤ tower b) :
    20*(speed A*2^B*2^M)*2^A ≤ tower (b+1) := by
  rw [tower,speed]
  apply le_trans (Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (by decide : 20 ≤ 2^5)))
  rw [← pow_add,← pow_add,← pow_add,← pow_add]
  exact Nat.pow_le_pow_right (by decide) ht

theorem seed_int {v t : ℕ} (hv : 65363 < v) (ht : v*2 ≤ t) :
    5+(62888+2*345+3+588+(v+2))+345 ≤ t := by omega

theorem seed_pow {n m : ℕ} (h : 65363 ≤ n) (h' : n+1 ≤ m) :
    5+(62888+2*345+3+588+(2^n+2))+345 ≤ 2^m := by
  apply seed_int (h.trans_lt Nat.lt_two_pow_self)
  rw [← pow_succ]
  exact Nat.pow_le_pow_right (by decide) h'

theorem seed_bound : 5+(T (345-1)+2*345+3+588+limit)+345 ≤ tower 5 := by
  rw [show T (345-1) = 62888 by decide +kernel,tower, show tower 4 = 65536 by decide +kernel]
  unfold limit
  exact seed_pow (n:=65363) (m:=65536) (by decide) (by decide)

theorem seed6 : 20*(speed 345*2^588*2^limit)*2^345 ≤ tower (5+1) :=
  seed_aux seed_bound

theorem up341 (h : Up x y s e) (hx : 5 ≤ x) (hr : r ≤ s+3) (hh : 63236 < r) :
    5*2^341 ≤ x*e := by
  by_contra! h1
  have := first341 hx h h1
  omega

set_option exponentiation.threshold 1024 in
theorem up588 (h : Up x y s e) (hx : 5 ≤ x) (hr : r ≤ s+3) (hh : limit+2 < r) :
    5*2^(588+345*(Lstar r-6)) ≤ x*e := by
  obtain ⟨hc,ha,hu⟩ := speed_conditions (by decide : 1 ≤ 345)
  have h1 := (first_split hx h hr).resolve_left (not_le_of_gt hh)
  obtain ⟨d,h2,h3⟩ := shifted h1 (Nat.two_pow_pos _) hc ha hu seed6
  have hL : Lstar r ≤ 6+d := by
    apply Nat.sInf_le
    change r ≤ Nat.rec 1 (fun _ t => 2^t) (6+d)
    rwa [← tower_rec]
  apply le_trans _ h3
  rw [pow_add,pow_mul,Nat.mul_assoc 5]
  exact Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (Nat.two_pow_pos _) (by omega)))

theorem payout (hx : 5 ≤ x) (he : 5*2^W ≤ x*e) (hg : 2^s*(x-1)*e < 4*p) :
    2^(s+W) < p := by
  have h1 := Nat.mul_le_mul_right e (show 4*x ≤ 5*(x-1) by omega)
  have h2 : 4*2^W ≤ (x-1)*e := by nlinarith
  have := Nat.mul_le_mul_left (2^s) h2
  rw [pow_add]
  nlinarith

def Gain (r W : ℕ) : Prop :=
  ∀ {x y s e}, Up x y s e → 5 ≤ x → r ≤ s+3 → 5*2^W ≤ x*e

theorem class_gain {a : ℕ+} (hw : Gain a W) (hr : 2 ≤ (a : ℕ))
    (hp : p.Prime) (h : IsOfClass a p) : 2^((a : ℕ)+1+W) < p := by
  have hl : 5 ≤ p := by
    induction a generalizing p with
    | one => exact False.elim ((by decide : ¬2 ≤ ((1 : ℕ+) : ℕ)) hr)
    | succ r _ => exact (next_prime hp h).1
  obtain ⟨x,e,hx,he⟩ := class_path hp hl h
  have h1 := (basic he).2.2.2.2.2.2.2
  apply payout hx (hw he hx (by omega))
  have ht : 2^((a : ℕ)-1)*(x-1)*e < p := by omega
  rw [show (a : ℕ)+1=(a : ℕ)-1+2 by omega,pow_add]
  nlinarith

theorem descent_gain {u : ℕ → ℕ} (hw : Gain (s+1) W) (h : Descent u s)
    (hlen : 2 ≤ s) : 2^(s+W) < u 0 := by
  let m := s-2
  have hm : m ≤ s := Nat.sub_le _ _
  have hh : Descent u m := ⟨fun i hi => h.1 i (hi.trans hm),fun i hi => h.2 i (hi.trans_le hm)⟩
  have hl (i : ℕ) (hi : i ≤ m) : 5 ≤ u i := by
    have ht := size h (hi.trans hm)
    have h2 := Nat.pow_le_pow_right (by decide : 0 < 2) (by unfold m at hi;omega : 2 ≤ s-i)
    omega
  obtain ⟨e,he⟩ := to_up hh hl
  have hx := hl m le_rfl
  have ht := (basic he).2.2.2.2.2.2.2
  have hy := hl 0 (Nat.zero_le _)
  apply payout hx (hw he hx (by unfold m;omega))
  rw [show s=m+2 by unfold m;omega,pow_add]
  have hlt : 2^m*(u m-1)*e < u 0 := by omega
  nlinarith

theorem class_341 (a : ℕ+) (hr : 63236 < (a : ℕ)) (p : ℕ) (hp : p.Prime)
    (h : IsOfClass a p) : 2^((a : ℕ)+1+341) < p :=
  class_gain (fun h hx ha => up341 h hx ha hr) (by omega) hp h

theorem class_588 (a : ℕ+) (hr : limit+2 < (a : ℕ)) (p : ℕ) (hp : p.Prime)
    (h : IsOfClass a p) : 2^((a : ℕ)+1+588+345*(Lstar a-6)) < p := by
  rw [Nat.add_assoc ((a : ℕ)+1)]
  exact class_gain (fun h hx ha => up588 h hx ha hr) (by omega) hp h

theorem descent_341 {u : ℕ → ℕ} (h : Descent u s) (hr : 63236 < s+1) :
    2^(s+341) < u 0 :=
  descent_gain (fun h hx ha => up341 h hx ha hr) h (by omega)

theorem descent_588 {u : ℕ → ℕ} (h : Descent u s) (hr : limit+2 < s+1) :
    2^(s+588+345*(Lstar (s+1)-6)) < u 0 := by
  rw [Nat.add_assoc s]
  exact descent_gain (fun h hx ha => up588 h hx ha hr) h (by omega)

#print axioms seed_aux
#print axioms seed_int
#print axioms seed_pow
#print axioms seed_bound
#print axioms seed6
#print axioms up341
#print axioms up588
#print axioms payout
#print axioms class_gain
#print axioms descent_gain
#print axioms class_341
#print axioms class_588
#print axioms descent_341
#print axioms descent_588

end OrbitChain.Spacing.ReturnCost.Wide
