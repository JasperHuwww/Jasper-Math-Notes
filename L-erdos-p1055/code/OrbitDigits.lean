import OrbitPeriod

/- Detect intermediate vertices by rounding upwards at powers of two. -/
namespace OrbitChain.Period
variable {M x y z C k j i e c p t s n : ℕ}

def Probes (M x k : ℕ) : Prop :=
  ∀ j ≤ k, ∀ v : ℕ, Odd v → x ≤ 2^j*v → 2^j*v < x+2^j → M < v ∧ v.Prime

theorem probes_of_path {u a : ℕ → ℕ}
    (hu : ∀ i ≤ t, M < u i ∧ (u i).Prime)
    (hs : ∀ i < t, 2 ≤ a i ∧ u i+1 = a i * u (i+1))
    (hd : ∏ i ∈ Finset.range t, a i = 2^k) : Probes M (u 0) k := by
  induction t generalizing k u a with
  | zero =>
    simp only [Finset.range_zero,Finset.prod_empty] at hd
    have := Nat.lt_two_pow_self (n := k)
    intro j hj v hv hl hr
    rw [show j=0 by omega,pow_zero,one_mul] at hl hr
    rw [show v=u 0 by omega]
    exact hu 0 le_rfl
  | succ t ih =>
    rw [Finset.prod_range_succ' a] at hd
    obtain ⟨hl,he⟩ := hs 0 (by omega)
    have hdiv : a 0 ∣ 2^k := by rw [← hd]; exact dvd_mul_left _ _
    obtain ⟨l,hlk,heq⟩ := (Nat.dvd_prime_pow Nat.prime_two).mp hdiv
    rw [heq] at hd he hl
    have hrest : (∏ i ∈ Finset.range t, a (i+1)) = 2^(k-l) := by
      apply Nat.eq_of_mul_eq_mul_right (Nat.two_pow_pos l)
      rw [hd,← pow_add,Nat.sub_add_cancel hlk]
    have ht := ih (u := fun i => u (i+1)) (a := fun i => a (i+1))
      (fun i hi => hu _ (by omega)) (fun i hi => hs _ (by omega)) hrest
    intro j hj v hv hlo hhi
    by_cases hj0 : j = 0
    · rw [hj0,pow_zero,one_mul] at hlo hhi
      rw [show v=u 0 by omega]
      exact hu 0 (by omega)
    rcases lt_or_ge j l with hjl|hjl
    · have h1 : 2^j ∣ u 0+1 := by rw [he]; exact dvd_mul_of_dvd_left (Nat.pow_dvd_pow _ hjl.le) _
      have h2 : u 0+1 ≤ 2^j*v := by
        have h5 := Nat.lt_two_pow_self (n := j)
        by_contra! h
        have h6 : u 0 = 2^j*v := by omega
        have h7 : 2^j ∣ 1 := (Nat.dvd_add_iff_right (show 2^j ∣ u 0 by rw [h6];exact dvd_mul_right _ _)).mpr h1
        have := Nat.le_of_dvd (by decide : 0 < 1) h7
        omega
      have h3 : 2^j ∣ 2^j*v-(u 0+1) := Nat.dvd_sub (dvd_mul_right _ _) h1
      have h4 : 2^j*v = u 0+1 := by
        by_contra hn
        have := Nat.le_of_dvd (show 0 < 2^j*v-(u 0+1) by omega) h3
        omega
      have h5 : 2^(j+1) ∣ 2^j*v := by
        rw [h4,he]
        exact dvd_mul_of_dvd_left (Nat.pow_dvd_pow _ hjl) _
      rw [pow_succ,Nat.mul_dvd_mul_iff_left (Nat.two_pow_pos j)] at h5
      exact False.elim (hv.not_two_dvd_nat h5)
    · apply ht (j-l) (by omega) v hv
      all_goals
        rw [show 2^j = 2^l * 2^(j-l) by rw [← pow_add,Nat.add_sub_of_le hjl], Nat.mul_assoc] at hlo hhi
      · by_contra! hn
        have H := Nat.mul_le_mul_left (2^l) (show 2^(j-l)*v+1 ≤ u (0+1) by exact hn)
        rw [Nat.mul_add,mul_one] at H
        omega
      · apply Nat.lt_of_mul_lt_mul_left (show 2^l*(2^(j-l)*v) < 2^l*(u (0+1)+2^(j-l)) from ?_)
        rw [Nat.mul_add]
        omega

#print axioms probes_of_path

/-- A rational center whose denominator divides 2^j-1 forces actual
    odd rounded quotients at all multiples of j up to the end. -/
theorem rounded (he : 1 < e) (hce : c < e) (ho : Odd c)
    (hj : 0 < j) (hmod : e ∣ 2^j-1) (hz : e ∣ z+c)
    (hx : e*x = 2^(j*p)*z+c) (hy : Odd (z+c))
    (hpr : Probes M x (j*p)) :
    ∃ f : ℕ → ℕ, ∀ i ≤ p, e*f i = 2^(j*(p-i))*z+c ∧ M < f i ∧ (f i).Prime := by
  have hpow (d : ℕ) : 2^(j*d) ≡ 1 [MOD e] := by
    rw [pow_mul]
    have hh : 2^j ≡ 1 [MOD e] := ((Nat.modEq_iff_dvd' (Nat.two_pow_pos j)).mpr hmod).symm
    simpa only [one_pow] using hh.pow d
  let f := fun i : ℕ => (2^(j*(p-i))*z+c)/e
  refine ⟨f,fun i hi => ?_⟩
  have hf : e*f i = 2^(j*(p-i))*z+c := by
    apply Nat.mul_div_cancel'
    have hh := ((hpow (p-i)).mul_right z).add_right c
    rw [one_mul] at hh
    exact (hh.dvd_iff (dvd_refl _)).mpr hz
  refine ⟨hf,?_⟩
  have hfodd : Odd (f i) := by
    apply Odd.of_dvd_nat _ (dvd_mul_left (f i) e)
    rw [hf]
    rcases hi.eq_or_lt with h|h
    · simpa [h] using hy
    · have h2 := Nat.pow_dvd_pow 2 (show 1 ≤ j*(p-i) from Nat.mul_pos hj (by omega))
      have h3 := dvd_mul_of_dvd_left h2 z
      have := Nat.odd_iff.mp ho
      rw [Nat.odd_iff];omega
  have heq : e*(2^(j*i)*f i)+c = e*x+2^(j*i)*c := by
    rw [Nat.mul_left_comm e,hf,Nat.mul_add,← Nat.mul_assoc,← pow_add,← Nat.mul_add,
      Nat.add_sub_of_le hi,hx]
    omega
  have hc' := Nat.le_mul_of_pos_left c (Nat.two_pow_pos (j*i))
  have hlt : 2^(j*i)*c < e*2^(j*i) := by
    rw [Nat.mul_comm e]
    exact Nat.mul_lt_mul_of_pos_left hce (Nat.two_pow_pos _)
  apply hpr (j*i) (Nat.mul_le_mul_left j hi) _ hfodd
  · exact Nat.le_of_mul_le_mul_left (by omega : e*x ≤ e*(2^(j*i)*f i)) (by omega)
  · apply Nat.lt_of_mul_lt_mul_left (show e*(2^(j*i)*f i) < e*(x+2^(j*i)) from ?_)
    rw [Nat.mul_add]; omega

theorem shrink (hp : p.Prime) (hmax : p = e.maxPrimeFac)
    (he : 1 < e) (heo : Odd e) (hce : c < e) (ho : Odd c) (hpc : ¬p ∣ c)
    (hj : 0 < j) (hmod : e*p ∣ 2^(j*p)-1) (hz : e ∣ z+c)
    (hx : e*x = 2^(j*p)*z+c) (hy : Odd (z+c))
    (hpr : Probes M x (j*p)) (hM : p ≤ M) :
    e*p ∣ 2^j-1 := by
  have h := reduce_exponent hp he heo hmax (Nat.two_pow_pos j) (by rwa [← pow_mul])
  obtain ⟨f,hf⟩ := rounded he hce ho hj h hz hx hy hpr
  obtain ⟨B,hB⟩ := h
  have hstep : ∀ i < p, f i+B*c=2^j*f (i+1) := by
    intro i hi
    have hm : 2^(j*(p-i)) = 2^j*2^(j*(p-(i+1))) := by
      rw [← pow_add,Nat.add_comm j,← Nat.mul_succ,show (p-(i+1)).succ=p-i by omega]
    apply Nat.mul_left_cancel (show 0 < e by omega)
    rw [Nat.mul_add,(hf i hi.le).1,Nat.mul_left_comm e (2^j),(hf _ hi).1,hm]
    have hbj : 2^j=e*B+1 := by have := Nat.two_pow_pos j;omega
    rw [hbj];ring
  have hpe : p ∣ e := by rw [hmax]; exact Nat.maxPrimeFac_dvd
  have hd := translated hp (Nat.two_pow_pos j) (hB.symm ▸ dvd_mul_of_dvd_left hpe B : p ∣ 2^j-1)
    (by omega : p ≤ p+1)
    (f := f) (fun i hi => ⟨hM.trans_lt (hf i hi).2.1,(hf i hi).2.2⟩) hstep
  rw [hB]
  exact Nat.mul_dvd_mul (dvd_refl e) ((hp.dvd_mul.mp hd).resolve_right hpc)

#print axioms rounded
#print axioms shrink

theorem descend (hp : p.Prime) (hmax : p = e.maxPrimeFac)
    (he : 1 < e) (heo : Odd e) (hce : c < e) (ho : Odd c) (hpc : ¬p ∣ c)
    (hk : 0 < k) (hmod : e*p ∣ 2^k-1) (hz : e ∣ z+c)
    (hx : e*x = 2^k*z+c) (hy : Odd (z+c))
    (hpr : Probes M x k) (hM : p ≤ M) :
    p^2 ∣ 2^(p-1)-1 := by
  induction k using Nat.strong_induction_on generalizing z with
  | ind k ih =>
    by_cases hd : p ∣ k
    · obtain ⟨j,hj⟩ := hd
      rw [Nat.mul_comm] at hj
      subst k
      have hj' := Nat.pos_of_mul_pos_right hk
      have hlt : j < j*p := by have := Nat.mul_le_mul_left j hp.two_le; omega
      have h := shrink hp hmax he heo hce ho hpc hj' hmod hz hx hy hpr hM
      have hd' := dvd_trans (dvd_mul_right e p) h
      obtain ⟨f,hf⟩ := rounded he hce ho hj' hd' hz hx hy hpr
      let z' := 2^(j*(p-1))*z
      have hp1 := hp.one_lt
      have hz' : e ∣ z'+c := ⟨f 1,(hf 1 hp1.le).1.symm⟩
      have hx' : e*x = 2^j*z'+c := by
        unfold z'
        rw [← Nat.mul_assoc,← pow_add,Nat.add_comm j,← Nat.mul_succ,show (p-1).succ=p by omega,hx]
      have hy' : Odd (z'+c) := by
        have h1 := Nat.pow_dvd_pow 2 (show 1 ≤ j*(p-1) from Nat.mul_pos hj' (by omega))
        have h2 : 2 ∣ z' := dvd_mul_of_dvd_left h1 z
        have := Nat.odd_iff.mp ho
        rw [Nat.odd_iff];omega
      exact ih j hlt hj' h hz' hx' hy' (fun d hd => hpr d (by omega))
    · have hpe : p ∣ e := by rw [hmax]; exact Nat.maxPrimeFac_dvd
      have hs : p^2 ∣ 2^k-1 := by rw [sq]; exact (Nat.mul_dvd_mul hpe (dvd_refl p)).trans hmod
      exact square_test hp (heo.of_dvd_nat hpe) (by decide : 1 ≤ 2) hs hd

#print axioms descend

/-- No minimal period or repetition hypothesis. -/
theorem single (hk : 0 < k) (hm : 2^k ≤ M)
    (hc : 0 < C) (hc' : C < 2^k-1) (hco : Odd C) (hyo : Odd y)
    (hxy : x+C=2^k*y) (hpr : Probes M x k) :
    let p := (denom 2 k C).maxPrimeFac
    p.Prime ∧ p ∣ 2^k-1 ∧ (p ∣ C → p^2 ∣ 2^(p-1)-1) := by
  intro p
  let e := denom 2 k C
  let d := Nat.gcd (2^k-1) C
  let c := C/d
  have hd : 0 < d := Nat.gcd_pos_of_pos_right _ hc
  have h1 : d*e = 2^k-1 := Nat.mul_div_cancel' (Nat.gcd_dvd_left _ _)
  have h2 : d*c = C := Nat.mul_div_cancel' (Nat.gcd_dvd_right _ _)
  have hce : c < e := Nat.lt_of_mul_lt_mul_left (show d*c < d*e by omega)
  have he : 1 < e := by
    have := Nat.pos_of_mul_pos_left (show 0 < d*c by omega)
    omega
  have hp : p.Prime := Nat.prime_maxPrimeFac_of_one_lt he
  have hpe : p ∣ e := Nat.maxPrimeFac_dvd
  have hpn : p ∣ 2^k-1 := by rw [← h1]; exact dvd_mul_of_dvd_right hpe _
  refine ⟨hp,hpn,fun hpc => ?_⟩
  have hnp : ¬p ∣ c := hp.coprime_iff_not_dvd.mp
    ((show e.Coprime c from Nat.coprime_div_gcd_div_gcd hd).of_dvd_left hpe)
  have hm' : p ≤ M := (Nat.le_of_dvd (by omega : 0 < 2^k-1) hpn).trans (by omega)
  have hep : e*p ∣ 2^k-1 := by
    rw [← h1,Nat.mul_comm d]
    exact Nat.mul_dvd_mul (dvd_refl e) (Nat.dvd_gcd hpn hpc)
  have heo : Odd e := by
    have hh : 2 ∣ 2^k := Nat.pow_dvd_pow 2 hk
    have := Nat.dvd_iff_mod_eq_zero.mp hh
    exact Odd.of_dvd_nat (by rw [Nat.odd_iff];omega : Odd (2^k-1)) (h1 ▸ dvd_mul_left e d)
  have ho : Odd c := hco.of_dvd_nat (h2 ▸ dvd_mul_left c d)
  let z := e*y-c
  have hy : 0 < y := hyo.pos
  have hz : z+c = e*y := Nat.sub_add_cancel (hce.le.trans (Nat.le_mul_of_pos_right e hy))
  have heq : e*x=2^k*z+c := by
    have h3 : e*C+c = 2^k*c := by
      conv_lhs => rw [← h2]
      rw [show 2^k=d*e+1 by omega]
      ring
    nlinarith only [h3,congrArg (fun n => e*n) hxy,congrArg (fun n => 2^k*n) hz]
  exact descend hp rfl he heo hce ho hnp hk hep ⟨y,hz⟩ heq
    (hz.symm ▸ heo.mul hyo) hpr hm'

#print axioms single
end OrbitChain.Period
