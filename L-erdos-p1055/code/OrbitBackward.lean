import OrbitSweep
import Mathlib.FieldTheory.Finite.Basic

/- A test with a modulus chosen from the odd part of b-1.
   The modulus need not be prime. -/
namespace OrbitChain.Contact

variable {b v w L q d k : ℕ}

theorem negative_shift (hb : b-1 = 2^v * w)
    (hprime : ∀ j ≤ L, (1 + 2^j * (b-1)).Prime)
    (hq : 1 < q) (hqb : q < b) (hd : 0 < d) (hL : d ≤ L+1)
    (hper : 2^d ≡ 1 [MOD q]) (i : ℕ) : ¬ q ∣ w+2^i := by
  intro hdiv
  let j := (d - (v+i)%d)%d
  have hj : j ≤ L := by have : j < d := Nat.mod_lt _ hd; omega
  have h0 : d ∣ j+v+i := by
    have hu := Nat.mod_lt (v+i) hd
    apply Nat.modEq_zero_iff_dvd.mp
    rw [Nat.add_assoc]
    apply ((Nat.mod_modEq _ d).add (Nat.mod_modEq (v+i) d).symm).trans
    rw [Nat.sub_add_cancel hu.le]
    exact Nat.modEq_zero_iff_dvd.mpr (dvd_refl _)
  have he : 2^(j+v+i) ≡ 1 [MOD q] := by
    obtain ⟨a,ha⟩ := h0
    rw [ha,pow_mul]
    simpa only [one_pow] using hper.pow a
  have hx : q ∣ 1+2^j*(b-1) := by
    rw [hb,← Nat.mul_assoc,← pow_add]
    apply Nat.modEq_zero_iff_dvd.mp
    apply (he.symm.add_right _).trans
    rw [pow_add _ (j+v), ← Nat.mul_add, Nat.add_comm (2^i)]
    exact Nat.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_right hdiv _)
  have hu := Nat.le_mul_of_pos_left (b-1) (Nat.two_pow_pos j)
  rcases (hprime _ hj).eq_one_or_self_of_dvd q hx with h|h <;> omega

theorem backward_rough (hb : b-1 = 2^v * w)
    (hprime : ∀ j ≤ L, (1 + 2^j * (b-1)).Prime)
    (hp : q.Prime) (hq : 2 < q) (hqb : q < b) (hl : q ≤ L+2)
    (i : ℕ) : ¬ q ∣ w+2^i := by
  have hc : Nat.Coprime 2 q := (Nat.coprime_primes Nat.prime_two hp).mpr (by omega)
  exact negative_shift hb hprime hp.one_lt hqb (d := q-1) (by omega)
    (by omega) (Nat.ModEq.pow_card_sub_one_eq_one hp hc) i

theorem square_period (t : ℕ) : 2^(2*t) ≡ 1 [MOD 2^t+1] := by
  rw [two_mul,pow_add]
  apply Nat.ModEq.add_right_cancel' (2^t)
  rw [← Nat.mul_succ,Nat.add_comm 1]
  exact (Nat.modEq_zero_iff_dvd.mpr (dvd_mul_left _ _)).trans
    (Nat.modEq_zero_iff_dvd.mpr (dvd_refl _)).symm

theorem plus_factor {t : ℕ} (a : ℕ) :
    2^t+1 ∣ 2^(t*(2*a+1))+1 := by
  have hh : 2^(t*(2*a+1)) ≡ 2^t [MOD 2^t+1] := by
    rw [show t*(2*a+1) = 2*t*a + t by ring,pow_add,pow_mul]
    simpa only [one_pow,one_mul] using ((square_period t).pow a).mul_right (2^t)
  exact Nat.modEq_zero_iff_dvd.mp ((hh.add_right 1).trans
    (Nat.modEq_zero_iff_dvd.mpr (dvd_refl _)))

/-- For every odd divisor of the length of the binary run, the
    complementary factor must exceed half the prime-run length. -/
