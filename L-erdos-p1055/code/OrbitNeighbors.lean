import OrbitQuadratic

/- Uniform improvement using both neighbors of w among powers of two. -/
namespace OrbitChain.Window
open Contact

variable {b v w L p i m : ℕ}

theorem close_power (hb : b-1 = 2^v*w) (ho : Odd w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime) (hb' : L+2 < b)
    (hi : 3 ≤ i) (h1 : w ≤ 2^i+(L+2)) (h2 : 2^i ≤ w+(L+2)) : Plus w := by
  have hd : 8 ∣ 2^i := Nat.pow_dvd_pow 2 hi
  have h8 := Nat.dvd_iff_mod_eq_zero.mp hd
  have hodd := Nat.odd_iff.mp ho
  have hw (q : ℕ) (hq : 0 < q) (hl : q ≤ L+2) (hqo : q%2 = 1)
      (he : w ≡ 2^i [MOD q]) : Plus q := by
    apply plus_factors hq
    intro p hp hpd
    have hu := Nat.le_of_dvd hq hpd
    have hne : p ≠ 2 := by rintro rfl; omega
    have hpp := hp.two_le
    exact minus_small hb hprime hp (by omega) (by omega) (by omega) (he.of_dvd hpd)
  rcases le_total (2^i) w with h|h
  · have he : w ≡ 2^i [MOD w-2^i] :=
      ((Nat.modEq_iff_dvd' h).mpr (dvd_refl _)).symm
    have := hw (w-2^i) (by omega) (by omega) (by omega) he
    unfold Plus at *
    omega
  · have he : w ≡ 2^i [MOD 2^i-w] :=
      (Nat.modEq_iff_dvd' h).mpr (dvd_refl _)
    have := hw (2^i-w) (by omega) (by omega) (by omega) he
    unfold Plus at *
    omega

/-- At every exponent, the entire interval within L+2 of a power
    is forbidden when 2 has negative quadratic character at w. -/
theorem between_powers (hb : b-1 = 2^v*w) (ho : Odd w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime) (hb' : L+2 < b)
    (hn : ¬Plus w) (hL : 35 ≤ L) :
    ∃ i : ℕ, 3 ≤ i ∧ 2^i+(L+2) < w ∧ w+(L+2) < 2^(i+1) := by
  have hw := odd_part_lower (by omega : 37 < b) hL hb ho hprime
  let i := Nat.log 2 w
  have hl : 2^i ≤ w := Nat.pow_log_le_self _ (by omega)
  have hu : w < 2^(i+1) := Nat.lt_pow_succ_log_self (by decide : 1 < 2) _
  have hi : 3 ≤ i := by
    by_contra! h
    have := Nat.pow_le_pow_right (by decide : 0 < 2) (show i+1 ≤ 3 by omega)
    omega
  refine ⟨i,hi,?_,?_⟩
  · by_contra! h
    exact hn (close_power hb ho hprime hb' hi h (by omega))
  · by_contra! h
    exact hn (close_power hb ho hprime hb' (i := i+1) (by omega) (by omega) h)

theorem nonresidue_lower (hb : b-1 = 2^v*w) (ho : Odd w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime) (hb' : L+2 < b)
    (hn : ¬Plus w) (hL : 35 ≤ L) : 3*(L+2) < w := by
  obtain ⟨i,_,h1,h2⟩ := between_powers hb ho hprime hb' hn hL
  rw [pow_succ] at h2
  omega

theorem residue_restriction {u E : ℕ} (hb : b-1 = 2^v*w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hb' : 8*L < b) (hw : w = 2*u+1) (hu : L < u) (hu' : u+32*E ≤ 2*L)
    (hL : 35 ≤ L) (he : 8*L ≤ 2^E)
    (hv : u ≤ v) (hv' : v ≤ E*L) :
    w%8 = 5 ∧ Odd (v/u) := by
  have hwid : u < 2*L := by
    have he0 : E ≠ 0 := by intro h; rw [h,pow_zero] at he; omega
    omega
  have ho := odd_successor_wide hb hprime hb' hw hwid hL
  obtain ⟨hr,hr'⟩ := remainder_wide hb hprime hu hwid hb' hw ho hL
  let t := v/u
  let r := v%u
  have hdiv : v = t*u+r := by rw [Nat.mul_comm t]; exact (Nat.div_add_mod v u).symm
  have ht : 0 < t := Nat.div_pos hv (by omega)
  have ht' : t ≤ E := by
    apply Nat.le_of_mul_le_mul_right _ (show 0 < u by omega)
    exact (show t*u ≤ E*L by omega).trans (Nat.mul_le_mul_left E hu.le)
  change r+L < u at hr'
  obtain ⟨k,hk,hk',hlo,hhi⟩ := dyadic (X := r+16*E) ht ht' (by omega) (by omega)
  have h2 := Nat.le_mul_of_pos_left (2^k) ht
  have hn : ¬ (Plus w ∨ Even t) := by
    intro ht0
    apply plus_slot_wide hb hprime hu hwid hb' hw (k := k) (t := t) (by omega) (by omega) ht0
    · rw [Nat.mul_add]; omega
    · rw [Nat.mul_add]; omega

  push Not at hn
  refine ⟨?_,hn.2⟩
  have hh := Nat.odd_iff.mp ho
  have hh' := hn.1
  unfold Plus at hh'
  omega

theorem near_four {E : ℕ} (hb : b-1 = 2^v*w) (ho : Odd w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hL : 35 ≤ L) (hm : 2*L ≤ m) (hm' : 2*m ≤ E*L)
    (hsize : 64*E ≤ L) (hpow : 8*L ≤ 2^E)
    (hlo : 2^m < b) (hhi : b < (2^m)^2) (hsmall : w+64*E ≤ 4*L+1) :
    w%8 = 5 ∧ Odd (v/(w/2)) ∧
    ∃ i : ℕ, 3 ≤ i ∧ 2^i+(L+2) < w ∧ w+(L+2) < 2^(i+1) := by
  have hb' : 8*L < b := hpow.trans_lt
    ((Nat.pow_le_pow_right (by decide : 0 < 2) (show E ≤ m by omega)).trans_lt hlo)
  have hw0 := odd_part_lower (by omega : 37 < b) (by omega) hb ho hprime
  have hva : v < 2*m := by
    have hh := Nat.le_mul_of_pos_right (2^v) (show 0 < w by omega)
    rw [← pow_mul,Nat.mul_comm m] at hhi
    exact (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp (by omega)
  have hvb : m ≤ v+E := by
    apply (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
    rw [pow_add]
    exact (show 2^m ≤ 2^v*w by omega).trans (Nat.mul_le_mul_left _ (by omega))
  obtain ⟨u,hw⟩ := ho
  obtain ⟨h5,ht⟩ := residue_restriction hb hprime hb' hw (by omega) (by omega : u+32*E ≤ 2*L)
    hL hpow (by omega) (hva.le.trans hm')
  rw [show w/2 = u by omega]
  exact ⟨h5,ht,between_powers hb ⟨u,hw⟩ hprime (by omega) (by unfold Plus;omega) hL⟩

theorem dyadic_lower {E n : ℕ} (hb : b-1 = 2^v*w) (ho : Odd w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hL : 35 ≤ L) (hm : 2*L ≤ m) (hm' : 2*m ≤ E*L)
    (hsize : 64*E ≤ L) (hpow : 8*L ≤ 2^E)
    (hlo : 2^m < b) (hhi : b < (2^m)^2) (hn : 2^n ≤ 2*(L+2))
    (hsmall : w+64*E ≤ 4*L+1) :
    2^(n+1)+(L+2) < w := by
  obtain ⟨_,_,i,_,h1,h2⟩ := near_four hb ho hprime hL hm hm' hsize hpow hlo hhi hsmall
  rw [pow_succ] at h2
  have hi := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp (show 2^n < 2^i by omega)
  have := Nat.pow_le_pow_right (by decide : 0 < 2) hi
  omega

/-- Uniform in m, including m growing quadratically in L. -/
theorem triple (hb : b-1 = 2^v*w) (ho : Odd w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hL : 2048 ≤ L) (hm : 2*L ≤ m) (hm' : 2*m ≤ (L/64)*L)
    (hlo : 2^m < b) (hhi : b < (2^m)^2) :
    3*L+1 < w := by
  let E := L/64
  have he : 32 ≤ E := by unfold E; omega
  have hsize : 64*E ≤ L := Nat.mul_div_le _ _
  have hsize' : L < 64*(E+1) := Nat.lt_mul_div_succ L (by decide : 0 < 64)
  have hpow : 8*L ≤ 2^E := by
    apply le_trans _ (pow_large he)
    nlinarith only [he,hsize']
  by_contra! hsmall
  obtain ⟨_,_,i,_,h1,h2⟩ := near_four hb ho hprime (by omega) hm hm' hsize hpow hlo hhi (by omega)
  rw [pow_succ] at h2
  omega

/-- The original covering congruence for a long enough terminal run. -/
theorem cover_triple {m s D A : ℕ}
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
    2048 ≤ d → 2*m ≤ (d/64)*d → w ≤ 3*d+1 →
    Covered D (2^m) b R := by
  intro X R c d hend hcard hnest hL hcost hsmall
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
  exact (triple hbw ho hprime hL hdm hcost hbM htop').not_ge hsmall

/-- For every fixed K the length threshold is linear in K. -/
theorem pure_triple {K m s D A : ℕ} (hK : 512*K ≤ s)
    (hs : 2048 ≤ s) (hm : m ≤ 4*K*s)
    (hpow : 2^s ≤ D) (hsize : 2^s*D < 2^m) (hA : A < D)
    (hb : b.Prime) (hbM : 2^m < b)
    (hbound : D*b < (2^m)^2+2^m) (htop : D*b-A < (2^m)^2)
    (hbw : b-1 = 2^v*w) (ho : Odd w) (hsmall : w ≤ 3*s+1) :
    let X := fun i : ℕ => (fun x => x - Nat.gcd D x)^[i] A
    let R := (Finset.Iic s).image X
    let c := fun i : ℕ => Nat.gcd D (X (i+1)) / Nat.gcd D (X i)
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    (∀ i < s, c i = 2) → Covered D (2^m) b R := by
  intro X R c hend hcard hnest hall
  have hr (i : ℕ) (hi : i ≤ s) : run c i = i := by
    induction i with
    | zero => rfl
    | succ i ih => rw [run,ite_eq_left (hall i hi),ih (by omega)]
  apply cover_triple hpow hsize hA hb hbM hbound htop hbw ho hend hcard hnest
  · change 2048 ≤ run c s
    rw [hr s le_rfl]
    exact hs
  · change 2*m ≤ (run c s/64)*run c s
    rw [hr s le_rfl]
    have hh : 8*K ≤ s/64 := by omega
    exact le_trans (show 2*m ≤ 8*K*s by nlinarith only [hm]) (Nat.mul_le_mul_right _ hh)
  · change w ≤ 3*run c s+1
    rw [hr s le_rfl]
    exact hsmall

#print axioms between_powers
#print axioms nonresidue_lower
#print axioms near_four
#print axioms dyadic_lower
#print axioms triple
#print axioms cover_triple
#print axioms pure_triple
end OrbitChain.Window
