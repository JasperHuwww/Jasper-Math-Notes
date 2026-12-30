import OrbitFiveTable

namespace OrbitChain.Contact.Five

def Tail (p : ℕ) := p = 7 ∨ p = 17 ∨ p = 353 ∨ p = 1009 ∨ p = 1873
def Clear (n : ℕ) := R ∣ n ∧ ∀ p : ℕ, Tail p → ∀ i : ℕ, ¬p ∣ n+2^i

variable {a b c d e x y z u n m t p : ℕ}

theorem tail_dvd (h : Tail p) : p ∣ Q := by
  rcases h with rfl|rfl|rfl|rfl|rfl <;> decide

theorem shift (h : Clear n) (he : 2^t*n ≡ m [MOD Q]) : Clear m := by
  refine ⟨(he.dvd_iff (by decide : R ∣ Q)).mp (dvd_mul_of_dvd_right h.1 _),?_⟩
  intro p hp i hd
  have hq := tail_dvd hp
  have hc : p.Coprime 2 := by rcases hp with rfl|rfl|rfl|rfl|rfl <;> decide
  have hper : 2^N ≡ 1 [MOD p] := period.of_dvd hq
  have hm := ((he.add_right (2^i)).dvd_iff hq).mpr hd
  have ht : t ≤ N*t := Nat.le_mul_of_pos_left _ (by decide : 0 < N)
  have heq : 2^(N*t+i) ≡ 2^i [MOD p] := by
    rw [pow_add,pow_mul]
    simpa only [one_pow,one_mul] using (hper.pow t).mul_right (2^i)
  apply h.2 p hp (N*t+i-t)
  apply (hc.pow_right t).dvd_of_dvd_mul_left
  rw [Nat.mul_add,← pow_add,Nat.add_sub_of_le (by omega : t ≤ N*t+i)]
  exact ((heq.add_left _).dvd_iff (dvd_refl _)).mpr hm

theorem rotate (h : Clear (2^e+2^a+2^b+2^c+2^d)) :
    ∃ t, Clear (sum5 (a+t) (b+t) (c+t) (d+t)) ∧ (e+t)%12 = 0 := by
  let t := N*e-e
  have het : e+t=N*e := Nat.add_sub_of_le (Nat.le_mul_of_pos_left _ (by decide : 0 < N))
  refine ⟨t,shift (t := t) h ?_,?_⟩
  · rw [sum5,Nat.mul_comm (2^t)]
    simp only [Nat.add_mul,← pow_add,het,pow_mul]
    have h0 : (2^N)^e ≡ 1 [MOD Q] := by simpa only [one_pow] using period.pow e
    exact (((h0.add_right _).add_right _).add_right _).add_right _
  · rw [het]
    exact Nat.dvd_iff_mod_eq_zero.mp (dvd_mul_of_dvd_left (by decide : 12 ∣ N) e)

theorem sort4 (a b c d : ℕ) : ∃ i j k l : ℕ, sum5 a b c d = sum5 i j k l ∧
    i%12 ≤ j%12 ∧ j%12 ≤ k%12 ∧ k%12 ≤ l%12 := by
  have cmp (x y : ℕ) : ∃ v w : ℕ, v%12 ≤ w%12 ∧ 2^x+2^y=2^v+2^w ∧
      (v=x ∧ w=y ∨ v=y ∧ w=x) := by
    rcases le_total (x%12) (y%12) with h|h
    · exact ⟨x,y,h,rfl,Or.inl ⟨rfl,rfl⟩⟩
    · exact ⟨y,x,h,Nat.add_comm _ _,Or.inr ⟨rfl,rfl⟩⟩
  obtain ⟨a1,b1,h1,e1,_⟩ := cmp a b
  obtain ⟨c1,d1,h2,e2,_⟩ := cmp c d
  obtain ⟨i,b2,h3,e3,r3⟩ := cmp a1 c1
  obtain ⟨c2,l,h4,e4,r4⟩ := cmp b1 d1
  obtain ⟨j,k,h5,e5,r5⟩ := cmp b2 c2
  exact ⟨i,j,k,l,by unfold sum5; omega,by omega,h5,by omega⟩

theorem reduce5 (h : 2^m ≡ 1 [MOD p]) :
    sum5 a b c d ≡ sum5 (a%m) (b%m) (c%m) (d%m) [MOD p] := by
  have hd : 2^d ≡ 2^(d%m) [MOD p] := by
    simpa only [one_mul] using reduce_exponent (m := 1) (r := m) (p := p)
      (by rwa [one_mul]) d
  exact (Four.reduce4 h).add hd

