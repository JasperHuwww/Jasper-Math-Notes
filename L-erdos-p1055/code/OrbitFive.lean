import OrbitFiveResidue

/- A universal witness of divisibility for a chain based on five powers.
   Only fourteen full-order primes and five further periods are used. -/
namespace OrbitChain.Contact.Five

variable {b n p d L : ℕ}

def Avoid (n : ℕ) := ∀ p : ℕ, p.Prime → 2 < p → p ≤ 1873 →
    ∀ j ≤ 935, ¬p ∣ 1+2^j*n

theorem force (h : Avoid n) (hp : p.Prime) (hp2 : 2 < p) (hmax : p ≤ 661)
    (ht : ∀ i : Fin (p-1), 2^i.val%p = 1 → i.val = 0) : p ∣ n := by
  by_contra hn
  obtain ⟨j,hj⟩ := sweep_of_order hp hp2 ht ⟨n%p,Nat.mod_lt _ (by omega)⟩
    (fun h => hn (Nat.dvd_iff_mod_eq_zero.mpr h))
  have hd := (((Nat.mod_modEq n p).mul_left (2^j.val)).add_left 1).dvd_iff (dvd_refl _)
  exact h p hp hp2 (by omega) j.val (by have := j.isLt; omega) (hd.mp hj)

set_option maxHeartbeats 6000000 in
set_option maxRecDepth 8192 in
theorem all_forced (h : Avoid n) : R ∣ n := by
  have h3 := force h (p := 3) (by decide +kernel) (by decide) (by decide) (by decide +kernel)
  have h5 := force h (p := 5) (by decide +kernel) (by decide) (by decide) (by decide +kernel)
  have h13 := force h (p := 13) (by decide +kernel) (by decide) (by decide) (by decide +kernel)
  have h11 := force h (p := 11) (by decide +kernel) (by decide) (by decide) (by decide +kernel)
  have h61 := force h (p := 61) (by decide +kernel) (by decide) (by decide) (by decide +kernel)
  have h19 := force h (p := 19) (by decide +kernel) (by decide) (by decide) (by decide +kernel)
  have h181 := force h (p := 181) (by decide +kernel) (by decide) (by decide) (by decide +kernel)
  have h29 := force h (p := 29) (by decide +kernel) (by decide) (by decide) (by decide +kernel)
  have h211 := force h (p := 211) (by decide +kernel) (by decide) (by decide) (by decide +kernel)
  have h421 := force h (p := 421) (by decide +kernel) (by decide) (by decide) (by decide +kernel)
  have h67 := force h (p := 67) (by decide +kernel) (by decide) (by decide) (by decide +kernel)
  have h661 := force h (p := 661) (by decide +kernel) (by decide) (by decide) (by decide +kernel)
  have h53 := force h (p := 53) (by decide +kernel) (by decide) (by decide) (by decide +kernel)
  have h131 := force h (p := 131) (by decide +kernel) (by decide) (by decide) (by decide +kernel)
  have z : 3 ∣ n := h3
  have z : 15 ∣ n := (by decide : Nat.Coprime 3 5).mul_dvd_of_dvd_of_dvd z h5
  have z : 195 ∣ n := (by decide : Nat.Coprime 15 13).mul_dvd_of_dvd_of_dvd z h13
  have z : 2145 ∣ n := (by decide : Nat.Coprime 195 11).mul_dvd_of_dvd_of_dvd z h11
  have z : 130845 ∣ n := (by decide : Nat.Coprime 2145 61).mul_dvd_of_dvd_of_dvd z h61
  have z : 2486055 ∣ n := (by decide : Nat.Coprime 130845 19).mul_dvd_of_dvd_of_dvd z h19
  have z : 449975955 ∣ n := (by decide : Nat.Coprime 2486055 181).mul_dvd_of_dvd_of_dvd z h181
  have z : 13049302695 ∣ n := (by decide : Nat.Coprime 449975955 29).mul_dvd_of_dvd_of_dvd z h29
  have z : 2753402868645 ∣ n := (by decide : Nat.Coprime 13049302695 211).mul_dvd_of_dvd_of_dvd z h211
  have z : 1159182607699545 ∣ n := (by decide : Nat.Coprime 2753402868645 421).mul_dvd_of_dvd_of_dvd z h421
  have z : 77665234715869515 ∣ n := (by decide : Nat.Coprime 1159182607699545 67).mul_dvd_of_dvd_of_dvd z h67
  have z : 51336720147189749415 ∣ n := (by decide : Nat.Coprime 77665234715869515 661).mul_dvd_of_dvd_of_dvd z h661
  have z : 2720846167801056718995 ∣ n := (by decide : Nat.Coprime 51336720147189749415 53).mul_dvd_of_dvd_of_dvd z h53
  have z : 356430847981938430188345 ∣ n := (by decide : Nat.Coprime 2720846167801056718995 131).mul_dvd_of_dvd_of_dvd z h131
  exact z