theorem one_block_period {t a : ℕ} (hsize : 3 < b)
    (hb : b-1 = 2^v * (2^k-1))
    (hprime : ∀ j ≤ L, (1 + 2^j * (b-1)).Prime)
    (hk : k = t*(2*a+1)) (ha : 0 < a) : L+1 < 2*t := by
  have ht : 0 < t := by
    by_contra! h
    have hz : k = 0 := by simp [hk, show t=0 by omega]
    simp [hz] at hb
    omega
  have htk : t < k := by rw [hk]; nlinarith
  have hq : 2^t+1 < b := by
    have h1 := Nat.pow_le_pow_right (by decide : 0 < 2) (show t+1 ≤ k by omega)
    rw [pow_succ] at h1
    have h2 := Nat.pow_le_pow_right (by decide : 0 < 2) ht
    have h3 := Nat.le_mul_of_pos_left (2^k-1) (Nat.two_pow_pos v)
    omega
  by_contra! h
  have hd := negative_shift hb hprime (q := 2^t+1) (by have := Nat.two_pow_pos t; omega)
    hq (by omega : 0 < 2*t) h (square_period t) 1
  apply hd
  rw [show 2^k-1+2^1 = 2^k+1 by have := Nat.two_pow_pos k; omega,hk]
  exact plus_factor a

theorem period_dvd {p : ℕ} (hp : p.Prime) (hp2 : 2 < p)
    (hc : ∀ i : Fin (p-1), 2^i.val % p = 1 → i.val = 0)
    (hb : b-1 = 2^v * (2^k-1)) (hd : p ∣ b-1) : p-1 ∣ k := by
  have h2 : Nat.Coprime 2 p := (Nat.coprime_primes Nat.prime_two hp).mpr (by omega)
  rw [hb] at hd
  have h1 := (h2.pow_left v).symm.dvd_of_dvd_mul_left hd
  have h : 2^k ≡ 1 [MOD p] := ((Nat.modEq_iff_dvd'
    (show 1 ≤ 2^k from Nat.two_pow_pos k)).mpr h1).symm
  have he : 2^k ≡ 2^(k%(p-1)) [MOD p] := by
    conv => lhs; rw [← Nat.div_add_mod k (p-1), pow_add,pow_mul]
    simpa only [one_pow,one_mul] using
      (((Nat.ModEq.pow_card_sub_one_eq_one hp h2).pow (k/(p-1))).mul_right (2^(k%(p-1))))
  apply Nat.dvd_iff_mod_eq_zero.mpr
  apply hc ⟨k%(p-1),Nat.mod_lt _ (by omega)⟩
  exact (show 2^(k%(p-1))%p = 1%p from he.symm.trans h).trans (Nat.mod_eq_of_lt hp.one_lt)

theorem one_block_length (hsize : 37 < b) (hL : 35 ≤ L)
    (hb : b-1 = 2^v * (2^k-1))
    (hprime : ∀ j ≤ L, (1 + 2^j * (b-1)).Prime) :
    315*(L+1) < 2*k := by
  have h0 := terminal35 hsize hL hprime
  have h11 : 10 ∣ k := period_dvd (p := 11) (by decide) (by decide)
    (by decide +kernel) hb (dvd_trans (by decide : 11 ∣ 87460230) h0)
  have h19 : 18 ∣ k := period_dvd (p := 19) (by decide) (by decide)
    (by decide +kernel) hb (dvd_trans (by decide : 19 ∣ 87460230) h0)
  have h29 : 28 ∣ k := period_dvd (p := 29) (by decide) (by decide)
    (by decide +kernel) hb (dvd_trans (by decide : 29 ∣ 87460230) h0)
  have h315 : 315 ∣ k := by omega
  obtain ⟨t,ht⟩ := h315
  have := one_block_period (t := t) (a := 157) (by omega) hb hprime (by omega) (by decide)
  omega

