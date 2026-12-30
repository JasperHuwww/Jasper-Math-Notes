import OrbitShift

/- Lift a simultaneous additive relation between powers of two.
   All finite order checks and all lifts are kernel computations. -/
namespace OrbitChain.Contact

variable {b v w L d u z x p m r H : ℕ}

theorem reduce_exponent (h : 2^(m*r) ≡ 1 [MOD p]) (t : ℕ) :
    2^(m*t) ≡ 2^(m*(t%r)) [MOD p] := by
  conv => lhs; rw [← Nat.div_add_mod t r, Nat.mul_add,← Nat.mul_assoc,pow_add,pow_mul]
  simpa only [one_pow,one_mul] using (h.pow (t/r)).mul_right (2^(m*(t%r)))

theorem lift_pair (hp : p.Prime) (hp2 : 2 < p)
    (hr : 0 < r) (he : p-1 = m*r)
    (ht : ∀ a c : Fin r, (2^(m*a.val)+1)%p = 2^(m*c.val+1)%p →
      a.val = 0 ∧ c.val = 0)
    (hd : m ∣ d) (hx : m ∣ x) (h : 2^d+1 ≡ 2^(x+1) [MOD p]) :
    p-1 ∣ d ∧ p-1 ∣ x := by
  obtain ⟨i,rfl⟩ := hd
  obtain ⟨j,rfl⟩ := hx
  have hh : 2^(m*r) ≡ 1 [MOD p] := by
    rw [← he]
    exact Nat.ModEq.pow_card_sub_one_eq_one hp
      ((Nat.coprime_primes Nat.prime_two hp).mpr (by omega))
  have hs : 2^(m*(i%r))+1 ≡ 2^(m*(j%r)+1) [MOD p] := by
    rw [pow_succ] at h ⊢
    exact ((reduce_exponent hh i).add_right 1).symm.trans
      (h.trans ((reduce_exponent hh j).mul_right 2))
  obtain ⟨h1,h2⟩ := ht ⟨_,Nat.mod_lt i hr⟩ ⟨_,Nat.mod_lt j hr⟩ hs
  rw [he]
  exact ⟨mul_dvd_mul_left _ (Nat.dvd_iff_mod_eq_zero.mpr h1),
    mul_dvd_mul_left _ (Nat.dvd_iff_mod_eq_zero.mpr h2)⟩

theorem signed_relation (hb : b-1 = 2^v*w)
    (hp : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hw : Signed w d u z)
    (hpr : p.Prime) (hp2 : 2 < p)
    (hc : ∀ i : Fin (p-1), 2^i.val % p = 1 → i.val = 0)
    (hpb : p < b) (hpl : p ≤ L+2) (hdiv : p-1 ∣ H)
    (he : x+1+u = H*(u+1)+z) :
    2^d+1 ≡ 2^(x+1) [MOD p] := by
  have ht := sweep_dvd hpr.one_lt hpb (sweep_of_order hpr hp2 hc) hpl hp
  have hco : p.Coprime 2 := (Nat.coprime_primes hpr Nat.prime_two).mpr (by omega)
  rw [hb] at ht
  have hd : w ≡ 0 [MOD p] := Nat.modEq_zero_iff_dvd.mpr
    ((hco.pow_right v).dvd_of_dvd_mul_left ht)
  have heq : 2^u*(2^d+1) ≡ 2^z [MOD p] := by
    rcases hw with heq|heq
    · simpa only [heq,zero_add] using hd.add_right (2^z)
    · exact (show 2^z ≡ 2^u*(2^d+1) [MOD p] by
        simpa only [heq,zero_add] using hd.add_right (2^u*(2^d+1))).symm
  have hh : 2^H ≡ 1 [MOD p] := by
    obtain ⟨q,hq⟩ := hdiv
    rw [hq,pow_mul]
    simpa only [one_pow] using (Nat.ModEq.pow_card_sub_one_eq_one hpr hco.symm).pow q
  apply Nat.ModEq.cancel_left_of_coprime (hco.pow_right u)
  rw [← pow_add (2:ℕ) u, Nat.add_comm u, he,pow_add,pow_mul]
  apply heq.trans
  simpa only [one_pow,one_mul] using ((hh.pow (u+1)).mul_right (2^z)).symm

#print axioms lift_pair
#print axioms signed_relation

def Forced (d x n : ℕ) : Prop := n ∣ d ∧ n ∣ x

theorem advance {B C : ℕ}
    (hrel : ∀ p : ℕ, p.Prime → 2 < p →
      (∀ i : Fin (p-1), 2^i.val % p = 1 → i.val = 0) →
      p ≤ B → p-1 ∣ H → 2^d+1 ≡ 2^(x+1) [MOD p])
    (h : Forced d x C) (hpr : p.Prime) (hp2 : 2 < p)
    (hc : ∀ i : Fin (p-1), 2^i.val % p = 1 → i.val = 0)
    (hb : p ≤ B) (hdiv : p-1 ∣ H)
    (hm : m ∣ C) (hr : 0 < r) (he : p-1 = m*r)
    (ht : ∀ a c : Fin r, (2^(m*a.val)+1)%p = 2^(m*c.val+1)%p →
      a.val = 0 ∧ c.val = 0) :
    Forced d x (Nat.lcm C (p-1)) := by
  obtain ⟨hl,hh⟩ := lift_pair hpr hp2 hr he ht (dvd_trans hm h.1) (dvd_trans hm h.2)
    (hrel p hpr hp2 hc hb hdiv)
  exact ⟨Nat.lcm_dvd h.1 hl, Nat.lcm_dvd h.2 hh⟩

