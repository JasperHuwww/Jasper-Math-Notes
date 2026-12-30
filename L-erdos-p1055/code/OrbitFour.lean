import OrbitThree

/- Fixed primes covering every sum of four powers. The exponents in
   each finite test are reduced using an explicit period. -/
namespace OrbitChain.Contact.Four

def sum4 (a b c : ℕ) := 1 + 2^a + 2^b + 2^c

abbrev triple (a b c i j k : ℕ) : Prop := a = i ∧ b = j ∧ c = k

abbrev order12 (a b c : ℕ) : Prop :=
  triple a b c 3 6 9 ∨ triple a c b 3 6 9 ∨
  triple b a c 3 6 9 ∨ triple b c a 3 6 9 ∨
  triple c a b 3 6 9 ∨ triple c b a 3 6 9

set_option maxHeartbeats 10000000 in
theorem check12 : ∀ a b c : Fin 12,
    let s := sum4 a.val b.val c.val
    s % 195 = 0 → (s+1)%7 ≠ 0 → (s+2)%7 ≠ 0 → (s+4)%7 ≠ 0 →
    order12 a.val b.val c.val := by decide +kernel

abbrev Table (R d p A B C x y z : ℕ) : Prop :=
  ∀ i j k : Fin d, let a := R*i.val+A
                  let b := R*j.val+B
                  let c := R*k.val+C
                  sum4 a b c % p = 0 → triple a b c x y z

theorem check5 : Table 12 5 671 3 6 9 15 30 45 := by decide +kernel

set_option maxHeartbeats 12000000 in
set_option maxRecDepth 8192 in
theorem check29 : Table 12 29 20591 3 6 9 87 174 261 := by decide +kernel

theorem check25 : Table 580 5 146551 435 290 145 2175 1450 725 := by decide +kernel

abbrev TableEnd : Prop :=
  ∀ i j k : Fin 2, let s := sum4 (100*i.val+75) (100*j.val+50) (100*k.val+25)
                   (s+2^0)%17 = 0 ∨ (s+2^1)%17 = 0 ∨ (s+2^6)%17 = 0 ∨ (s+2^7)%17 = 0 ∨
                   (s+2^5)%401 = 0 ∨ (s+2^80)%401 = 0 ∨
                   (s+2^130)%401 = 0 ∨ (s+2^155)%401 = 0

theorem checkEnd : TableEnd := by decide +kernel

#print axioms check12
#print axioms check29
#print axioms checkEnd

variable {m d p q A B C x y z a b c : ℕ}

theorem reduce4 (h : 2^m ≡ 1 [MOD p]) :
    sum4 a b c ≡ sum4 (a%m) (b%m) (c%m) [MOD p] := by
  have one (k : ℕ) : 2^k ≡ 2^(k%m) [MOD p] := by
    simpa only [one_mul] using reduce_exponent (m := 1) (r := m) (p := p)
      (by rwa [one_mul]) k
  exact (((one a).add_left 1).add (one b)).add (one c)

theorem index (hm : 0 < m) (hd : 0 < d) (ha : a%m = A) :
    ∃ i : Fin d, a%(m*d) = m*i.val+A := by
  have hi : a%(m*d) / m < d :=
    (Nat.div_lt_iff_lt_mul hm).mpr (by rw [Nat.mul_comm d]; exact Nat.mod_lt _ (by positivity))
  refine ⟨⟨_,hi⟩,?_⟩
  have he := Nat.div_add_mod (a%(m*d)) m
  rw [Nat.mod_mod_of_dvd a (dvd_mul_right m d),ha] at he
  exact he.symm

theorem lift3 (hm : 0 < m) (hd : 0 < d)
    (h : 2^(m*d) ≡ 1 [MOD p]) (ht : Table m d p A B C x y z)
    (hp : p ∣ sum4 a b c) (ha : a%m = A) (hb : b%m = B) (hc : c%m = C) :
    triple (a%(m*d)) (b%(m*d)) (c%(m*d)) x y z := by
  have hr : sum4 (a%(m*d)) (b%(m*d)) (c%(m*d)) % p = 0 :=
    (show sum4 (a%(m*d)) (b%(m*d)) (c%(m*d)) % p = sum4 a b c % p from
      (reduce4 h).symm).trans (Nat.dvd_iff_mod_eq_zero.mp hp)
  obtain ⟨i,hi⟩ := index hm hd ha
  obtain ⟨j,hj⟩ := index hm hd hb
  obtain ⟨k,hk⟩ := index hm hd hc
  rw [hi,hj,hk] at hr ⊢
  exact ht i j k hr

theorem skip (h : x ≡ y [MOD p]) (hqp : q ∣ p) (n : ℕ) (hn : ¬ q ∣ x+n) :
    (y+n)%q ≠ 0 :=
  fun he => hn ((h.add_right n).dvd_iff hqp |>.mpr (Nat.dvd_iff_mod_eq_zero.mpr he))