/-- A short primitive-root certificate also verifies the whole sweep. -/
theorem sweep_of_order {p : ℕ} (hp : p.Prime) (hp2 : 2 < p)
    (hc : ∀ i : Fin (p-1), 2^i.val % p = 1 → i.val = 0) : Sweep p := by
  intro r hr
  have hn : ¬ p ∣ r.val := fun h =>
    (Nat.not_le_of_lt r.isLt) (Nat.le_of_dvd (Nat.pos_of_ne_zero hr) h)
  have hc2 : p.Coprime 2 := (Nat.coprime_primes hp Nat.prime_two).mpr (by omega)
  let f := fun i : ℕ => 2^i * r.val % p
  let S := Finset.range (p-1)
  have hsub : S.image f ⊆ Finset.Ico 1 p := by
    intro x hx
    obtain ⟨i,_,rfl⟩ := Finset.mem_image.mp hx
    have hu := Nat.mod_lt (2^i*r.val) hp.pos
    have hne : ¬ p ∣ 2^i*r.val := fun h =>
      (hp.coprime_iff_not_dvd.mp (hc2.pow_right i)) ((hp.dvd_mul.mp h).resolve_right hn)
    rw [Nat.dvd_iff_mod_eq_zero] at hne
    exact Finset.mem_Ico.mpr ⟨by unfold f; omega,hu⟩
  have hlt (i j : ℕ) (hij : i < j) (hj : j < p-1) (he : f i = f j) : False := by
    have he' : 2^i ≡ 2^j [MOD p] :=
      Nat.ModEq.cancel_right_of_coprime (hp.coprime_iff_not_dvd.mpr hn) he
    have he'' : 2^(j-i) ≡ 1 [MOD p] := by
      apply Nat.ModEq.cancel_left_of_coprime (hc2.pow_right i)
      rw [← pow_add,Nat.add_sub_of_le hij.le,mul_one]
      exact he'.symm
    have hh := hc ⟨j-i,by omega⟩ ((show 2^(j-i)%p = 1%p from he'').trans
      (Nat.mod_eq_of_lt hp.one_lt))
    change j-i = 0 at hh
    omega
  have hi : Set.InjOn f (↑S : Set ℕ) := by
    intro i hi j hj he
    have h1 := Finset.mem_range.mp hi
    have h2 := Finset.mem_range.mp hj
    rcases lt_trichotomy i j with ht|ht|ht
    · exact (hlt i j ht h2 he).elim
    · exact ht
    · exact (hlt j i ht h1 he.symm).elim
  have he : S.image f = Finset.Ico 1 p := Finset.eq_of_subset_of_card_le hsub (by
    rw [Finset.card_image_iff.mpr hi,Nat.card_Ico, Finset.card_range])
  have hmem : p-1 ∈ S.image f := he.symm ▸ (Finset.mem_Ico.mpr (by omega))
  obtain ⟨i,hii,hei⟩ := Finset.mem_image.mp hmem
  refine ⟨⟨i,Finset.mem_range.mp hii⟩,?_⟩
  apply Nat.modEq_zero_iff_dvd.mp
  apply ((Nat.mod_modEq _ p).symm.add_left 1).trans
  change 1 + f i ≡ 0 [MOD p]
  rw [hei,show 1+(p-1) = p by omega]
  exact Nat.modEq_zero_iff_dvd.mpr (dvd_refl _)

theorem force_period {p : ℕ} (hp : p.Prime) (hp2 : 2 < p)
    (hc : ∀ i : Fin (p-1), 2^i.val % p = 1 → i.val = 0)
    (hpb : p < b) (hL : p ≤ L+2)
    (hb : b-1 = 2^v * (2^k-1))
    (hprime : ∀ j ≤ L, (1 + 2^j * (b-1)).Prime) : p-1 ∣ k :=
  period_dvd hp hp2 hc hb
    (sweep_dvd hp.one_lt hpb (sweep_of_order hp hp2 hc) hL hprime)

