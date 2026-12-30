import OrbitDurationFirst

namespace OrbitChain.Spacing.ReturnCost.Duration
open OrbitChain.Global

variable {x y s e r W p : ℕ}

theorem seed_aux {A B M b : ℕ} (ht : 5+(T (A-1)+A+3+B+M)+A ≤ tower b) :
    20*(speed A*2^B*2^M)*2^A ≤ tower (b+1) := by
  rw [tower,speed]
  apply le_trans (Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (by decide : 20 ≤ 2^5)))
  rw [← pow_add,← pow_add,← pow_add,← pow_add]
  exact Nat.pow_le_pow_right (by decide) ht

set_option exponentiation.threshold 65536 in
theorem seed_bound : 5+(T (764-1)+764+3+760+limit)+764 ≤ tower 5 := by
  rw [tower, show tower 4 = 65536 by decide +kernel]
  apply le_trans _ (Nat.pow_le_pow_right (by decide : 0 < 2) (by decide : 19 ≤ 65536))
  decide +kernel

theorem seed6 : 20*(speed 764*2^760*2^limit)*2^764 ≤ tower (5+1) :=
  seed_aux seed_bound

theorem finite_gain {W : ℕ} (hw : W ≤ 760) (hh : cutoff W < r) : Wide.Gain r W := by
  intro x y s e h hx hr
  by_contra! h1
  have := first hw hx h h1
  unfold cutoff at hh
  omega

theorem class_finite {W : ℕ} (hw : W ≤ 760) (a : ℕ+) (hr : cutoff W < (a : ℕ))
    (p : ℕ) (hp : p.Prime) (h : IsOfClass a p) : 2^((a : ℕ)+1+W) < p :=
  Wide.class_gain (finite_gain hw hr) (by unfold cutoff at hr;omega) hp h

theorem descent_finite {W : ℕ} (hw : W ≤ 760) {u : ℕ → ℕ} (h : Descent u s)
    (hr : cutoff W < s+1) : 2^(s+W) < u 0 :=
  Wide.descent_gain (finite_gain hw hr) h (by unfold cutoff at hr;omega)

theorem finalCutoff : cutoff 760 = 185577 := by decide +kernel

set_option exponentiation.threshold 1024 in
theorem up760 (h : Up x y s e) (hx : 5 ≤ x) (hr : r ≤ s+3) (hh : limit+2 < r) :
    5*2^(760+764*(Lstar r-6)) ≤ x*e := by
  obtain ⟨hc,ha,hu⟩ := speed_conditions (by decide : 1 ≤ 764)
  have h1 := (first_split hx h hr).resolve_left (not_le_of_gt hh)
  obtain ⟨d,h2,h3⟩ := Wide.shifted h1 (Nat.two_pow_pos _) hc ha hu seed6
  have hL : Lstar r ≤ 6+d := by
    apply Nat.sInf_le
    change r ≤ Nat.rec 1 (fun _ t => 2^t) (6+d)
    rwa [← tower_rec]
  apply le_trans _ h3
  rw [pow_add,pow_mul,Nat.mul_assoc 5]
  exact Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (Nat.two_pow_pos _) (by omega)))

theorem class_plus760 (a : ℕ+) (hr : limit+2 < (a : ℕ)) (p : ℕ) (hp : p.Prime)
    (h : IsOfClass a p) : 2^((a : ℕ)+1+760+764*(Lstar a-6)) < p := by
  rw [Nat.add_assoc ((a : ℕ)+1)]
  exact Wide.class_gain (fun h hx ha => up760 h hx ha hr) (by omega) hp h

theorem descent_plus760 {u : ℕ → ℕ} (h : Descent u s) (hr : limit+2 < s+1) :
    2^(s+760+764*(Lstar (s+1)-6)) < u 0 := by
  rw [Nat.add_assoc s]
  exact Wide.descent_gain (fun h hx ha => up760 h hx ha hr) h (by omega)