theorem arrange (h : order12 (a%12) (b%12) (c%12)) :
    ∃ i j k : ℕ, sum4 a b c = sum4 i j k ∧ triple (i%12) (j%12) (k%12) 3 6 9 := by
  rcases h with h|h|h|h|h|h
  · exact ⟨a,b,c,rfl,h⟩
  · exact ⟨a,c,b,by unfold sum4; omega,h⟩
  · exact ⟨b,a,c,by unfold sum4; omega,h⟩
  · exact ⟨b,c,a,by unfold sum4; omega,h⟩
  · exact ⟨c,a,b,by unfold sum4; omega,h⟩
  · exact ⟨c,b,a,by unfold sum4; omega,h⟩

def Safe (w : ℕ) := ∀ p : ℕ, p.Prime → 2 < p → p ≤ 1451 → ∀ i : ℕ, ¬p ∣ w+2^i

def Required (w : ℕ) := 195 ∣ w ∧ 671 ∣ w ∧ 20591 ∣ w ∧ 146551 ∣ w

theorem reduced12 (h : Safe (sum4 a b c)) (hd : 195 ∣ sum4 a b c) :
    order12 (a%12) (b%12) (c%12) := by
  have he := reduce4 (a := a) (b := b) (c := c) (m := 12) (p := 1365) (by decide)
  have h7 := h 7 (by decide) (by decide) (by decide)
  exact check12 ⟨_,Nat.mod_lt a (by decide)⟩ ⟨_,Nat.mod_lt b (by decide)⟩
    ⟨_,Nat.mod_lt c (by decide)⟩
    (Nat.dvd_iff_mod_eq_zero.mp ((he.dvd_iff (by decide : 195 ∣ 1365)).mp hd))
    (skip he (by decide : 7 ∣ 1365) _ (h7 0))
    (skip he (by decide : 7 ∣ 1365) _ (h7 1))
    (skip he (by decide : 7 ∣ 1365) _ (h7 2))

theorem reduced25 (h : Required (sum4 a b c)) (ht : triple (a%12) (b%12) (c%12) 3 6 9) :
    triple (a%100) (b%100) (c%100) 75 50 25 := by
  obtain ⟨_,hd1,hd2,hd3⟩ := h
  obtain ⟨ha,hb,hc⟩ := ht
  obtain ⟨ha1,hb1,hc1⟩ := lift3 (by decide) (by decide) (by decide +kernel) check5 hd1 ha hb hc
  obtain ⟨ha2,hb2,hc2⟩ := lift3 (by decide) (by decide) (by decide +kernel) check29 hd2 ha hb hc
  have crop {z t : ℕ} (h1 : z ≡ t [MOD 60]) (h2 : z ≡ t [MOD 348]) :
      z ≡ t [MOD 580] :=
    (Nat.mod_lcm h1 h2).of_dvd (by decide)
  have ha3 : a%580 = 435 := crop (z := a) (t := 435) ha1 ha2
  have hb3 : b%580 = 290 := crop (z := b) (t := 870) hb1 hb2
  have hc3 : c%580 = 145 := crop (z := c) (t := 1305) hc1 hc2
  obtain ⟨ha4,hb4,hc4⟩ := lift3 (by decide) (by decide) (by decide +kernel) check25 hd3 ha3 hb3 hc3
  have last {z t : ℕ} (h1 : z ≡ t [MOD 2900]) : z ≡ t [MOD 100] := h1.of_dvd (by decide)
  exact ⟨last (z := a) (t := 2175) ha4, last (z := b) (t := 1450) hb4,
    last (z := c) (t := 725) hc4⟩

set_option maxRecDepth 8192 in
theorem final_eight (h : Safe (sum4 a b c)) (ht : triple (a%100) (b%100) (c%100) 75 50 25) :
    False := by
  obtain ⟨ha,hb,hc⟩ := ht
  have he := reduce4 (a := a) (b := b) (c := c) (m := 100*2) (p := 6817) (by decide +kernel)
  obtain ⟨i,hi⟩ := index (by decide) (by decide : 0 < 2) ha
  obtain ⟨j,hj⟩ := index (by decide) (by decide : 0 < 2) hb
  obtain ⟨k,hk⟩ := index (by decide) (by decide : 0 < 2) hc
  rw [hi,hj,hk] at he
  have h1 (n : ℕ) := skip he (by decide : 17 ∣ 6817) _ (h 17 (by decide) (by decide) (by decide) n)
  have h2 (n : ℕ) := skip he (by decide : 401 ∣ 6817) _ (h 401 (by decide +kernel) (by decide) (by decide) n)
  rcases checkEnd i j k with H|H|H|H|H|H|H|H
  · exact h1 0 H
  · exact h1 1 H
  · exact h1 6 H
  · exact h1 7 H
  · exact h2 5 H
  · exact h2 80 H
  · exact h2 130 H
  · exact h2 155 H