/- Large odd part forced by primes through 197. -/
set_option maxRecDepth 4096 in
set_option maxHeartbeats 3000000 in
theorem one_block_large (hsize : 197 < b) (hL : 195 ≤ L)
    (hb : b-1 = 2^v * (2^k-1))
    (hprime : ∀ j ≤ L, (1 + 2^j * (b-1)).Prime) :
    2912077250344837575*(L+1) < 2*k := by
  have hL2 : 197 ≤ L+2 := by omega
  have h11 : 10 ∣ k := force_period (p := 11) (by decide) (by decide)
    (by decide +kernel) (lt_of_le_of_lt (by decide) hsize) (le_trans (by decide) hL2) hb hprime
  have h19 : 18 ∣ k := force_period (p := 19) (by decide) (by decide)
    (by decide +kernel) (lt_of_le_of_lt (by decide) hsize) (le_trans (by decide) hL2) hb hprime
  have h29 : 28 ∣ k := force_period (p := 29) (by decide) (by decide)
    (by decide +kernel) (lt_of_le_of_lt (by decide) hsize) (le_trans (by decide) hL2) hb hprime
  have h53 : 52 ∣ k := force_period (p := 53) (by decide) (by decide)
    (by decide +kernel) (lt_of_le_of_lt (by decide) hsize) (le_trans (by decide) hL2) hb hprime
  have h59 : 58 ∣ k := force_period (p := 59) (by decide) (by decide)
    (by decide +kernel) (lt_of_le_of_lt (by decide) hsize) (le_trans (by decide) hL2) hb hprime
  have h67 : 66 ∣ k := force_period (p := 67) (by decide) (by decide)
    (by decide +kernel) (lt_of_le_of_lt (by decide) hsize) (le_trans (by decide) hL2) hb hprime
  have h83 : 82 ∣ k := force_period (p := 83) (by decide) (by decide)
    (by decide +kernel) (lt_of_le_of_lt (by decide) hsize) (le_trans (by decide) hL2) hb hprime
  have h101 : 100 ∣ k := force_period (p := 101) (by decide) (by decide)
    (by decide +kernel) (lt_of_le_of_lt (by decide) hsize) (le_trans (by decide) hL2) hb hprime
  have h107 : 106 ∣ k := force_period (p := 107) (by decide) (by decide)
    (by decide +kernel) (lt_of_le_of_lt (by decide) hsize) (le_trans (by decide) hL2) hb hprime
  have h139 : 138 ∣ k := force_period (p := 139) (by decide) (by decide)
    (by decide +kernel) (lt_of_le_of_lt (by decide) hsize) (le_trans (by decide) hL2) hb hprime
  have h149 : 148 ∣ k := force_period (p := 149) (by decide) (by decide)
    (by decide +kernel) (lt_of_le_of_lt (by decide) hsize) (le_trans (by decide) hL2) hb hprime
  have h163 : 162 ∣ k := force_period (p := 163) (by decide) (by decide)
    (by decide +kernel) (lt_of_le_of_lt (by decide) hsize) (le_trans (by decide) hL2) hb hprime
  have h173 : 172 ∣ k := force_period (p := 173) (by decide) (by decide)
    (by decide +kernel) (lt_of_le_of_lt (by decide) hsize) (le_trans (by decide) hL2) hb hprime
  have h179 : 178 ∣ k := force_period (p := 179) (by decide) (by decide)
    (by decide +kernel) (lt_of_le_of_lt (by decide) hsize) (le_trans (by decide) hL2) hb hprime
  have h197 : 196 ∣ k := force_period (p := 197) (by decide) (by decide)
    (by decide +kernel) (lt_of_le_of_lt (by decide) hsize) (le_trans (by decide) hL2) hb hprime
  have hd : 2912077250344837575 ∣ k :=
    dvd_trans (by decide : 2912077250344837575 ∣ 11648309001379350300)
      (Nat.lcm_dvd
        (Nat.lcm_dvd (Nat.lcm_dvd (Nat.lcm_dvd h11 h19) (Nat.lcm_dvd h29 h53))
          (Nat.lcm_dvd (Nat.lcm_dvd h59 h67) (Nat.lcm_dvd h83 h101)))
        (Nat.lcm_dvd (Nat.lcm_dvd (Nat.lcm_dvd h107 h139) (Nat.lcm_dvd h149 h163))
          (Nat.lcm_dvd (Nat.lcm_dvd h173 h179) h197)))
  clear h11 h19 h29 h53 h59 h67 h83 h101 h107 h139 h149 h163 h173 h179 h197
  obtain ⟨t,ht⟩ := hd
  have := one_block_period (t := t) (a := 1456038625172418787)
    (by omega) hb hprime (by omega) (by decide)
  omega

/-- If the odd part w of b-1 has w+1 = 2^k h with h odd,
    then h must have a prime divisor larger than L+2. -/
