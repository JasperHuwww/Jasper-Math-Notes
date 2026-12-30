import OrbitMeetFirst

namespace OrbitChain.Spacing.ReturnCost.Meet
open OrbitChain.Global

variable {x y s e r W p : ℕ}

theorem seed_aux {A B M b : ℕ} (ht : 5+(T (A-1)+2*A+3+B+M)+A ≤ tower b) :
    20*(speed A*2^B*2^M)*2^A ≤ tower (b+1) := by
  rw [tower,speed]
  apply le_trans (Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (by decide : 20 ≤ 2^5)))
  rw [← pow_add,← pow_add,← pow_add,← pow_add]
  exact Nat.pow_le_pow_right (by decide) ht

theorem seed_int {v t : ℕ} (hv : 2^18 ≤ v) (ht : v*2 ≤ t) :
    5+(185696+2*600+3+596+(v+2))+600 ≤ t := by omega

theorem seed_pow {n m : ℕ} (h : 65407 ≤ n) (h' : n+1 ≤ m) :
    5+(185696+2*600+3+596+(2^n+2))+600 ≤ 2^m := by
  apply seed_int (Nat.pow_le_pow_right (by decide) (by omega : 18 ≤ n))
  rw [← pow_succ]
  exact Nat.pow_le_pow_right (by decide) h'

theorem seed_bound : 5+(T (600-1)+2*600+3+596+limit)+600 ≤ tower 5 := by
  rw [show T (600-1) = 185696 by decide +kernel,tower, show tower 4 = 65536 by decide +kernel]
  unfold limit
  exact seed_pow (n:=65407) (m:=65536) (by decide) (by decide)

theorem seed6 : 20*(speed 600*2^596*2^limit)*2^600 ≤ tower (5+1) :=
  seed_aux seed_bound

theorem up379 (h : Up x y s e) (hx : 5 ≤ x) (hr : r ≤ s+3) (hh : 64940 < r) :
    5*2^379 ≤ x*e := by
  by_contra! h1
  have := first379 hx h h1
  omega

set_option exponentiation.threshold 1024 in
theorem up596 (h : Up x y s e) (hx : 5 ≤ x) (hr : r ≤ s+3) (hh : limit+2 < r) :
    5*2^(596+600*(Lstar r-6)) ≤ x*e := by
  obtain ⟨hc,ha,hu⟩ := speed_conditions (by decide : 1 ≤ 600)
  have h1 := (first_split hx h hr).resolve_left (not_le_of_gt hh)
  obtain ⟨d,h2,h3⟩ := Wide.shifted h1 (Nat.two_pow_pos _) hc ha hu seed6
  have hL : Lstar r ≤ 6+d := by
    apply Nat.sInf_le
    change r ≤ Nat.rec 1 (fun _ t => 2^t) (6+d)
    rwa [← tower_rec]
  apply le_trans _ h3
  rw [pow_add,pow_mul,Nat.mul_assoc 5]
  exact Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (Nat.two_pow_pos _) (by omega)))

theorem class_379 (a : ℕ+) (hr : 64940 < (a : ℕ)) (p : ℕ) (hp : p.Prime)
    (h : IsOfClass a p) : 2^((a : ℕ)+1+379) < p :=
  Wide.class_gain (fun h hx ha => up379 h hx ha hr) (by omega) hp h

theorem class_596 (a : ℕ+) (hr : limit+2 < (a : ℕ)) (p : ℕ) (hp : p.Prime)
    (h : IsOfClass a p) : 2^((a : ℕ)+1+596+600*(Lstar a-6)) < p := by
  rw [Nat.add_assoc ((a : ℕ)+1)]
  exact Wide.class_gain (fun h hx ha => up596 h hx ha hr) (by omega) hp h

theorem descent_379 {u : ℕ → ℕ} (h : Descent u s) (hr : 64940 < s+1) :
    2^(s+379) < u 0 :=
  Wide.descent_gain (fun h hx ha => up379 h hx ha hr) h (by omega)

theorem descent_596 {u : ℕ → ℕ} (h : Descent u s) (hr : limit+2 < s+1) :
    2^(s+596+600*(Lstar (s+1)-6)) < u 0 := by
  rw [Nat.add_assoc s]
  exact Wide.descent_gain (fun h hx ha => up596 h hx ha hr) h (by omega)

theorem up600 (h : Up x y s e) (hx : 5 ≤ x) (hr : r ≤ s+3) :
    5*2^(600*(Lstar r-5)-4) ≤ x*e := by
  by_cases hh : limit+2 < r
  · exact (Nat.mul_le_mul_left 5 (Nat.pow_le_pow_right (by decide)
      (by omega : 600*(Lstar r-5)-4 ≤ 596+600*(Lstar r-6)))).trans (up596 h hx hr hh)
  have hl : Lstar r ≤ 5 := by
    apply Nat.sInf_le
    change r ≤ Nat.rec 1 (fun _ t => 2^t) 5
    rw [← tower_rec]
    apply le_trans _ seed_bound
    omega
  rw [Nat.sub_eq_zero_of_le hl, Nat.mul_zero, Nat.zero_sub, pow_zero,mul_one]
  exact hx.trans (Nat.le_mul_of_pos_right _ (basic h).1)

theorem class_600 (a : ℕ+) (hr : 2 ≤ (a : ℕ)) (p : ℕ) (hp : p.Prime)
    (h : IsOfClass a p) : 2^((a : ℕ)+1+(600*(Lstar a-5)-4)) < p :=
  Wide.class_gain (fun h hx ha => up600 h hx ha) hr hp h

theorem descent_600 {u : ℕ → ℕ} (h : Descent u s) (hr : 2 ≤ s) :
    2^(s+(600*(Lstar (s+1)-5)-4)) < u 0 :=
  Wide.descent_gain (fun h hx ha => up600 h hx ha) h hr

#print axioms seed_aux
#print axioms seed_int
#print axioms seed_pow
#print axioms seed_bound
#print axioms seed6
#print axioms up379
#print axioms up596
#print axioms class_379
#print axioms class_596
#print axioms descent_379
#print axioms descent_596
#print axioms up600
#print axioms class_600
#print axioms descent_600

end OrbitChain.Spacing.ReturnCost.Meet