set_option maxHeartbeats 24000000 in
set_option maxRecDepth 16384 in
theorem force_signed (hb : b-1 = 2^v*w)
    (hp : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hw : Signed w d u z) (hb' : 2131 < b) (hL : 2129 ≤ L) :
    54445993398467509538700 ∣ d ∧ u+1 ≡ z [MOD 54445993398467509538700] := by
  let x := 54445993398467509538699*(u+1)+z
  have he : x+1+u = 54445993398467509538700*(u+1)+z := by unfold x;omega
  have rel : ∀ p : ℕ, p.Prime → 2 < p →
      (∀ i : Fin (p-1), 2^i.val % p = 1 → i.val = 0) →
      p ≤ 2131 → p-1 ∣ 54445993398467509538700 → 2^d+1 ≡ 2^(x+1) [MOD p] := by
    intro p hpr hp2 hc hbd hdiv
    exact signed_relation hb hp hw hpr hp2 hc (by omega) (by omega) hdiv he
  have h : Forced d x 1 := ⟨one_dvd _,one_dvd _⟩
  have h : Forced d x 2 := advance (p := 3) (m := 1) (r := 2) rel h
    (by decide +kernel) (by decide) (by decide +kernel) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide +kernel)
  have h : Forced d x 4 := advance (p := 5) (m := 2) (r := 2) rel h
    (by decide +kernel) (by decide) (by decide +kernel) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide +kernel)
  have h : Forced d x 12 := advance (p := 13) (m := 4) (r := 3) rel h
    (by decide +kernel) (by decide) (by decide +kernel) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide +kernel)
  have h : Forced d x 36 := advance (p := 19) (m := 6) (r := 3) rel h
    (by decide +kernel) (by decide) (by decide +kernel) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide +kernel)
  have h : Forced d x 180 := advance (p := 61) (m := 12) (r := 5) rel h
    (by decide +kernel) (by decide) (by decide +kernel) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide +kernel)
  have h : Forced d x 1980 := advance (p := 67) (m := 6) (r := 11) rel h
    (by decide +kernel) (by decide) (by decide +kernel) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide +kernel)
  have h : Forced d x 9900 := advance (p := 101) (m := 20) (r := 5) rel h
    (by decide +kernel) (by decide) (by decide +kernel) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide +kernel)
  have h : Forced d x 128700 := advance (p := 131) (m := 10) (r := 13) rel h
    (by decide +kernel) (by decide) (by decide +kernel) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide +kernel)
  have h : Forced d x 1158300 := advance (p := 163) (m := 18) (r := 9) rel h
    (by decide +kernel) (by decide) (by decide +kernel) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide +kernel)
  have h : Forced d x 8108100 := advance (p := 211) (m := 30) (r := 7) rel h
    (by decide +kernel) (by decide) (by decide +kernel) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide +kernel)
  have h : Forced d x 154053900 := advance (p := 419) (m := 22) (r := 19) rel h
    (by decide +kernel) (by decide) (by decide +kernel) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide +kernel)
  have h : Forced d x 2618916300 := advance (p := 443) (m := 26) (r := 17) rel h
    (by decide +kernel) (by decide) (by decide +kernel) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide +kernel)
  have h : Forced d x 18332414100 := advance (p := 491) (m := 70) (r := 7) rel h
    (by decide +kernel) (by decide) (by decide +kernel) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide +kernel)
  have h : Forced d x 531640008900 := advance (p := 523) (m := 18) (r := 29) rel h
    (by decide +kernel) (by decide) (by decide +kernel) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide +kernel)
  have h : Forced d x 6911320115700 := advance (p := 677) (m := 52) (r := 13) rel h
    (by decide +kernel) (by decide) (by decide +kernel) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide +kernel)
  have h : Forced d x 158960362661100 := advance (p := 829) (m := 36) (r := 23) rel h
    (by decide +kernel) (by decide) (by decide +kernel) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide +kernel)
  have h : Forced d x 7471137045071700 := advance (p := 941) (m := 20) (r := 47) rel h
    (by decide +kernel) (by decide) (by decide +kernel) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide +kernel)
  have h : Forced d x 321258892938083100 := advance (p := 1291) (m := 30) (r := 43) rel h
    (by decide +kernel) (by decide) (by decide +kernel) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide +kernel)
  have h : Forced d x 2248812250566581700 := advance (p := 1373) (m := 196) (r := 7) rel h
    (by decide +kernel) (by decide) (by decide +kernel) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide +kernel)
  have h : Forced d x 69713179767564032700 := advance (p := 1427) (m := 46) (r := 31) rel h
    (by decide +kernel) (by decide) (by decide +kernel) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide +kernel)
  have h : Forced d x 766844977443204359700 := advance (p := 1453) (m := 132) (r := 11) rel h
    (by decide +kernel) (by decide) (by decide +kernel) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide +kernel)
  have h : Forced d x 54445993398467509538700 := advance (p := 2131) (m := 30) (r := 71) rel h
    (by decide +kernel) (by decide) (by decide +kernel) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide +kernel)
  refine ⟨h.1,?_⟩
  have hz : x ≡ 0 [MOD 54445993398467509538700] := Nat.modEq_zero_iff_dvd.mpr h.2
  have hq := (hz.add_right 1).add_right u
  rw [he,zero_add,Nat.add_comm 1 u] at hq
  exact hq.symm.trans (by change (54445993398467509538700*(u+1)+z)%54445993398467509538700 = z%54445993398467509538700;simp [Nat.add_mod])

#print axioms force_signed
end OrbitChain.Contact