theorem successor_factor {m h : ℕ} (hsize : 197 < b) (hL : 195 ≤ L)
    (hv : 0 < v) (htop : b < 2^(2*m)) (hbudget : 4*m ≤ 2912077250344837575*(L+1))
    (hb : b-1 = 2^v * w) (hw : w+1 = 2^k*h) (ho : Odd h)
    (hprime : ∀ j ≤ L, (1 + 2^j * (b-1)).Prime) :
    ∃ p, p.Prime ∧ p ∣ h ∧ L+2 < p := by
  have hwlt : w+1 ≤ b := by
    have := Nat.le_mul_of_pos_left w (Nat.two_pow_pos v)
    omega
  have hn : h ≠ 1 := by
    intro he
    rw [he,mul_one] at hw
    have hk : k < 2*m := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
      (by rw [← hw]; omega)
    have hlen := one_block_large hsize hL (v := v) (k := k)
      (by rw [← hw,Nat.add_sub_cancel,hb]) hprime
    omega
  obtain ⟨p,hp,hd⟩ := Nat.exists_prime_and_dvd hn
  refine ⟨p,hp,hd,?_⟩
  have hp2 := hp.two_le
  have hpne : p ≠ 2 := fun he => ho.not_two_dvd_nat (he ▸ hd)
  have hlb : p < b := by
    have hu := Nat.le_of_dvd (show 0 < w+1 by omega)
      (show p ∣ w+1 by rw [hw]; exact dvd_mul_of_dvd_right hd _)
    have h2 := Nat.mul_le_mul_right w (Nat.pow_le_pow_right (by decide : 0 < 2) hv)
    rw [pow_one] at h2
    omega
  by_contra! h
  have hdiv : p ∣ w+2^0 := by rw [pow_zero,hw]; exact dvd_mul_of_dvd_right hd _
  exact backward_rough hb hprime hp (by omega) (by omega) h 0 hdiv

/-- A direct covering criterion for the original orbit. The odd part
    of w+1 may be one, or it may have a small prime divisor. -/
