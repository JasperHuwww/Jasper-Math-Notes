import OrbitBackward
import Mathlib.NumberTheory.LegendreSymbol.QuadraticReciprocity

/- Two-sided tests for a terminal doubling run. -/
namespace OrbitChain.Window
open Contact

def Plus (n : ℕ) : Prop := n%8 = 1 ∨ n%8 = 7

variable {b v w L p q i t j : ℕ}

theorem plus_factors (hn : 0 < q)
    (h : ∀ p : ℕ, p.Prime → p ∣ q → Plus p) : Plus q := by
  induction q using Nat.recOnMul with
  | zero => omega
  | one => exact Or.inl rfl
  | prime p hp => exact h p hp (dvd_refl _)
  | mul a b ha hb =>
    have h1 := ha (Nat.pos_of_mul_pos_right hn)
      (fun p hp hd => h p hp (dvd_mul_of_dvd_left hd _))
    have h2 := hb (Nat.pos_of_mul_pos_left hn)
      (fun p hp hd => h p hp (dvd_mul_of_dvd_right hd _))
    unfold Plus at *
    rw [Nat.mul_mod]
    rcases h1 with h1|h1 <;> rcases h2 with h2|h2 <;> rw [h1,h2] <;> decide

theorem signs (hp : p.Prime) (hp2 : 2 < p) :
    (Plus p → (2:ZMod p)^(p/2) = 1) ∧ (¬Plus p → (2:ZMod p)^(p/2) = -1) := by
  let _ : Fact p.Prime := ⟨hp⟩
  have hn : (2:ZMod p) ≠ 0 := by
    have h := mt (ZMod.natCast_eq_zero_iff 2 p).mp
      (show ¬ p ∣ 2 from fun hd => by have := Nat.le_of_dvd (by decide : 0<2) hd; omega)
    simpa only [Nat.cast_ofNat] using h
  have he : Plus p ↔ (2:ZMod p)^(p/2) = 1 :=
    (ZMod.exists_sq_eq_two_iff (by omega : p ≠ 2)).symm.trans (ZMod.euler_criterion p hn)
  exact ⟨he.mp,fun h => (ZMod.pow_div_two_eq_neg_one_or_one p hn).resolve_left (mt he.mpr h)⟩

theorem avoid (hb : b-1 = 2^v*w) (hp : 1 < p) (hpb : p < b)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime) (hj : j ≤ L) :
    (1:ZMod p) + 2^(v+j)*w ≠ 0 := by
  intro he
  have hd : p ∣ 1+2^j*(b-1) := by
    apply (ZMod.natCast_eq_zero_iff _ _).mp
    rw [hb,← Nat.mul_assoc,← pow_add,Nat.add_comm j]
    push_cast
    exact he
  have hu := Nat.le_mul_of_pos_left (b-1) (Nat.two_pow_pos j)
  rcases (hprime _ hj).eq_one_or_self_of_dvd p hd with h|h <;> omega