theorem cannot (h : Safe (sum4 a b c)) (hr : Required (sum4 a b c)) : False := by
  obtain ⟨i,j,k,he,ht⟩ := arrange (reduced12 h hr.1)
  rw [he] at h hr
  exact final_eight h (reduced25 hr ht)

variable {v n L : ℕ}

theorem sweep_forces (h : Safe n) (hp : p.Prime) (hp2 : 2 < p) (hmax : p ≤ 1451)
    (ht : ∀ i : Fin (p-1), 2^i.val%p = 1 → i.val = 0) : p ∣ n := by
  by_contra hn
  obtain ⟨j,hj⟩ := sweep_of_order hp hp2 ht ⟨n%p,Nat.mod_lt _ (by omega)⟩
    (fun h => hn (Nat.dvd_iff_mod_eq_zero.mpr h))
  have hd := (((Nat.mod_modEq n p).mul_left (2^j.val)).add_left 1).dvd_iff (dvd_refl _)
  have hu := hd.mp hj
  have htj : j.val ≤ p-1 := j.isLt.le
  let k := p-1-j.val
  have hk : k+j.val=p-1 := Nat.sub_add_cancel htj
  have hpow : 2^(k+j.val) ≡ 1 [MOD p] := by
    rw [hk]
    exact Nat.ModEq.pow_card_sub_one_eq_one hp
      ((Nat.coprime_primes Nat.prime_two hp).mpr (by omega))
  apply h p hp hp2 hmax k
  have hdiv := dvd_mul_of_dvd_right hu (2^k)
  rw [Nat.mul_add,Nat.mul_one,← Nat.mul_assoc,← pow_add,Nat.add_comm] at hdiv
  simpa only [one_mul] using (((hpow.mul_right n).add_right (2^k)).dvd_iff
    (dvd_refl _)).mp hdiv

set_option maxHeartbeats 6000000 in
set_option maxRecDepth 8192 in
theorem required (h : Safe n) : Required n := by
  have h3 := sweep_forces h (p := 3) (by decide) (by decide) (by decide) (by decide +kernel)
  have h5 := sweep_forces h (p := 5) (by decide) (by decide) (by decide) (by decide +kernel)
  have h13 := sweep_forces h (p := 13) (by decide) (by decide) (by decide) (by decide +kernel)
  have h11 := sweep_forces h (p := 11) (by decide) (by decide) (by decide) (by decide +kernel)
  have h61 := sweep_forces h (p := 61) (by decide) (by decide) (by decide) (by decide +kernel)
  have h59 := sweep_forces h (p := 59) (by decide) (by decide) (by decide) (by decide +kernel)
  have h349 := sweep_forces h (p := 349) (by decide) (by decide) (by decide) (by decide +kernel)
  have h101 := sweep_forces h (p := 101) (by decide) (by decide) (by decide) (by decide +kernel)
  have h1451 := sweep_forces h (p := 1451) (by decide +kernel) (by decide) (by decide) (by decide +kernel)
  exact ⟨(by decide : Nat.Coprime 15 13).mul_dvd_of_dvd_of_dvd
     ((by decide : Nat.Coprime 3 5).mul_dvd_of_dvd_of_dvd h3 h5) h13,
    (by decide : Nat.Coprime 11 61).mul_dvd_of_dvd_of_dvd h11 h61,
    (by decide : Nat.Coprime 59 349).mul_dvd_of_dvd_of_dvd h59 h349,
    (by decide : Nat.Coprime 101 1451).mul_dvd_of_dvd_of_dvd h101 h1451⟩

/-- Repeated powers are allowed. The least exponent can be removed. -/
def FourPowers (n : ℕ) := ∃ i j k l : ℕ, n=2^i+2^j+2^k+2^l

theorem factor (a b c d : ℕ) (ha : a ≤ b) (hb : a ≤ c) (hc : a ≤ d) :
    2^a+2^b+2^c+2^d = 2^a * sum4 (b-a) (c-a) (d-a) := by
  simp only [sum4,Nat.mul_add,Nat.mul_one,← pow_add,Nat.add_sub_of_le ha,
    Nat.add_sub_of_le hb,Nat.add_sub_of_le hc]