theorem cover_of_successor {m s D A h : ℕ}
    (hs : 197 ≤ 2^m) (hv : 0 < v) (hbw : b-1 = 2^v*w)
    (hw : w+1 = 2^k*h) (ho : Odd h)
    (hsize : 2^s*D < 2^m) (hA : A < D) (hb : b.Prime) (hbM : 2^m < b)
    (hbound : D*b < (2^m)^2+2^m) (htop : D*b-A < (2^m)^2) :
    let X := fun i : ℕ => (fun x => x - Nat.gcd D x)^[i] A
    let R := (Finset.Iic s).image X
    let c := fun i : ℕ => Nat.gcd D (X (i+1)) / Nat.gcd D (X i)
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    195 ≤ run c s → 4*m ≤ 2912077250344837575*(run c s+1) →
    (h ≤ run c s+2 ∨ (∃ p, p.Prime ∧ p ∣ h ∧ p ≤ run c s+2)) →
    Covered D (2^m) b R := by
  intro X R c hend hcard hnest hL hcost hsmall
  by_contra miss
  obtain ⟨u,a,he,_,hb',hu,ha,_⟩ :=
    chain_of_miss_ratios (by omega) hsize hA hb hbM hbound htop hend hcard hnest miss
  change a = c at he
  rw [he] at ha
  have hp (i : ℕ) (hi : i ≤ s) : 7 < u i ∧ (u i).Prime :=
    ⟨lt_trans (by omega) (hu i hi).1,(hu i hi).2.2⟩
  have hprime (j : ℕ) (hj : j ≤ run c s) : (1 + 2^j * (b-1)).Prime := by
    rw [← hb', ← run_value hp ha j hj]
    exact (hu _ (Nat.sub_le _ _)).2.2
  have htop' : b < 2^(2*m) := by
    rw [Nat.mul_comm 2 m,pow_mul,← hb']
    exact (hu s le_rfl).2.1
  rcases hsmall with hsmall|⟨p,hp',hd,hl⟩
  · obtain ⟨p,_,hd,hl⟩ := successor_factor (hs.trans_lt hbM) hL hv htop' hcost hbw hw ho hprime
    have := Nat.le_of_dvd (show 0 < h from by have := Nat.odd_iff.mp ho; omega) hd
    omega
  · have hp2 := hp'.two_le
    have hpne : p ≠ 2 := fun he => ho.not_two_dvd_nat (he ▸ hd)
    have hdiv : p ∣ w+2^0 := by rw [pow_zero,hw]; exact dvd_mul_of_dvd_right hd _
    have hlb : p < b := by
      have hh := Nat.le_of_dvd (show 0 < w+2^0 by omega) hdiv
      have h2 := Nat.mul_le_mul_right w (Nat.pow_le_pow_right (by decide : 0 < 2) hv)
      rw [pow_one] at h2
      omega
    exact backward_rough hbw hprime hp' (by omega) hlb hl 0 hdiv

/-- Specialization to a pure doubling word, with the original bound m ≤ 4Ks. -/
theorem pure_successor {K m s D A h : ℕ}
    (hK : K ≤ 182004828146552348) (hm : m ≤ 4*K*s)
    (hs : 195 ≤ s) (hv : 0 < v) (hbw : b-1 = 2^v*w)
    (hw : w+1 = 2^k*h) (ho : Odd h)
    (hsize : 2^s*D < 2^m) (hA : A < D) (hb : b.Prime) (hbM : 2^m < b)
    (hbound : D*b < (2^m)^2+2^m) (htop : D*b-A < (2^m)^2) :
    let X := fun i : ℕ => (fun x => x - Nat.gcd D x)^[i] A
    let R := (Finset.Iic s).image X
    let c := fun i : ℕ => Nat.gcd D (X (i+1)) / Nat.gcd D (X i)
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    (∀ i < s, c i = 2) →
    (h ≤ s+2 ∨ (∃ p, p.Prime ∧ p ∣ h ∧ p ≤ s+2)) →
    Covered D (2^m) b R := by
  intro X R c hend hcard hnest hall hsmall
  have hr (i : ℕ) (hi : i ≤ s) : run c i = i := by
    induction i with
    | zero => rfl
    | succ i ih => rw [run,ite_eq_left (hall i hi),ih (by omega)]
  have hM : 197 ≤ 2^m := by
    have h1 := Nat.le_mul_of_pos_right (2^s) (show 0 < D by omega)
    have h2 := Nat.lt_two_pow_self (n := s)
    omega
  have hprod := Nat.mul_le_mul_right s (show 4*K ≤ 728019312586209392 by omega)
  apply cover_of_successor hM hv hbw hw ho hsize hA hb hbM hbound htop hend hcard hnest
  · change 195 ≤ run c s
    rw [hr s le_rfl]
    exact hs
  · change 4*m ≤ 2912077250344837575*(run c s+1)
    rw [hr s le_rfl]
    omega
  · change h ≤ run c s + 2 ∨ ∃ p, p.Prime ∧ p ∣ h ∧ p ≤ run c s + 2
    rw [hr s le_rfl]
    exact hsmall

/-- No upper bound on the size of the terminal or on K is needed here. -/
theorem odd_part_lower (hsize : 37 < b) (hL : 35 ≤ L)
    (hb : b-1 = 2^v*w) (hw : Odd w)
    (hprime : ∀ j ≤ L, (1 + 2^j * (b-1)).Prime) : 2*L+5 ≤ w := by
  by_contra! hsmall
  obtain ⟨k,h,ho,he⟩ := Nat.exists_eq_two_pow_mul_odd (show w+1 ≠ 0 by omega)
  have hk : 0 < k := by
    have := Nat.odd_iff.mp hw
    have := Nat.odd_iff.mp ho
    by_contra! hz
    rw [show k = 0 by omega,pow_zero,one_mul] at he
    omega
  by_cases hh : h = 1
  · rw [hh,mul_one] at he
    have hu := Nat.lt_two_pow_self (n := k)
    have hlen := one_block_length hsize hL (v := v) (k := k)
      (by rw [← he,Nat.add_sub_cancel,hb]) hprime
    omega
  obtain ⟨p,hp,hd⟩ := Nat.exists_prime_and_dvd hh
  have hp2 := hp.two_le
  have hpne : p ≠ 2 := fun he => ho.not_two_dvd_nat (he ▸ hd)
  have hdiv : p ∣ w+2^0 := by rw [pow_zero,he]; exact dvd_mul_of_dvd_right hd _
  have hle := Nat.le_of_dvd (show 0 < h by have := Nat.odd_iff.mp ho; omega) hd
  have h2 := Nat.mul_le_mul_right h (Nat.pow_le_pow_right (by decide : 0 < 2) hk)
  have h3 := Nat.le_mul_of_pos_left w (Nat.two_pow_pos v)
  rw [pow_one] at h2
  exact backward_rough hb hprime hp (by omega) (by omega) (by omega) 0 hdiv

#print axioms odd_part_lower
#print axioms pure_successor
#print axioms backward_rough
#print axioms one_block_period
#print axioms one_block_length
#print axioms one_block_large
#print axioms successor_factor
#print axioms cover_of_successor
end OrbitChain.Contact