theorem sorted (h : Clear (sum5 a b c d))
    (h1 : a%12 ≤ b%12) (h2 : b%12 ≤ c%12) (h3 : c%12 ≤ d%12) :
    sorted12 (a%12) (b%12) (c%12) (d%12) := by
  have he := reduce5 (a := a) (b := b) (c := c) (d := d) (m := 12) (p := 1365) (by decide)
  have h7 := h.2 7 (Or.inl rfl)
  have hd := dvd_trans (by decide : 195 ∣ R) h.1
  exact check12 ⟨_,Nat.mod_lt a (by decide)⟩ ⟨_,Nat.mod_lt b (by decide)⟩
    ⟨_,Nat.mod_lt c (by decide)⟩ ⟨_,Nat.mod_lt d (by decide)⟩ h1 h2 h3
    (Nat.dvd_iff_mod_eq_zero.mp ((he.dvd_iff (by decide : 195 ∣ 1365)).mp hd))
    (Four.skip he (by decide : 7 ∣ 1365) _ (h7 0))
    (Four.skip he (by decide : 7 ∣ 1365) _ (h7 1))
    (Four.skip he (by decide : 7 ∣ 1365) _ (h7 2))

theorem prepare (h : Clear (sum5 x y z u)) :
    ∃ a b c d, Clear (sum5 a b c d) ∧ four (a%12) (b%12) (c%12) (d%12) 0 4 10 7 := by
  obtain ⟨a,b,c,d,he,h1,h2,h3⟩ := sort4 x y z u
  rw [he] at h
  rcases sorted h h1 h2 h3 with H|H|H|H <;> obtain ⟨ha,hb,hc,hd⟩ := H
  · exact ⟨a,b,d,c,by rwa [show sum5 a b d c = sum5 a b c d by unfold sum5; omega],
      ha,hb,hd,hc⟩
  · have eq : sum5 a b c d = 2^a+2^b+2^c+2^0+2^d := by unfold sum5; omega
    rw [eq] at h
    obtain ⟨t,ht,ht'⟩ := rotate h
    exact ⟨_,_,_,_,ht,by omega,by omega,by omega,by omega⟩
  · have eq : sum5 a b c d = 2^b+2^c+2^d+2^a+2^0 := by unfold sum5; omega
    rw [eq] at h
    obtain ⟨t,ht,ht'⟩ := rotate h
    exact ⟨_,_,_,_,ht,by omega,by omega,by omega,by omega⟩
  · have eq : sum5 a b c d = 2^c+2^d+2^0+2^b+2^a := by unfold sum5; omega
    rw [eq] at h
    obtain ⟨t,ht,ht'⟩ := rotate h
    exact ⟨_,_,_,_,ht,by omega,by omega,by omega,by omega⟩

theorem lift5 {A B C D : ℕ} (hm : 0 < m) (ht : 0 < t)
    (h : 2^(m*t) ≡ 1 [MOD p]) (hr : p ∣ R)
    (htab : Table m t p A B C D x y z u)
    (hp : Clear (sum5 a b c d)) (h0 : four (a%m) (b%m) (c%m) (d%m) A B C D) :
    four (a%(m*t)) (b%(m*t)) (c%(m*t)) (d%(m*t)) x y z u := by
  obtain ⟨ha,hb,hc,hd⟩ := h0
  have he := reduce5 (a := a) (b := b) (c := c) (d := d) h
  have hh := Nat.dvd_iff_mod_eq_zero.mp ((he.dvd_iff (dvd_refl _)).mp (dvd_trans hr hp.1))
  obtain ⟨i,hi⟩ := Four.index hm ht ha
  obtain ⟨j,hj⟩ := Four.index hm ht hb
  obtain ⟨k,hk⟩ := Four.index hm ht hc
  obtain ⟨l,hl⟩ := Four.index hm ht hd
  rw [hi,hj,hk,hl] at hh ⊢
  exact htab i j k l hh

theorem join (h1 : a ≡ x [MOD 180]) (h2 : a ≡ x [MOD 420])
    (h3 : a ≡ x [MOD 660]) (h4 : a ≡ x [MOD 780]) : a ≡ x [MOD 36036] :=
  (Nat.mod_lcm (Nat.mod_lcm h1 h2) (Nat.mod_lcm h3 h4)).of_dvd (by decide)

