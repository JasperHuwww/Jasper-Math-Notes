import OrbitScaled

/- Remove the scalar constraint at 7 using one more full-order prime. -/
namespace OrbitChain.Contact.Five

variable {a b c d e i j k l n w h : ℕ}

set_option maxHeartbeats 15000000 in
set_option maxRecDepth 8192 in
theorem lift37 : ∀ a b c d : Fin 12,
    a.val ≤ b.val → b.val ≤ c.val → c.val ≤ d.val →
    sum5 a.val b.val c.val d.val % 195 = 0 →
    ∀ x y z u : Fin 3,
    let s := sum5 (12*x.val+a.val) (12*y.val+b.val) (12*z.val+c.val) (12*u.val+d.val)
    s % 703 = 0 → ∀ t : Fin 3, (s+2^t.val)%7 ≠ 0 := by decide +kernel

theorem normalized_seven (hd : 137085 ∣ sum5 a b c d) (i : ℕ) :
    ¬7 ∣ sum5 a b c d + 2^i := by
  obtain ⟨a',b',c',d',heq,ha,hb,hc⟩ := sort4 a b c d
  rw [heq] at hd ⊢
  clear heq
  have he := reduce5 (a := a') (b := b') (c := c') (d := d')
    (m := 12) (p := 195) (by decide)
  have he' := reduce5 (a := a') (b := b') (c := c') (d := d')
    (m := 36) (p := 4921) (by decide)
  have h1 := (he.dvd_iff (dvd_refl _)).mp (dvd_trans (by decide : 195 ∣ 137085) hd)
  have h2 := (he'.dvd_iff (by decide : 703 ∣ 4921)).mp (dvd_trans (by decide : 703 ∣ 137085) hd)
  have h3 : 2^i ≡ 2^(i%3) [MOD 7] := by
    simpa only [one_mul] using reduce_exponent (m := 1) (r := 3) (p := 7) (by decide) i
  intro hi
  have h4 := (((he'.of_dvd (by decide : 7 ∣ 4921)).add h3).dvd_iff (dvd_refl _)).mp hi
  obtain ⟨x,hx⟩ := Four.index (m := 12) (by decide) (by decide : 0 < 3) (rfl : a'%12 = _)
  obtain ⟨y,hy⟩ := Four.index (m := 12) (by decide) (by decide : 0 < 3) (rfl : b'%12 = _)
  obtain ⟨z,hz⟩ := Four.index (m := 12) (by decide) (by decide : 0 < 3) (rfl : c'%12 = _)
  obtain ⟨u,hu⟩ := Four.index (m := 12) (by decide) (by decide : 0 < 3) (rfl : d'%12 = _)
  rw [show 36 = 12*3 by decide,hx,hy,hz,hu] at h2 h4
  exact lift37 ⟨_,Nat.mod_lt a' (by decide)⟩ ⟨_,Nat.mod_lt b' (by decide)⟩
    ⟨_,Nat.mod_lt c' (by decide)⟩ ⟨_,Nat.mod_lt d' (by decide)⟩
    ha hb hc (Nat.dvd_iff_mod_eq_zero.mp h1) x y z u (Nat.dvd_iff_mod_eq_zero.mp h2)
    ⟨_,Nat.mod_lt i (by decide)⟩ (Nat.dvd_iff_mod_eq_zero.mp h4)

theorem seven_of_dvd (hw : FivePowers w) (hd : 137085 ∣ w) (i : ℕ) :
    ¬7 ∣ w + 2^i := by
  obtain ⟨e,a,b,c,d,rfl⟩ := hw
  let t := 35*e
  have he : 2^t * (2^e+2^a+2^b+2^c+2^d) ≡
      sum5 (t+a) (t+b) (t+c) (t+d) [MOD 959595] := by
    have h0 : 2^(t+e) ≡ 1 [MOD 959595] := by
      rw [show t+e=36*e by unfold t; omega,pow_mul]
      simpa only [one_pow] using (show 2^36 ≡ 1 [MOD 959595] by decide).pow e
    simp only [Nat.mul_add,← pow_add,sum5]
    exact (((h0.add_right _).add_right _).add_right _).add_right _
  have hx := (he.dvd_iff (by decide : 137085 ∣ 959595)).mp (dvd_mul_of_dvd_right hd _)
  intro h
  have hy := ((he.add_right (2^(t+i))).dvd_iff (by decide : 7 ∣ 959595)).mp
  apply normalized_seven hx (t+i)
  apply hy
  rw [pow_add,← Nat.mul_add]
  exact dvd_mul_of_dvd_right h _

def Scalar37 (c : ℕ) :=
  (R*37).Coprime c ∧ ∀ p : ℕ, Tail p → p ≠ 7 → ∃ t : ℕ, c ≡ 2^t [MOD p]

def Light37 (n : ℕ) :=
  ∃ c w : ℕ, Scalar37 c ∧ FivePowers w ∧ n ≡ c*w [MOD Q*37]

theorem clear37 (hn : Avoid n) (hw : FivePowers w) (hc : Scalar37 c)
    (he : n ≡ c*w [MOD Q*37]) : Clear w := by
  have h37 := force hn (p := 37) (by decide +kernel) (by decide) (by decide) (by decide +kernel)
  have hn' := to_clear hn
  have hd := (by decide : R.Coprime 37).mul_dvd_of_dvd_of_dvd hn'.1 h37
  have hw' := hc.1.dvd_of_dvd_mul_left ((he.dvd_iff (by decide : R*37 ∣ Q*37)).mp hd)
  refine ⟨dvd_trans (dvd_mul_right _ _) hw',?_⟩
  intro p hp i hx
  by_cases h : p = 7
  · subst p
    exact seven_of_dvd hw (dvd_trans (by decide : 137085 ∣ R*37) hw') i hx
  obtain ⟨t,ht⟩ := hc.2 p hp h
  apply hn'.2 p hp (t+i)
  have he' : n + 2^(t+i) ≡ c*(w+2^i) [MOD p] := by
    rw [pow_add,Nat.mul_add]
    exact (he.of_dvd (dvd_mul_of_dvd_left (tail_dvd hp) _)).add (ht.symm.mul_right _)
  exact (he'.dvd_iff (dvd_refl _)).mpr (dvd_mul_of_dvd_right hx _)

theorem divisor37 (hs : Light37 n) :
    ∃ p : ℕ, p.Prime ∧ 2 < p ∧ p ≤ 1873 ∧ ∃ j ≤ 935, p ∣ 1+2^j*n := by
  by_contra! hbad
  obtain ⟨c,w,hc,hw,he⟩ := hs
  have hw' := clear37 hbad hw hc he
  obtain ⟨i,j,k,l,r,rfl⟩ := hw
  obtain ⟨t,ht,_⟩ := rotate hw'
  exact cannot ht

variable {L : ℕ}

theorem no_light37 (hbig : 1873 < b) (hL : 935 ≤ L)
    (hp : ∀ j ≤ L, (1+2^j*(b-1)).Prime) : ¬ Light37 (b-1) := by
  intro h
  obtain ⟨p,_,h2,hl,j,hj,he⟩ := divisor37 h
  have hu := Nat.le_mul_of_pos_left (b-1) (Nat.two_pow_pos j)
  rcases (hp j (hj.trans hL)).eq_one_or_self_of_dvd p he with h'|h' <;> omega

theorem Scalar37.pow (hc : Scalar37 c) (k : ℕ) : Scalar37 (c^k) := by
  refine ⟨hc.1.pow_right k,?_⟩
  intro p hp h
  obtain ⟨t,ht⟩ := hc.2 p hp h
  exact ⟨t*k,by rw [pow_mul]; exact ht.pow k⟩

theorem odd_coprime37 (ho : Odd h) : (R*37).Coprime (2^h-1) := by
  let e := Nat.gcd h N
  have hc : e.Coprime (2^3) :=
    ((Nat.coprime_two_right.mpr ho).of_dvd_left (Nat.gcd_dvd_left h N)).pow_right 3
  have hd : e ∣ 45045 := hc.dvd_of_dvd_mul_left (Nat.gcd_dvd_right h N)
  have he : 2^e-1 ∣ 2^45045-1 :=
    (Nat.pow_sub_one_dvd_pow_sub_one_iff (by decide : 1 < 2)).mpr hd
  let g := (R*37).gcd (2^h-1)
  have hg : g ∣ R*37 := Nat.gcd_dvd_left _ _
  have hx : g ∣ Nat.gcd (2^h-1) (2^N-1) :=
    Nat.dvd_gcd (Nat.gcd_dvd_right _ _) (hg.trans (by decide +kernel : R*37 ∣ 2^N-1))
  rw [Nat.pow_sub_one_gcd_pow_sub_one] at hx
  have hy : g ∣ (R*37).gcd (2^45045-1) := Nat.dvd_gcd hg (hx.trans he)
  rw [show (R*37).gcd (2^45045-1) = 1 by decide +kernel] at hy
  exact Nat.coprime_iff_gcd_eq_one.mpr (Nat.eq_one_of_dvd_one hy)

theorem scalar_113 (k : ℕ) : Scalar37 (2^(113+72072*k)-1) := by
  refine ⟨odd_coprime37 (Nat.odd_iff.mpr (by omega)),?_⟩
  intro p hp h7
  have hp0 : 2^72072 ≡ 1 [MOD p] := by
    rcases hp with rfl|rfl|rfl|rfl|rfl <;> decide +kernel
  have he : 2^(113+72072*k) ≡ 2^113 [MOD p] := by
    rw [pow_add,pow_mul]
    simpa only [one_pow,Nat.mul_one] using (hp0.pow k).mul_left (2^113)
  have ht := Nat.ModEq.sub_right (Nat.two_pow_pos _) (Nat.two_pow_pos _) he
  rcases hp with rfl|rfl|rfl|rfl|rfl
  · exact False.elim (h7 rfl)
  · exact ⟨0, ht.trans (by decide +kernel)⟩
  · exact ⟨4, ht.trans (by decide +kernel)⟩
  · exact ⟨133, ht.trans (by decide +kernel)⟩
  · exact ⟨808, ht.trans (by decide +kernel)⟩

theorem exclude_113 (k d : ℕ) (hw : FivePowers w)
    (he : n ≡ (2^(113+72072*k)-1)^d*w [MOD Q*37]) :
    ∃ p : ℕ, p.Prime ∧ 2 < p ∧ p ≤ 1873 ∧ ∃ j ≤ 935, p ∣ 1+2^j*n :=
  divisor37 ⟨_,w,(scalar_113 k).pow d,hw,he⟩

open OrbitChain.Period

theorem cover_light37 {m i s D A : ℕ} (hi : i ≤ s)
    (hpow : 2^s ≤ D) (hsize : 2^s*D < 2^m) (hA : A < D)
    (hb : b.Prime) (hbM : 2^m < b)
    (hbound : D*b < (2^m)^2+2^m) (htop : D*b-A < (2^m)^2) :
    let X := fun j : ℕ => (fun x => x - Nat.gcd D x)^[j] A
    let R := (Finset.Iic s).image X
    let w := fun j : ℕ => Nat.gcd D (X (j+1)) / Nat.gcd D (X j)
    let L := run w i
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    935 ≤ L → Light37 (productAt w i (s-i) * b - offsetAt w i (s-i) - 1) →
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
  exact no_light37 (hM.trans_lt (hu i hi).1) hL hprime hlight

#print axioms lift37
#print axioms normalized_seven
#print axioms seven_of_dvd
#print axioms clear37
#print axioms divisor37
#print axioms no_light37
#print axioms Scalar37.pow
#print axioms odd_coprime37
#print axioms scalar_113
#print axioms exclude_113
#print axioms cover_light37
end OrbitChain.Contact.Five