theorem shift_test (h : Avoid n) (hp : p.Prime) (hp2 : 2 < p) (hb : p ≤ 1873)
    (hd : 0 < d) (hd' : d ≤ 936) (hper : 2^d ≡ 1 [MOD p]) (i : ℕ) :
    ¬p ∣ n+2^i := by
  intro hi
  let j := (d - i%d)%d
  have hj : j < d := Nat.mod_lt _ hd
  have h0 : d ∣ j+i := by
    apply Nat.modEq_zero_iff_dvd.mp
    apply ((Nat.mod_modEq _ d).add (Nat.mod_modEq i d).symm).trans
    rw [Nat.sub_add_cancel (Nat.mod_lt i hd).le]
    exact Nat.modEq_zero_iff_dvd.mpr (dvd_refl _)
  have he : 2^(j+i) ≡ 1 [MOD p] := by
    obtain ⟨t,ht⟩ := h0
    rw [ht,pow_mul]
    simpa only [one_pow] using hper.pow t
  apply h p hp hp2 hb j (by omega)
  apply Nat.modEq_zero_iff_dvd.mp
  apply (he.symm.add_right _).trans
  rw [pow_add,← Nat.mul_add,Nat.add_comm (2^i)]
  exact Nat.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_right hi _)

set_option maxRecDepth 8192 in
theorem to_clear (h : Avoid n) : Clear n := by
  refine ⟨all_forced h,?_⟩
  intro p hp
  rcases hp with rfl|rfl|rfl|rfl|rfl
  · exact shift_test (d := 3) h (by decide +kernel) (by decide) (by decide)
      (by decide) (by decide) (by decide +kernel)
  · exact shift_test (d := 8) h (by decide +kernel) (by decide) (by decide)
      (by decide) (by decide) (by decide +kernel)
  · exact shift_test (d := 88) h (by decide +kernel) (by decide) (by decide)
      (by decide) (by decide) (by decide +kernel)
  · exact shift_test (d := 504) h (by decide +kernel) (by decide) (by decide)
      (by decide) (by decide) (by decide +kernel)
  · exact shift_test (d := 936) h (by decide +kernel) (by decide) (by decide)
      (by decide) (by decide) (by decide +kernel)

def FivePowers (n : ℕ) := ∃ i j k l r : ℕ, n=2^i+2^j+2^k+2^l+2^r

theorem small_divisor (h : FivePowers n) :
    ∃ p : ℕ, p.Prime ∧ 2 < p ∧ p ≤ 1873 ∧ ∃ j ≤ 935, p ∣ 1+2^j*n := by
  by_contra! hbad
  obtain ⟨i,j,k,l,r,rfl⟩ := h
  obtain ⟨t,ht,_⟩ := rotate (to_clear hbad)
  exact cannot ht

theorem split_four (h : Four.FourPowers n) (hn : 4 < n) : FivePowers n := by
  obtain ⟨i,j,k,l,rfl⟩ := h
  have hs : ∀ i : ℕ, 0 < i → 2^i = 2^(i-1)+2^(i-1) := by
    intro i hi
    rw [← mul_two,← pow_succ,Nat.sub_add_cancel hi]
  rcases (show 0 < i ∨ 0 < j ∨ 0 < k ∨ 0 < l by
    by_contra! hh
    simp [show i=0 by omega, show j=0 by omega, show k=0 by omega, show l=0 by omega] at hn) with
    hi|hj|hk|hl
  · exact ⟨i-1,i-1,j,k,l,by rw [hs i hi]⟩
  · exact ⟨i,j-1,j-1,k,l,by rw [hs j hj]; omega⟩
  · exact ⟨i,j,k-1,k-1,l,by rw [hs k hk]; omega⟩
  · exact ⟨i,j,k,l-1,l-1,by rw [hs l hl]; omega⟩