theorem residues (h : Clear (sum5 a b c d))
    (h0 : four (a%12) (b%12) (c%12) (d%12) 0 4 10 7) :
    four (a%36036) (b%36036) (c%36036) (d%36036) 0 27028 9010 18019 := by
  have base := lift5 (by decide) (by decide) (by decide +kernel) (by decide) first h h0
  obtain ⟨a0,b0,c0,d0⟩ := lift5 (by decide) (by decide) (by decide +kernel) (by decide) nine h base
  obtain ⟨a1,b1,c1,d1⟩ := lift5 (by decide) (by decide) (by decide +kernel) (by decide) seven h base
  obtain ⟨a2,b2,c2,d2⟩ := lift5 (by decide) (by decide) (by decide +kernel) (by decide) eleven h base
  obtain ⟨a3,b3,c3,d3⟩ := lift5 (by decide) (by decide) (by decide +kernel) (by decide) thirteen h base
  exact ⟨join (a := a) (x := 0) a0 a1 a2 a3,
    join (a := b) (x := 135136) b0 b1 b2 b3,
    join (a := c) (x := 45046) c0 c1 c2 c3,
    join (a := d) (x := 90091) d0 d1 d2 d3⟩

theorem no_hits (h : Clear n) (he : n ≡ m [MOD 11341031857]) : ¬ Hits m := by
  have h0 := Four.skip he (by decide : 17 ∣ 11341031857) _ (h.2 17 (by unfold Tail; decide) 0)
  have h1 := Four.skip he (by decide : 17 ∣ 11341031857) _ (h.2 17 (by unfold Tail; decide) 1)
  have h2 := Four.skip he (by decide : 17 ∣ 11341031857) _ (h.2 17 (by unfold Tail; decide) 2)
  have h3 := Four.skip he (by decide : 17 ∣ 11341031857) _ (h.2 17 (by unfold Tail; decide) 6)
  have h4 := Four.skip he (by decide : 17 ∣ 11341031857) _ (h.2 17 (by unfold Tail; decide) 7)
  have h5 := Four.skip he (by decide : 353 ∣ 11341031857) _ (h.2 353 (by unfold Tail; decide) 3)
  have h6 := Four.skip he (by decide : 353 ∣ 11341031857) _ (h.2 353 (by unfold Tail; decide) 43)
  have h7 := Four.skip he (by decide : 353 ∣ 11341031857) _ (h.2 353 (by unfold Tail; decide) 47)
  have h8 := Four.skip he (by decide : 353 ∣ 11341031857) _ (h.2 353 (by unfold Tail; decide) 87)
  have h9 := Four.skip he (by decide : 1009 ∣ 11341031857) _ (h.2 1009 (by unfold Tail; decide) 12)
  have h10 := Four.skip he (by decide : 1009 ∣ 11341031857) _ (h.2 1009 (by unfold Tail; decide) 264)
  have h11 := Four.skip he (by decide : 1873 ∣ 11341031857) _ (h.2 1873 (by unfold Tail; decide) 29)
  have h12 := Four.skip he (by decide : 1873 ∣ 11341031857) _ (h.2 1873 (by unfold Tail; decide) 146)
  have h13 := Four.skip he (by decide : 1873 ∣ 11341031857) _ (h.2 1873 (by unfold Tail; decide) 263)
  have h14 := Four.skip he (by decide : 1873 ∣ 11341031857) _ (h.2 1873 (by unfold Tail; decide) 380)
  rintro (H|H|H|H|H|H|H|H|H|H|H|H|H|H|H)
  · exact h0 H
  · exact h1 H
  · exact h2 H
  · exact h3 H
  · exact h4 H
  · exact h5 H
  · exact h6 H
  · exact h7 H
  · exact h8 H
  · exact h9 H
  · exact h10 H
  · exact h11 H
  · exact h12 H
  · exact h13 H
  · exact h14 H

theorem tail_product : 2^(36036*2) ≡ 1 [MOD 11341031857] := by decide +kernel

theorem cannot (h : Clear (sum5 x y z u)) : False := by
  obtain ⟨a,b,c,d,hs,hh⟩ := prepare h
  obtain ⟨ha,hb,hc,hd⟩ := residues hs hh
  have he := reduce5 (a := a) (b := b) (c := c) (d := d) tail_product
  obtain ⟨i,hi⟩ := Four.index (by decide) (by decide : 0 < 2) ha
  obtain ⟨j,hj⟩ := Four.index (by decide) (by decide : 0 < 2) hb
  obtain ⟨k,hk⟩ := Four.index (by decide) (by decide : 0 < 2) hc
  obtain ⟨l,hl⟩ := Four.index (by decide) (by decide : 0 < 2) hd
  rw [hi,hj,hk,hl,add_zero] at he
  exact no_hits hs he (end16 i j k l)

#print axioms prepare
#print axioms residues
#print axioms cannot
end OrbitChain.Contact.Five
