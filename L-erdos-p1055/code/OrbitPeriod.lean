import OrbitChain
import Mathlib.NumberTheory.Multiplicity
import Mathlib.FieldTheory.Finite.Basic

/- Repeated affine sections of a missed orbit. -/
namespace OrbitChain.Period
variable {x a b q p k e C n j g r : ℕ}

theorem one_of_prime_power (hp : p.Prime) (hq : q.Prime) (hqp : q ≤ p)
    (hx : 1 ≤ x) (hd : q ∣ x^p-1) : q ∣ x-1 := by
  have he : x^p ≡ 1 [MOD q] :=
    ((Nat.modEq_iff_dvd' (Nat.one_le_pow _ _ hx)).mpr hd).symm
  have hq1 := hq.one_lt
  let _ : Fact q.Prime := ⟨hq⟩
  have hh : (x : ZMod q)^p = 1 := by
    simpa only [Nat.cast_pow,Nat.cast_one] using (ZMod.natCast_eq_natCast_iff _ _ _).mpr he
  have hn : (x : ZMod q) ≠ 0 := by
    intro hz
    rw [hz,zero_pow hp.ne_zero] at hh
    exact zero_ne_one hh
  have h1 := orderOf_dvd_of_pow_eq_one hh
  have h2 := ZMod.orderOf_dvd_card_sub_one hn
  have ho : orderOf (x : ZMod q) = 1 := by
    by_contra ht
    have := (hp.dvd_iff_eq ht).mp h1
    have := Nat.le_of_dvd (show 0 < q-1 by omega) h2
    omega
  have ht := pow_orderOf_eq_one (x : ZMod q)
  rw [ho,pow_one] at ht
  apply (Nat.modEq_iff_dvd' hx).mp
  apply (ZMod.natCast_eq_natCast_iff _ _ _).mp
  rw [Nat.cast_one,ht]

theorem drop_prime (hp : p.Prime) (ho : Odd e) (hx : 1 ≤ x)
    (h : e ∣ x^p-1) (hplus : p ∣ e → e*p ∣ x^p-1)
    (hbase : ∀ q, q.Prime → q ∣ e → q ∣ x-1) : e ∣ x-1 := by
  apply (Nat.dvd_iff_prime_pow_dvd_dvd _ _).mpr
  intro q i hq hd
  by_cases hi : i = 0
  · simp [hi]
  have hqe : q ∣ e := dvd_trans (dvd_pow_self _ hi) hd
  have hxq := hbase q hq hqe
  have hn : ¬q ∣ x := by
    intro h0
    exact hq.not_dvd_one ((Nat.dvd_sub_iff_right hx h0).mp hxq)
  have hl := Nat.emultiplicity_pow_sub_pow hq (ho.of_dvd_nat hqe) hxq hn p
  rw [one_pow] at hl
  rw [pow_dvd_iff_le_emultiplicity]
  by_cases heq : q = p
  · subst q
    rw [hp.emultiplicity_self] at hl
    have hu : p^(i+1) ∣ x^p-1 := by
      rw [pow_succ]
      exact dvd_trans (Nat.mul_dvd_mul hd (dvd_refl p)) (hplus hqe)
    rw [pow_dvd_iff_le_emultiplicity,hl,Nat.cast_add,Nat.cast_one] at hu
    exact (ENat.add_le_add_iff_right (by simp : (1:ℕ∞) ≠ ⊤)).mp hu
  · have hh : ¬q ∣ p := fun h0 => heq ((hp.dvd_iff_eq hq.ne_one).mp h0).symm
    rw [emultiplicity_eq_zero.mpr hh,add_zero] at hl
    rw [← hl,← pow_dvd_iff_le_emultiplicity]
    exact hd.trans h

theorem reduce_exponent (hp : p.Prime) (he : 1 < e) (hodd : Odd e)
    (hmax : p = e.maxPrimeFac) (hx : 1 ≤ x) (h : e*p ∣ x^p-1) :
    e ∣ x-1 := by
  apply drop_prime hp hodd hx ((dvd_mul_right e p).trans h) (fun _ => h)
  intro q hq hqe
  have hqp : q ≤ p := hmax.symm ▸ Nat.le_maxPrimeFac (by omega) hq hqe
  exact one_of_prime_power hp hq hqp hx (dvd_trans (dvd_mul_of_dvd_left hqe p) h)

theorem square_test (hp : p.Prime) (hodd : Odd p) (ha : 1 ≤ a)
    (hd : p^2 ∣ a^k-1) (hn : ¬p ∣ k) : p^2 ∣ a^(p-1)-1 := by
  have hk : k ≠ 0 := by rintro rfl; exact hn (dvd_zero _)
  have hp1 := hp.one_lt
  have hh : ¬p ∣ a := by
    intro h0
    have h1 := Nat.one_le_pow k a ha
    have h2 := dvd_pow h0 hk
    exact hp.not_dvd_one ((Nat.dvd_sub_iff_right h1 h2).mp
      (dvd_trans (dvd_pow_self _ (by decide : 2 ≠ 0)) hd))
  have h0 := Nat.ModEq.pow_card_sub_one_eq_one hp (hp.coprime_iff_not_dvd.mpr hh).symm
  have h1 := (Nat.modEq_iff_dvd' (Nat.one_le_pow _ _ ha)).mp h0.symm
  have h2 := Nat.emultiplicity_pow_sub_pow hp hodd h1
    (fun h => hh (hp.dvd_of_dvd_pow h)) k
  rw [one_pow,emultiplicity_eq_zero.mpr hn,add_zero] at h2
  rw [pow_dvd_iff_le_emultiplicity,← h2,← pow_dvd_iff_le_emultiplicity,
    ← pow_mul,Nat.mul_comm,pow_mul]
  have ht := ((Nat.modEq_iff_dvd' (Nat.one_le_pow _ _ ha)).mpr hd).pow (p-1)
  rw [one_pow] at ht
  exact (Nat.modEq_iff_dvd' (Nat.one_le_pow _ _ (Nat.one_le_pow _ _ ha))).mp ht

#print axioms reduce_exponent
#print axioms square_test

/-- If the slope equals one modulo p, the offset must vanish there too. -/
theorem translated {f : ℕ → ℕ} (hp : p.Prime) (ha : 1 ≤ a)
    (hd : p ∣ a-1) (hr : p ≤ r+1)
    (hu : ∀ i ≤ r, p < f i ∧ (f i).Prime)
    (hs : ∀ i < r, f i + C = a*f (i+1)) : p ∣ C := by
  by_contra hn
  have he : a ≡ 1 [MOD p] := ((Nat.modEq_iff_dvd' ha).mpr hd).symm
  have hil (i : ℕ) (hi : i ≤ r) : f i ≡ f 0+i*C [MOD p] := by
    induction i with
    | zero => simp; rfl
    | succ i ih =>
      have hh := he.mul_right (f (i+1))
      rw [one_mul,← hs i (by omega)] at hh
      rw [Nat.succ_mul,← Nat.add_assoc]
      exact hh.symm.trans ((ih (by omega)).add_right C)
  obtain ⟨z,_,hz⟩ := Nat.exists_mul_mod_eq_one_of_coprime
    (hp.coprime_iff_not_dvd.mpr hn).symm hp.one_lt
  let c := p - f 0 % p
  let i := c*z%p
  have hi : i ≤ r := by have : i < p := Nat.mod_lt _ hp.pos; omega
  have he' : z*C ≡ 1 [MOD p] := by
    rw [Nat.mul_comm]
    exact hz.trans (Nat.mod_eq_of_lt hp.one_lt).symm
  have hc : i*C ≡ c [MOD p] := by
    apply ((Nat.mod_modEq (c*z) p).mul_right C).trans
    rw [Nat.mul_assoc]
    simpa only [mul_one] using he'.mul_left c
  have hdiv : p ∣ f i := by
    apply Nat.modEq_zero_iff_dvd.mp
    apply (hil i hi).trans
    apply ((Nat.mod_modEq (f 0) p).symm.add hc).trans
    rw [show f 0%p+c=p by unfold c; have := Nat.mod_lt (f 0) hp.pos; omega]
    exact Nat.modEq_zero_iff_dvd.mpr (dvd_refl _)
  have := (hu i hi).1
  have := hp.one_lt
  rcases (hu i hi).2.eq_one_or_self_of_dvd p hdiv with h|h <;> omega

/-- Arithmetic minimality of the period of C/(a^k-1) in base a. -/
def Full (a k C : ℕ) : Prop :=
  ∀ j : ℕ, 0 < j → j < k → ¬ a^k-1 ∣ C*(a^j-1)

def denom (a k C : ℕ) := (a^k-1) / Nat.gcd (a^k-1) C

theorem denom_spec (ha : 1 < a) (hk : 0 < k) :
    0 < denom a k C ∧ denom a k C ∣ a^k-1 ∧
    ∀ z : ℕ, denom a k C ∣ z ↔ a^k-1 ∣ C*z := by
  let N := a^k-1
  let d := Nat.gcd N C
  have hN : 0 < N := by unfold N; have := Nat.one_lt_pow hk.ne' ha; omega
  have hd : 0 < d := Nat.gcd_pos_of_pos_left _ hN
  have h1 : d ∣ N := Nat.gcd_dvd_left _ _
  have h2 : d ∣ C := Nat.gcd_dvd_right _ _
  have h3 := Nat.coprime_div_gcd_div_gcd (m := N) (n := C) hd
  refine ⟨Nat.div_pos (Nat.le_of_dvd hN h1) hd,Nat.div_dvd_of_dvd h1,fun z => ?_⟩
  change N/d ∣ z ↔ N ∣ C*z
  have he : N ∣ C*z ↔ N/d ∣ C/d*z := by
    conv_rhs => rw [← Nat.mul_dvd_mul_iff_left hd,← Nat.mul_assoc,Nat.mul_div_cancel' h1,Nat.mul_div_cancel' h2]
  rw [he]
  exact ⟨fun h => dvd_mul_of_dvd_right h _,h3.dvd_of_dvd_mul_left⟩

theorem full_largest {f : ℕ → ℕ} (ha : 1 < a) (heven : 2 ∣ a)
    (hk : 0 < k) (hc : 0 < C) (hc' : C < a^k-1) (hf : Full a k C)
    (hu : ∀ i ≤ r, a^k < f i ∧ (f i).Prime)
    (hs : ∀ i < r, f i + C = a^k*f (i+1)) :
    let p := (denom a k C).maxPrimeFac
    p.Prime ∧ p ∣ a^k-1 ∧
    (p ≤ r+1 → p ∣ C ∧ ¬p ∣ k ∧ p^2 ∣ a^k-1 ∧ p^2 ∣ a^(p-1)-1) := by
  intro p
  let e := denom a k C
  have ⟨he,hd,hspec⟩ := denom_spec (C := C) ha hk
  have he1 : 1 < e := by
    change 1 < denom a k C
    by_contra! h
    have hu' := (hspec 1).mp (by rw [show denom a k C = 1 by omega])
    rw [mul_one] at hu'
    have := Nat.le_of_dvd hc hu'
    omega
  have hp : p.Prime := Nat.prime_maxPrimeFac_of_one_lt he1
  have hp0 : p ∣ e := Nat.maxPrimeFac_dvd
  have hpn := dvd_trans hp0 hd
  refine ⟨hp,hpn,fun hr => ?_⟩
  have hpb := Nat.le_of_dvd (show 0 < a^k-1 by omega) hpn
  have hC := translated hp (by omega : 1 ≤ a^k) hpn hr
    (f := f) (fun i hi => ⟨by have := (hu i hi).1;omega,(hu i hi).2⟩) hs
  have hodd : Odd e := by
    apply Odd.of_dvd_nat _ hd
    have := dvd_pow heven hk.ne'
    rw [Nat.odd_iff]; omega
  have hep : e*p ∣ a^k-1 := by
    have hn : e*Nat.gcd (a^k-1) C = a^k-1 := Nat.div_mul_cancel (Nat.gcd_dvd_left _ _)
    exact (Nat.mul_dvd_mul (dvd_refl e) (Nat.dvd_gcd hpn hC)).trans (dvd_of_eq hn)
  have hnot : ¬p ∣ k := by
    rintro ⟨j,hj⟩
    have hj0 : 0 < j := Nat.pos_of_mul_pos_left (hj ▸ hk : 0 < p*j)
    have hjk : j < k := by have := Nat.mul_le_mul_right j hp.two_le; omega
    apply hf j hj0 hjk
    apply (hspec _).mp
    apply reduce_exponent hp he1 hodd rfl (Nat.one_le_pow _ _ ha.le)
    rw [← pow_mul,Nat.mul_comm j,← hj]
    exact hep
  have hsq : p^2 ∣ a^k-1 := by rw [sq]; exact (Nat.mul_dvd_mul hp0 (dvd_refl p)).trans hep
  exact ⟨hC,hnot,hsq,square_test hp (hodd.of_dvd_nat hp0) ha.le hsq hnot⟩

#print axioms full_largest
end OrbitChain.Period