def Light (n : ℕ) := Four.Light n ∨ FivePowers n

theorem no_light (hbig : 1873 < b) (hL : 935 ≤ L)
    (hp : ∀ j ≤ L, (1+2^j*(b-1)).Prime) : ¬ Light (b-1) := by
  have hd := fifteen (v := 0) (w := b-1) (by simp) hp (by omega) (by omega)
  have h5 (h : FivePowers (b-1)) : False := by
    obtain ⟨p,_,h2,hl,j,hj,he⟩ := small_divisor h
    have hu := Nat.le_mul_of_pos_left (b-1) (Nat.two_pow_pos j)
    rcases (hp j (hj.trans hL)).eq_one_or_self_of_dvd p he with h'|h' <;> omega
  rintro ((⟨i,he⟩|⟨i,j,he⟩|⟨i,j,k,he⟩|h)|g)
  · exact (positive_terms hd i 0 0).1 he
  · exact (positive_terms hd i j 0).2.1 he
  · exact (positive_terms hd i j k).2.2 he
  · exact h5 (split_four h (by omega))
  · exact h5 g

open OrbitChain.Period

theorem cover_light {m i s D A : ℕ} (hi : i ≤ s)
    (hpow : 2^s ≤ D) (hsize : 2^s*D < 2^m) (hA : A < D)
    (hb : b.Prime) (hbM : 2^m < b)
    (hbound : D*b < (2^m)^2+2^m) (htop : D*b-A < (2^m)^2) :
    let X := fun j : ℕ => (fun x => x - Nat.gcd D x)^[j] A
    let R := (Finset.Iic s).image X
    let w := fun j : ℕ => Nat.gcd D (X (j+1)) / Nat.gcd D (X j)
    let L := run w i
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    935 ≤ L → Light (productAt w i (s-i) * b - offsetAt w i (s-i) - 1) →
    Covered D (2^m) b R := by
  intro X R w L hend hcard hnest hL hlight
  by_contra miss
  obtain ⟨u,a,he,_,hb',hu,ha,_⟩ :=
    chain_of_miss_ratios (by omega) hsize hA hb hbM hbound htop hend hcard hnest miss
  change a = w at he
  rw [he] at ha
  have hs : 2*s < m := by
    apply (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
    rw [two_mul,pow_add]
    exact lt_of_le_of_lt (Nat.mul_le_mul_left _ hpow) hsize
  have hli : L ≤ i := run_le w i
  have hM : 1873 ≤ 2^m :=
    (show 1873 ≤ 2^11 by decide).trans (Nat.pow_le_pow_right (by decide) (by omega : 11 ≤ m))
  have hp (j : ℕ) (hj : j ≤ i) : 7 < u j ∧ (u j).Prime :=
    ⟨(by omega : 7 ≤ 2^m).trans_lt (hu j (hj.trans hi)).1,(hu j (hj.trans hi)).2.2⟩
  have hprime (j : ℕ) (hj : j ≤ L) : (1 + 2^j*(u i - 1)).Prime := by
    rw [← run_value hp (fun t ht => ha t (ht.trans_le hi)) j hj]
    exact (hp _ (Nat.sub_le _ _)).2
  have hsec := section_eq (fun j hj => (ha j hj).2.2)
    (i := i) (t := s-i) (by omega)
  rw [Nat.add_sub_of_le hi, hb'] at hsec
  rw [← hsec,Nat.add_sub_cancel] at hlight
  exact no_light (hM.trans_lt (hu i hi).1) hL hprime hlight

#print axioms all_forced
#print axioms to_clear
#print axioms small_divisor
#print axioms split_four
#print axioms no_light
#print axioms cover_light
end OrbitChain.Contact.Five