theorem up764 (h : Up x y s e) (hx : 5 ≤ x) (hr : r ≤ s+3) :
    5*2^(764*(Lstar r-5)-4) ≤ x*e := by
  by_cases hh : limit+2 < r
  · exact (Nat.mul_le_mul_left 5 (Nat.pow_le_pow_right (by decide)
      (by omega : 764*(Lstar r-5)-4 ≤ 760+764*(Lstar r-6)))).trans (up760 h hx hr hh)
  have hl : Lstar r ≤ 5 := by
    apply Nat.sInf_le
    change r ≤ Nat.rec 1 (fun _ t => 2^t) 5
    rw [← tower_rec]
    apply le_trans _ seed_bound
    omega
  rw [Nat.sub_eq_zero_of_le hl, Nat.mul_zero, Nat.zero_sub, pow_zero,mul_one]
  exact hx.trans (Nat.le_mul_of_pos_right _ (basic h).1)

theorem class_764 (a : ℕ+) (hr : 2 ≤ (a : ℕ)) (p : ℕ) (hp : p.Prime)
    (h : IsOfClass a p) : 2^((a : ℕ)+1+(764*(Lstar a-5)-4)) < p :=
  Wide.class_gain (fun h hx ha => up764 h hx ha) hr hp h

theorem descent_764 {u : ℕ → ℕ} (h : Descent u s) (hr : 2 ≤ s) :
    2^(s+(764*(Lstar (s+1)-5)-4)) < u 0 :=
  Wide.descent_gain (fun h hx ha => up764 h hx ha) h hr

theorem class_760 (a : ℕ+) (hr : 2 ≤ (a : ℕ)) (p : ℕ) (hp : p.Prime)
    (h : IsOfClass a p) : 2^((a : ℕ)+1+760*(Lstar a-5)) < p := by
  apply lt_of_le_of_lt _ (class_764 a hr p hp h)
  exact Nat.pow_le_pow_right (by decide) (by omega)

theorem descent_760 {u : ℕ → ℕ} (h : Descent u s) (hr : 2 ≤ s) :
    2^(s+760*(Lstar (s+1)-5)) < u 0 := by
  apply lt_of_le_of_lt _ (descent_764 h hr)
  exact Nat.pow_le_pow_right (by decide) (by omega)

theorem expanded_760 :
    let Class : ℕ+ → ℕ → Prop := fun r =>
      PNat.caseStrongInductionOn (p := fun _ => ℕ → Prop) r
        (fun p => (p+1).primeFactors ⊆ {2,3})
        (fun n H p =>
          (∀ m : ℕ+, ∀ hm : m ≤ n, ¬ H m hm p) ∧
          (∀ q ∈ (p+1).primeFactors, ∃ m : ℕ+, ∃ hm : m ≤ n, H m hm q) ∧
          (∃ q ∈ (p+1).primeFactors, ∀ m : ℕ+, ∀ hm : m ≤ n, H m hm q → m = n))
    let U : ℕ → ℕ := fun h => Nat.rec 1 (fun _ z => 2^z) h
    let L : ℕ → ℕ := fun a => sInf {j : ℕ | a ≤ U j}
    ∀ r : ℕ+, 2 ≤ (r : ℕ) → ∀ p : ℕ, p.Prime → Class r p →
      2^((r : ℕ)+1+760*(L r-5)) < p := by
  exact class_760

#print axioms seed_aux
#print axioms seed_bound
#print axioms seed6
#print axioms finite_gain
#print axioms class_finite
#print axioms descent_finite
#print axioms finalCutoff
#print axioms up760
#print axioms class_plus760
#print axioms descent_plus760
#print axioms up764
#print axioms class_764
#print axioms descent_764
#print axioms class_760
#print axioms descent_760
#print axioms expanded_760

end OrbitChain.Spacing.ReturnCost.Duration