theorem normalize (h : FourPowers n) : ∃ v a b c, n = 2^v * sum4 a b c := by
  obtain ⟨i,j,k,l,rfl⟩ := h
  by_cases h : i ≤ j ∧ i ≤ k ∧ i ≤ l
  · exact ⟨i,_,_,_,factor _ _ _ _ h.1 h.2.1 h.2.2⟩
  by_cases g : j ≤ i ∧ j ≤ k ∧ j ≤ l
  · exact ⟨j,_,_,_,(by omega : 2^i+2^j+2^k+2^l=2^j+2^i+2^k+2^l).trans
      (factor _ _ _ _ g.1 g.2.1 g.2.2)⟩
  by_cases f : k ≤ i ∧ k ≤ j ∧ k ≤ l
  · exact ⟨k,_,_,_,(by omega : 2^i+2^j+2^k+2^l=2^k+2^i+2^j+2^l).trans
      (factor _ _ _ _ f.1 f.2.1 f.2.2)⟩
  exact ⟨l,_,_,_,(by omega : 2^i+2^j+2^k+2^l=2^l+2^i+2^j+2^k).trans
      (factor _ _ _ _ (by omega) (by omega) (by omega))⟩

theorem small_divisor (h : FourPowers n) :
    ∃ p : ℕ, p.Prime ∧ 2 < p ∧ p ≤ 1451 ∧ ∃ j ≤ 1449, p ∣ 1+2^j*n := by
  obtain ⟨v,a,b,c,rfl⟩ := normalize h
  have hn : ¬ Safe (sum4 a b c) := fun hs => cannot hs (required hs)
  unfold Safe at hn
  push Not at hn
  obtain ⟨p,hp,h2,hl,i,hd⟩ := hn
  let d := p-1
  let j := (d - (v+i)%d)%d
  have hd0 : 0 < d := by unfold d; omega
  have hj : j < d := Nat.mod_lt _ hd0
  refine ⟨p,hp,h2,hl,j,by unfold d at hj; omega,?_⟩
  have h0 : d ∣ j+v+i := by
    have hu := Nat.mod_lt (v+i) hd0
    apply Nat.modEq_zero_iff_dvd.mp
    rw [Nat.add_assoc]
    apply ((Nat.mod_modEq _ d).add (Nat.mod_modEq (v+i) d).symm).trans
    rw [Nat.sub_add_cancel hu.le]
    exact Nat.modEq_zero_iff_dvd.mpr (dvd_refl _)
  have he : 2^(j+v+i) ≡ 1 [MOD p] := by
    have hf : 2^d ≡ 1 [MOD p] := Nat.ModEq.pow_card_sub_one_eq_one hp
      ((Nat.coprime_primes Nat.prime_two hp).mpr (by omega))
    obtain ⟨t,ht⟩ := h0
    rw [ht,pow_mul]
    simpa only [one_pow] using hf.pow t
  rw [← Nat.mul_assoc,← pow_add]
  apply Nat.modEq_zero_iff_dvd.mp
  apply (he.symm.add_right _).trans
  rw [pow_add _ (j+v),← Nat.mul_add,Nat.add_comm (2^i)]
  exact Nat.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_right hd _)

theorem no_four (hbig : 1451 < b) (hL : 1449 ≤ L)
    (hp : ∀ j ≤ L, (1+2^j*(b-1)).Prime) : ¬ FourPowers (b-1) := by
  intro h
  obtain ⟨p,_,h2,hl,j,hj,hd⟩ := small_divisor h
  have hu := Nat.le_mul_of_pos_left (b-1) (Nat.two_pow_pos j)
  rcases (hp j (hj.trans hL)).eq_one_or_self_of_dvd p hd with h'|h' <;> omega

/-- Weight at most four, with no restriction on the size of the endpoint. -/
def Light (n : ℕ) :=
  (∃ i : ℕ, n=2^i) ∨ (∃ i j : ℕ, n=2^i+2^j) ∨
  (∃ i j k : ℕ, n=2^i+2^j+2^k) ∨ FourPowers n

theorem no_light (hbig : 1451 < b) (hL : 1449 ≤ L)
    (hp : ∀ j ≤ L, (1+2^j*(b-1)).Prime) : ¬ Light (b-1) := by
  have hd := fifteen (v := 0) (w := b-1) (by simp) hp (by omega) (by omega)
  rintro (⟨i,he⟩|⟨i,j,he⟩|⟨i,j,k,he⟩|h)
  · exact (positive_terms hd i 0 0).1 he
  · exact (positive_terms hd i j 0).2.1 he
  · exact (positive_terms hd i j k).2.2 he
  · exact no_four hbig hL hp h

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
    1449 ≤ L → Light (productAt w i (s-i) * b - offsetAt w i (s-i) - 1) →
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
  have hM : 1451 ≤ 2^m := by have := Nat.lt_two_pow_self (n := m); omega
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

#print axioms reduced25
#print axioms cannot
#print axioms required
#print axioms small_divisor
#print axioms no_light
#print axioms cover_light
end OrbitChain.Contact.Four
