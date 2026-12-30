import OrbitFive

/- A multiplicative extension of the five-term obstruction.
   The auxiliary powers need not agree at the five tail primes. -/
namespace OrbitChain.Contact.Five

variable {b c d h k n w L : ℕ}

def Scalar (c : ℕ) :=
  R.Coprime c ∧ ∀ p : ℕ, Tail p → ∃ t : ℕ, c ≡ 2^t [MOD p]

theorem Scalar.mul (hc : Scalar c) (hd : Scalar d) : Scalar (c*d) := by
  refine ⟨hc.1.mul_right hd.1,?_⟩
  intro p hp
  obtain ⟨t,ht⟩ := hc.2 p hp
  obtain ⟨u,hu⟩ := hd.2 p hp
  exact ⟨t+u,by rw [pow_add]; exact ht.mul hu⟩

theorem Scalar.pow (hc : Scalar c) (k : ℕ) : Scalar (c^k) := by
  refine ⟨hc.1.pow_right k,?_⟩
  intro p hp
  obtain ⟨t,ht⟩ := hc.2 p hp
  exact ⟨t*k,by rw [pow_mul]; exact ht.pow k⟩

theorem clear_factor (hn : Clear n) (hc : Scalar c)
    (he : n ≡ c*w [MOD Q]) : Clear w := by
  have hr := (he.dvd_iff (by decide : R ∣ Q)).mp hn.1
  refine ⟨hc.1.dvd_of_dvd_mul_left hr,?_⟩
  intro p hp i hd
  obtain ⟨t,ht⟩ := hc.2 p hp
  apply hn.2 p hp (t+i)
  have he' : n + 2^(t+i) ≡ c*(w+2^i) [MOD p] := by
    rw [pow_add,Nat.mul_add]
    exact (he.of_dvd (tail_dvd hp)).add (ht.symm.mul_right _)
  exact (he'.dvd_iff (dvd_refl _)).mpr (dvd_mul_of_dvd_right hd _)

theorem odd_coprime (ho : Odd h) : R.Coprime (2^h-1) := by
  let e := Nat.gcd h N
  have hc : e.Coprime (2^3) :=
    ((Nat.coprime_two_right.mpr ho).of_dvd_left (Nat.gcd_dvd_left h N)).pow_right 3
  have hd : e ∣ 45045 := hc.dvd_of_dvd_mul_left (Nat.gcd_dvd_right h N)
  have he : 2^e-1 ∣ 2^45045-1 :=
    (Nat.pow_sub_one_dvd_pow_sub_one_iff (by decide : 1 < 2)).mpr hd
  let g := R.gcd (2^h-1)
  have hg : g ∣ R := Nat.gcd_dvd_left _ _
  have hx : g ∣ Nat.gcd (2^h-1) (2^N-1) :=
    Nat.dvd_gcd (Nat.gcd_dvd_right _ _) (hg.trans (by decide +kernel : R ∣ 2^N-1))
  rw [Nat.pow_sub_one_gcd_pow_sub_one] at hx
  have hy : g ∣ R.gcd (2^45045-1) := Nat.dvd_gcd hg (hx.trans he)
  rw [show R.gcd (2^45045-1) = 1 by decide +kernel] at hy
  exact Nat.coprime_iff_gcd_eq_one.mpr (Nat.eq_one_of_dvd_one hy)

theorem scalar_175 (k : ℕ) : Scalar (2^(175+72072*k)-1) := by
  refine ⟨odd_coprime (Nat.odd_iff.mpr (by omega)),?_⟩
  intro p hp
  have hp0 : 2^72072 ≡ 1 [MOD p] := by
    rcases hp with rfl|rfl|rfl|rfl|rfl <;> decide +kernel
  have he : 2^(175+72072*k) ≡ 2^175 [MOD p] := by
    rw [pow_add,pow_mul]
    simpa only [one_pow,Nat.mul_one] using (hp0.pow k).mul_left (2^175)
  have ht := Nat.ModEq.sub_right (Nat.two_pow_pos _) (Nat.two_pow_pos _) he
  rcases hp with rfl|rfl|rfl|rfl|rfl
  · exact ⟨0, ht.trans (by decide +kernel)⟩
  · exact ⟨3, ht.trans (by decide +kernel)⟩
  · exact ⟨43, ht.trans (by decide +kernel)⟩
  · exact ⟨72, ht.trans (by decide +kernel)⟩
  · exact ⟨78, ht.trans (by decide +kernel)⟩

/-- Membership depends only on the residue of n at the common modulus. -/
def ResidueLight (n : ℕ) :=
  ∃ c w : ℕ, Scalar c ∧ FivePowers w ∧ n ≡ c*w [MOD Q]

theorem scaled_divisor (hs : ResidueLight n) :
    ∃ p : ℕ, p.Prime ∧ 2 < p ∧ p ≤ 1873 ∧ ∃ j ≤ 935, p ∣ 1+2^j*n := by
  by_contra! hbad
  obtain ⟨c,w,hc,hw,he⟩ := hs
  have hw' := clear_factor (to_clear hbad) hc he
  obtain ⟨i,j,k,l,r,rfl⟩ := hw
  obtain ⟨t,ht,_⟩ := rotate hw'
  exact cannot ht

theorem no_scaled (hbig : 1873 < b) (hL : 935 ≤ L)
    (hp : ∀ j ≤ L, (1+2^j*(b-1)).Prime) : ¬ ResidueLight (b-1) := by
  intro h
  obtain ⟨p,_,h2,hl,j,hj,he⟩ := scaled_divisor h
  have hu := Nat.le_mul_of_pos_left (b-1) (Nat.two_pow_pos j)
  rcases (hp j (hj.trans hL)).eq_one_or_self_of_dvd p he with h'|h' <;> omega

theorem exclude_blocks (k d : ℕ) (hw : FivePowers w)
    (he : n ≡ (2^(175+72072*k)-1)^d*w [MOD Q]) :
    ∃ p : ℕ, p.Prime ∧ 2 < p ∧ p ≤ 1873 ∧ ∃ j ≤ 935, p ∣ 1+2^j*n :=
  scaled_divisor ⟨_,w,(scalar_175 k).pow d,hw,he⟩

open OrbitChain.Period

theorem cover_scaled {m i s D A : ℕ} (hi : i ≤ s)
    (hpow : 2^s ≤ D) (hsize : 2^s*D < 2^m) (hA : A < D)
    (hb : b.Prime) (hbM : 2^m < b)
    (hbound : D*b < (2^m)^2+2^m) (htop : D*b-A < (2^m)^2) :
    let X := fun j : ℕ => (fun x => x - Nat.gcd D x)^[j] A
    let R := (Finset.Iic s).image X
    let w := fun j : ℕ => Nat.gcd D (X (j+1)) / Nat.gcd D (X j)
    let L := run w i
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    935 ≤ L → ResidueLight (productAt w i (s-i) * b - offsetAt w i (s-i) - 1) →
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
  exact no_scaled (hM.trans_lt (hu i hi).1) hL hprime hlight

#print axioms Scalar.mul
#print axioms Scalar.pow
#print axioms clear_factor
#print axioms odd_coprime
#print axioms scalar_175
#print axioms scaled_divisor
#print axioms no_scaled
#print axioms exclude_blocks
#print axioms cover_scaled
end OrbitChain.Contact.Five