theorem minus_small (hb : b-1 = 2^v*w) (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hp : p.Prime) (hp2 : 2 < p) (hpb : p < b) (hs : p ≤ L+2)
    (hw : w ≡ 2^i [MOD p]) : Plus p := by
  by_contra hn
  let d := p-1
  let n := v+i
  let r := p/2
  have hd : 0 < d := by unfold d; omega
  let j := (d - n%d + r)%d
  have hj : j ≤ L := by
    have h : j < d := Nat.mod_lt _ hd
    unfold d at *; omega
  have he : r ≡ n+j [MOD d] := by
    symm
    apply ((Nat.mod_modEq n d).symm.add (Nat.mod_modEq _ d)).trans
    rw [← Nat.add_assoc,Nat.add_sub_of_le (Nat.mod_lt n hd).le]
    exact Nat.add_mod_left _ _
  have hr : r < d := by unfold r d; omega
  have hre : r ≤ n+j := by
    have := (Nat.mod_eq_of_lt hr).symm.trans (show r%d = (n+j)%d from he)
    exact this.le.trans (Nat.mod_le _ _)
  obtain ⟨a,ha⟩ := (Nat.modEq_iff_dvd' hre).mp he
  have hpow : (2:ZMod p)^(v+j+i) = -1 := by
    have ht : v+j+i = r+d*a := by unfold n at *; omega
    have h1 : (2:ZMod p)^d = 1 := by
      have hh := Nat.ModEq.pow_card_sub_one_eq_one hp
        ((Nat.coprime_primes Nat.prime_two hp).mpr (by omega))
      simpa only [Nat.cast_pow,Nat.cast_ofNat,Nat.cast_one] using
        (ZMod.natCast_eq_natCast_iff _ _ _).mpr hh
    rw [ht,pow_add,pow_mul,h1,one_pow,mul_one]
    exact (signs hp hp2).2 hn
  apply avoid hb hp.one_lt hpb hprime hj
  rw [(ZMod.natCast_eq_natCast_iff _ _ _).mpr hw, Nat.cast_pow, Nat.cast_ofNat, ← pow_add,
    hpow, add_neg_cancel]

theorem minus_prime (hb : b-1 = 2^v*w) (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hq : 2 < q) (hqb : q < b) (hs : q ≤ 3*(L+2)) (ho : Odd q)
    (hminus : ¬Plus q) (hw : w = q+2^i) : q.Prime := by
  by_contra hn
  apply hminus
  apply plus_factors (by omega)
  intro p hp hd
  have hpq := Nat.le_of_dvd (by omega : 0 < q) hd
  have hp2 := hp.two_le
  have h2 : p ≠ 2 := fun h => ho.not_two_dvd_nat (h ▸ hd)
  have he : w ≡ 2^i [MOD p] := by
    rw [hw]
    simpa only [zero_add] using (Nat.modEq_zero_iff_dvd.mpr hd).add_right (2^i)
  apply minus_small hb hprime hp (by omega) (by omega) _ he
  obtain ⟨c,hc⟩ := hd
  have hcl : 3 ≤ c := by
    by_contra! h
    have : c = 0 ∨ c = 1 ∨ c = 2 := by omega
    rcases this with rfl|rfl|rfl
    · simp at hc; omega
    · rw [mul_one] at hc; exact hn (hc.symm ▸ hp)
    · apply ho.not_two_dvd_nat; rw [hc]; exact dvd_mul_left _ _
  have := Nat.mul_le_mul_left p hcl
  omega

theorem plus_prime (hb : b-1 = 2^v*w) (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hq : 2 < q) (hqb : q < b) (hs : q ≤ (L+2)^2) (ho : Odd q)
    (hw : q = w+2^i) : q.Prime := by
  by_contra hn
  have h1 := Nat.minFac_sq_le_self (by omega : 0 < q) hn
  have h2 : q.minFac ≤ L+2 := by nlinarith
  have h3 := Nat.minFac_prime (by omega : q ≠ 1)
  have h4 := Nat.minFac_dvd q
  have h5 : q.minFac ≠ 2 := fun h => ho.not_two_dvd_nat (h ▸ h4)
  have h6 := h3.two_le
  have h7 := Nat.minFac_le (by omega : 0 < q)
  exact backward_rough hb hprime h3 (by omega) (by omega) h2 i (hw ▸ h4)

theorem plus_hit (hb : b-1 = 2^v*w) (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hp : p.Prime) (hp2 : 2 < p) (hpb : p < b) (hw : p = w+2^i)
    (ht : Plus p ∨ Even t) (hj : j ≤ L) (he : v+j+i = t*(p/2)) : False := by
  have hs : (2:ZMod p)^(v+j+i) = 1 := by
    rw [he,Nat.mul_comm t,pow_mul]
    rcases ht with h|h
    · rw [(signs hp hp2).1 h,one_pow]
    · by_cases h0 : Plus p
      · rw [(signs hp hp2).1 h0,one_pow]
      · rw [(signs hp hp2).2 h0,h.neg_one_pow]
  have hw' : (w:ZMod p)+2^i = 0 := by
    have h := (ZMod.natCast_eq_zero_iff (w+2^i) p).mpr (by rw [← hw])
    simpa only [Nat.cast_add,Nat.cast_pow,Nat.cast_ofNat] using h
  apply avoid hb hp.one_lt hpb hprime hj
  rw [eq_neg_of_add_eq_zero_left hw',mul_neg,← pow_add,hs, add_neg_cancel]

theorem minus_hit (hb : b-1 = 2^v*w) (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hp : p.Prime) (hp2 : 2 < p) (hpb : p < b) (hw : w = p+2^i)
    (hn : ¬ Plus p) (ht : Odd t) (hj : j ≤ L) (he : v+j+i = t*(p/2)) : False := by
  have hs : (2:ZMod p)^(v+j+i) = -1 := by
    rw [he,Nat.mul_comm t,pow_mul,(signs hp hp2).2 hn,ht.neg_one_pow]
  apply avoid hb hp.one_lt hpb hprime hj
  rw [hw,Nat.cast_add,ZMod.natCast_self,zero_add,Nat.cast_pow,Nat.cast_ofNat,
    ← pow_add,hs,add_neg_cancel]

variable {u k : ℕ}

theorem plus_slot_wide (hb : b-1 = 2^v*w) (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hu : L < u) (hu' : u < 2*L) (hb' : 8*L < b) (hw : w = 2*u+1)
    (hk : 2 ≤ k) (hk' : 2^k ≤ 2*L) (ht : Plus w ∨ Even t)
    (lo : v+(k+1) ≤ t*(u+2^k)) (hi : t*(u+2^k) ≤ v+L+(k+1)) : False := by
  let p := w + 2^(k+1)
  have he : p = 2*(u+2^k)+1 := by unfold p; rw [hw,pow_succ]; omega
  have hp2 : 2 < p := by have := Nat.two_pow_pos k; omega
  have hpb : p < b := by omega
  have hs : p ≤ (L+2)^2 := by nlinarith
  have hp := plus_prime hb hprime hp2 hpb hs (Nat.odd_iff.mpr (by omega))
    (i := k+1) rfl
  have hd : 8 ∣ 2^(k+1) := Nat.pow_dvd_pow 2 (show 3 ≤ k+1 by omega)
  have hm : p%8 = w%8 := by
    unfold p
    rw [Nat.add_mod,Nat.dvd_iff_mod_eq_zero.mp hd,Nat.add_zero, Nat.mod_mod]
  have ht' : Plus p ∨ Even t := by unfold Plus; rw [hm]; exact ht
  apply plus_hit hb hprime hp hp2 hpb (i := k+1) rfl ht'
    (j := t*(u+2^k) - (v+(k+1))) (by omega)
  rw [show p/2 = u+2^k by omega]
  omega

theorem plus_slot (hb : b-1 = 2^v*w) (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hu : L < u) (hu' : 2*u ≤ 3*L) (hb' : 8*L < b) (hw : w = 2*u+1)
    (hk : 2 ≤ k) (hk' : 2^k ≤ 2*L) (ht : Plus w ∨ Even t)
    (lo : v+(k+1) ≤ t*(u+2^k)) (hi : t*(u+2^k) ≤ v+L+(k+1)) : False :=
  plus_slot_wide hb hprime hu (by omega) hb' hw hk hk' ht lo hi

theorem minus_slot (hb : b-1 = 2^v*w) (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hu : L < u) (hu' : 2*u ≤ 3*L) (hb' : 8*L < b) (hw : w = 2*u+1)
    (hk : 2 ≤ k) (hk' : 2^k ≤ L) (hn : ¬Plus w) (ht : Odd t)
    (lo : v+(k+1) ≤ t*(u-2^k)) (hi : t*(u-2^k) ≤ v+L+(k+1)) : False := by
  let p := w - 2^(k+1)
  have he : p = 2*(u-2^k)+1 := by unfold p; rw [hw,pow_succ]; omega
  have hp2 : 2 < p := by omega
  have hpb : p < b := by have := Nat.sub_le u (2^k); omega
  have hs : p ≤ 3*(L+2) := by have := Nat.sub_le u (2^k); omega
  have hw' : w = p+2^(k+1) := by rw [pow_succ]; omega
  have hd : 8 ∣ 2^(k+1) := Nat.pow_dvd_pow 2 (show 3 ≤ k+1 by omega)
  have hm : w%8 = p%8 := by
    rw [hw',Nat.add_mod,Nat.dvd_iff_mod_eq_zero.mp hd,Nat.add_zero, Nat.mod_mod]
  have hn' : ¬ Plus p := by unfold Plus at hn; rw [hm] at hn; exact hn
  have hp := minus_prime hb hprime hp2 hpb hs (Nat.odd_iff.mpr (by omega)) hn' hw'
  apply minus_hit hb hprime hp hp2 hpb hw' hn' ht
    (j := t*(u-2^k) - (v+(k+1))) (by omega)
  rw [show p/2 = u-2^k by omega]
  omega

theorem remainder_wide (hb : b-1 = 2^v*w) (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hu : L < u) (hu' : u < 2*L) (hb' : 8*L < b) (hw : w = 2*u+1)
    (ho : Odd (u+1)) (hL : 35 ≤ L) :
    0 < v%u ∧ v%u + L < u := by
  have hp : (u+1).Prime := by
    by_contra hn
    obtain ⟨p,hp,h2,hl⟩ := (Nat.not_prime_iff_exists_dvd_lt (by omega : 2 ≤ u+1)).mp hn
    obtain ⟨q,hq,hq'⟩ := Nat.exists_prime_and_dvd (by omega : p ≠ 1)
    have hdiv := dvd_trans hq' hp
    have hne : q ≠ 2 := fun h => ho.not_two_dvd_nat (h ▸ hdiv)
    have hle := Nat.le_of_dvd (by omega : 0 < p) hq'
    have hq2 := hq.two_le
    have hqL : q ≤ L+2 := by
      obtain ⟨c,hc⟩ := hdiv
      have hh : 2 ≤ c := by
        by_contra! h
        have : c = 0 ∨ c = 1 := by omega
        rcases this with rfl|rfl <;> simp at hc; omega
      have := Nat.mul_le_mul_left q hh
      omega
    apply backward_rough hb hprime hq (by omega) (by omega) hqL 0
    rw [show w+2^0 = 2*(u+1) by omega]
    exact dvd_mul_of_dvd_right hdiv _
  have hx (j : ℕ) (hj : j ≤ L) (hd : u ∣ v+j) : False := by
    obtain ⟨t,ht⟩ := hd
    have hp2 : 2 < u+1 := by omega
    have hper := Nat.ModEq.pow_card_sub_one_eq_one hp
      ((Nat.coprime_primes Nat.prime_two hp).mpr (by omega))
    rw [Nat.add_sub_cancel] at hper
    have he : (2 : ZMod (u+1))^(v+j) = 1 := by
      rw [ht,pow_mul]
      have h := (ZMod.natCast_eq_natCast_iff _ _ _).mpr hper
      push_cast at h
      rw [h,one_pow]
    apply avoid hb hp.one_lt (by omega) hprime hj
    rw [he,one_mul,← Nat.cast_one (R := ZMod (u+1)),← Nat.cast_add]
    apply (ZMod.natCast_eq_zero_iff _ _).mpr
    rw [show 1+w = 2*(u+1) by omega]
    exact dvd_mul_left _ _
  have h0 : 0 < v%u := Nat.pos_of_ne_zero fun h => hx 0 (by omega)
    (Nat.dvd_iff_mod_eq_zero.mpr h)
  refine ⟨h0,?_⟩
  by_contra! h
  apply hx (u-v%u) (by omega)
  apply Nat.modEq_zero_iff_dvd.mp
  apply ((Nat.mod_modEq v u).symm.add_right _).trans
  rw [Nat.add_sub_of_le (Nat.mod_lt v (by omega : 0 < u)).le]
  exact Nat.modEq_zero_iff_dvd.mpr (dvd_refl _)

theorem remainder (hb : b-1 = 2^v*w) (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hu : L < u) (hu' : 2*u ≤ 3*L) (hb' : 8*L < b) (hw : w = 2*u+1)
    (ho : Odd (u+1)) (hL : 35 ≤ L) :
    0 < v%u ∧ v%u + L < u :=
  remainder_wide hb hprime hu (by omega) hb' hw ho hL

#print axioms plus_slot
#print axioms minus_slot
#print axioms remainder
end OrbitChain.Window
