import OrbitNeighbors

/- Further necessary conditions in the interval below 4L. -/
namespace OrbitChain.Window
open Contact

variable {b v w L p q i m E : ℕ}

theorem difference_prime (hb : b-1 = 2^v*w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hL : 35 ≤ L) (hb' : 8*L < b) (hq : 0 < q) (hs : q ≤ 7*(L+2))
    (ho : Odd q) (hn : ¬Plus q) (he : w ≡ 2^i [MOD q]) :
    q.Prime ∧ L+2 < q := by
  have hex : ∃ p : ℕ, p.Prime ∧ p ∣ q ∧ ¬Plus p := by
    by_contra! h
    exact hn (plus_factors hq h)
  obtain ⟨p,hp,hd,hpn⟩ := hex
  have hple := Nat.le_of_dvd hq hd
  have hpb : p < b := by omega
  have hp2 := hp.two_le
  have hpne : p ≠ 2 := fun h => ho.not_two_dvd_nat (h ▸ hd)
  have hl : L+2 < p := by
    by_contra! h
    exact hpn (minus_small hb hprime hp (by omega) hpb h (he.of_dvd hd))
  obtain ⟨c,hc⟩ := hd
  have hc7 : c < 7 := by
    by_contra! h
    have := Nat.mul_le_mul_left p h
    omega
  have hcd : c ∣ q := by rw [hc]; exact dvd_mul_left _ _
  have hco : ¬ 2 ∣ c := fun h => ho.not_two_dvd_nat (dvd_trans h hcd)
  have hc3 : c ≠ 3 := by
    intro h
    subst c
    exact (by unfold Plus; decide : ¬ Plus 3)
      (minus_small hb hprime Nat.prime_three (by decide) (by omega) (by omega) (he.of_dvd hcd))
  have hc5 : c ≠ 5 := by
    intro h
    subst c
    exact (by unfold Plus; decide : ¬ Plus 5)
      (minus_small hb hprime (by decide : Nat.Prime 5) (by decide) (by omega) (by omega) (he.of_dvd hcd))
  rw [hc,show c = 1 by omega,mul_one]
  exact ⟨hp,hl⟩

theorem companions (hb : b-1 = 2^v*w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hL : 35 ≤ L) (hb' : 8*L < b) (h5 : w%8 = 5)
    (hw : 2*L+5 ≤ w) (hw' : w ≤ 4*L+1)
    (hi : 3 ≤ i) (hi' : 2^i ≤ 3*L) :
    (w+2^i).Prime ∧ (w-2^i+(2^i-w)).Prime ∧ L+2 < w-2^i+(2^i-w) := by
  have hd : 8 ∣ 2^i := Nat.pow_dvd_pow 2 hi
  have h8 := Nat.dvd_iff_mod_eq_zero.mp hd
  have hx := Nat.two_pow_pos i
  have hy : w-2^i+(2^i-w) ≤ 7*(L+2) := by clear hd h8 h5; omega
  refine ⟨plus_prime hb hprime (by omega) (by omega) (by nlinarith)
    (Nat.odd_iff.mpr (by omega)) (i := i) rfl,?_⟩
  apply difference_prime hb hprime hL hb' (by omega) hy
    (Nat.odd_iff.mpr (by omega)) (by unfold Plus;omega) (i := i)
  rcases le_total w (2^i) with h|h
  · rw [Nat.sub_eq_zero_of_le h,zero_add]
    exact (Nat.modEq_iff_dvd' h).mpr (dvd_refl _)
  · rw [Nat.sub_eq_zero_of_le h,add_zero]
    exact ((Nat.modEq_iff_dvd' h).mpr (dvd_refl _)).symm

theorem forced_seven (hb : b-1 = 2^v*w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hL : 35 ≤ L) (hb' : 8*L < b) (h5 : w%8 = 5)
    (hw : 2*L+5 ≤ w) (hw' : w ≤ 4*L+1) : 7 ∣ w := by
  have h (i : ℕ) (hi : 3 ≤ i) (hi' : 2^i ≤ 3*L) (hiw : 2^i ≤ w) :
      ¬7 ∣ w+2^i ∧ ¬7 ∣ w-2^i := by
    obtain ⟨hp,hq,hl⟩ := companions hb hprime hL hb' h5 hw hw' hi hi'
    have hx := Nat.two_pow_pos i
    rw [Nat.sub_eq_zero_of_le hiw,add_zero] at hq hl
    constructor
    · intro hd
      rcases hp.eq_one_or_self_of_dvd _ hd with h|h <;> omega
    · intro hd
      rcases hq.eq_one_or_self_of_dvd _ hd with h|h <;> omega
  have not_res (i : ℕ) (hi : 3 ≤ i) (hi' : 2^i ≤ 3*L) (hiw : 2^i ≤ w) :
      w%7 ≠ 2^i%7 ∧ w%7 ≠ (7-2^i%7)%7 := by
    obtain ⟨hpos,hneg⟩ := h i hi hi' hiw
    constructor
    · exact fun h0 => hneg ((Nat.modEq_iff_dvd' hiw).mp (Nat.ModEq.symm h0))
    · intro h0
      apply hpos
      rw [Nat.dvd_iff_mod_eq_zero,Nat.add_mod,h0,Nat.mod_add_mod,
          Nat.sub_add_cancel (Nat.mod_lt _ (by decide : 0 < 7)).le]
  have h3 := not_res 3 (by decide) (by omega) (by omega)
  have h4 := not_res 4 (by decide) (by omega) (by omega)
  have hh := not_res 5 (by decide) (by omega) (by omega)
  rw [Nat.dvd_iff_mod_eq_zero]
  have hl := Nat.mod_lt w (by decide : 0 < 7)
  generalize w%7 = a at h3 h4 hh hl ⊢
  omega

theorem mod_sixteen (hb : b-1 = 2^v*w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hL : 35 ≤ L) (hb' : 8*L < b) (h5 : w%8 = 5)
    (hw : 2*L+5 ≤ w) (hw' : w ≤ 4*L+1) : w%16 = 5 := by
  by_contra hn
  let p := (w+1)/2
  have ht : 2*p = w+1 := by unfold p; omega
  have hp7 : p%8 = 7 := by omega
  have hp2 : 2 < p := by omega
  have hd : p ∣ w+2^0 := by rw [pow_zero,← ht]; exact dvd_mul_left _ _
  have hp : p.Prime := by
    by_contra hc
    have hu := Nat.minFac_sq_le_self (by omega : 0 < p) hc
    have hl : p.minFac ≤ L+2 := by nlinarith
    have hm := Nat.minFac_prime (by omega : p ≠ 1)
    have hmp := Nat.minFac_dvd p
    have hh := hm.two_le
    have he : p.minFac ≠ 2 := by
      intro h; rw [h] at hmp; omega
    exact backward_rough hb hprime hm (by omega) (by omega) hl 0 (dvd_trans hmp hd)
  have he : 2^(p/2) ≡ 1 [MOD p] := by
    apply (ZMod.natCast_eq_natCast_iff _ _ _).mp
    push_cast
    exact (signs hp hp2).1 (Or.inr hp7)
  exact negative_shift hb hprime hp.one_lt (by omega) (d := p/2) (by omega)
    (by omega) he 0 hd

/-- All tests are in terms of the terminal value and the run length. -/
def Screen (w v L : ℕ) : Prop :=
  w%16 = 5 ∧ 7 ∣ w ∧ Odd (v/(w/2)) ∧
  (∀ n : ℕ, 2^n ≤ 2*(L+2) → 2^(n+1)+(L+2) < w) ∧
  ∀ i : ℕ, 3 ≤ i → 2^i ≤ 3*L →
    (w+2^i).Prime ∧ (w-2^i+(2^i-w)).Prime ∧ L+2 < w-2^i+(2^i-w)

theorem screen_of_run (hb : b-1 = 2^v*w) (ho : Odd w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hL : 35 ≤ L) (hm : 2*L ≤ m) (hm' : 2*m ≤ E*L)
    (hsize : 64*E ≤ L) (hpow : 8*L ≤ 2^E)
    (hlo : 2^m < b) (hhi : b < (2^m)^2) (hsmall : w+64*E ≤ 4*L+1) :
    Screen w v L := by
  obtain ⟨h5,ht,_⟩ := near_four hb ho hprime hL hm hm' hsize hpow hlo hhi hsmall
  have hb' : 8*L < b := hpow.trans_lt
    ((Nat.pow_le_pow_right (by decide : 0 < 2) (show E ≤ m by omega)).trans_lt hlo)
  have hw := odd_part_lower (by omega : 37 < b) hL hb ho hprime
  have hw' : w ≤ 4*L+1 := by omega
  exact ⟨mod_sixteen hb hprime hL hb' h5 hw hw', forced_seven hb hprime hL hb' h5 hw hw',
    ht, fun _ hn => dyadic_lower hb ho hprime hL hm hm' hsize hpow hlo hhi hn hsmall,
    fun _ hi hi' => companions hb hprime hL hb' h5 hw hw' hi hi'⟩

/-- The original covering congruence for a long enough terminal run. -/
theorem cover_screen {m s D A E : ℕ}
    (hpow : 2^s ≤ D) (hsize : 2^s*D < 2^m) (hA : A < D)
    (hb : b.Prime) (hbM : 2^m < b)
    (hbound : D*b < (2^m)^2+2^m) (htop : D*b-A < (2^m)^2)
    (hbw : b-1 = 2^v*w) (ho : Odd w) :
    let X := fun i : ℕ => (fun x => x - Nat.gcd D x)^[i] A
    let R := (Finset.Iic s).image X
    let c := fun i : ℕ => Nat.gcd D (X (i+1)) / Nat.gcd D (X i)
    let d := run c s
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    35 ≤ d → 2*m ≤ E*d → 64*E ≤ d → 8*d ≤ 2^E →
    w+64*E ≤ 4*d+1 → ¬Screen w v d →
    Covered D (2^m) b R := by
  intro X R c d hend hcard hnest hL hcost hE hpowE hsmall hfail
  by_contra miss
  obtain ⟨u,a,he,_,hb',hu,ha,_⟩ :=
    chain_of_miss_ratios (by omega) hsize hA hb hbM hbound htop hend hcard hnest miss
  change a = c at he
  rw [he] at ha
  have hs : 2*s < m := by
    apply (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
    rw [two_mul,pow_add]
    exact lt_of_le_of_lt (Nat.mul_le_mul_left _ hpow) hsize
  have hdm : 2*d ≤ m := (Nat.mul_le_mul_left 2 (run_le c s)).trans hs.le
  have hM : 7 ≤ 2^m := by
    have hh := Nat.lt_two_pow_self (n := m)
    omega
  have hp (i : ℕ) (hi : i ≤ s) : 7 < u i ∧ (u i).Prime :=
    ⟨hM.trans_lt (hu i hi).1,(hu i hi).2.2⟩
  have hprime (j : ℕ) (hj : j ≤ d) : (1 + 2^j * (b-1)).Prime := by
    rw [← hb', ← run_value hp ha j hj]
    exact (hu _ (Nat.sub_le _ _)).2.2
  have htop' : b < (2^m)^2 := hb' ▸ (hu s le_rfl).2.1
  exact hfail (screen_of_run hbw ho hprime hL hdm hcost hE hpowE hbM htop' hsmall)

#print axioms difference_prime
#print axioms mod_sixteen
#print axioms forced_seven
#print axioms screen_of_run
#print axioms cover_screen
end OrbitChain.Window
