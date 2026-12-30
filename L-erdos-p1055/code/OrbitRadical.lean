import OrbitPeriod

/- Passing from the reduced denominator to its distinct prime divisors. -/
namespace OrbitChain.Period
variable {a k C p q e x t r : ℕ}

theorem order_criterion (ha : 1 ≤ a) :
    orderOf (a : ZMod e) ∣ k ↔ e ∣ a^k-1 := by
  rw [orderOf_dvd_iff_pow_eq_one,← Nat.cast_pow,← Nat.cast_one (R := ZMod e),
    ZMod.natCast_eq_natCast_iff,← Nat.modEq_iff_dvd' (Nat.one_le_pow _ _ ha)]
  exact Nat.ModEq.comm

theorem radical_period (ha : 1 < a) (hk : 0 < k) (ho : Odd e)
    (hd : e ∣ a^k-1) (hmin : ∀ j, 0 < j → j < k → ¬e ∣ a^j-1)
    (hex : ∀ q, q.Prime → q ∣ e → e*q ∣ a^k-1)
    (ht : ∀ q, q.Prime → q ∣ e → q ∣ a^t-1) : k ∣ t := by
  let d := Nat.gcd k t
  have hd0 : 0 < d := Nat.gcd_pos_of_pos_left _ hk
  have hdk : d ∣ k := Nat.gcd_dvd_left _ _
  have hdt : d ∣ t := Nat.gcd_dvd_right _ _
  obtain ⟨v,hv⟩ := hdk
  by_cases hv1 : v = 1
  · rwa [hv,hv1,mul_one]
  obtain ⟨p,hp,u,hu⟩ := Nat.exists_prime_and_dvd hv1
  let j := d*u
  have heq : k = j*p := by unfold j; rw [hv,hu]; ring
  have hj : 0 < j := Nat.pos_of_mul_pos_right (heq ▸ hk : 0 < j*p)
  have hjk : j < k := by have := Nat.mul_le_mul_left j hp.two_le;omega
  exfalso
  apply hmin j hj hjk
  apply drop_prime hp ho (Nat.one_le_pow _ _ ha.le)
  · rwa [← pow_mul,← heq]
  · intro hpe
    rw [← pow_mul,← heq]; exact hex p hp hpe
  · intro q hq hqe
    rw [← order_criterion ha.le]
    apply dvd_trans _ (dvd_mul_right d u)
    exact Nat.dvd_gcd ((order_criterion ha.le).mpr (hqe.trans hd))
      ((order_criterion ha.le).mpr (ht q hq hqe))

#print axioms radical_period

/-- Any exponent satisfying all the individual prime tests is a
    multiple of the full exponent of the rational center. -/
theorem period_dvd {f : ℕ → ℕ} (ha : 1 < a) (heven : 2 ∣ a)
    (hk : 0 < k) (hf : Full a k C)
    (hu : ∀ i ≤ r, a^k < f i ∧ (f i).Prime)
    (hs : ∀ i < r, f i + C = a^k*f (i+1))
    (hr : (denom a k C).maxPrimeFac ≤ r+1)
    (ht : ∀ q, q.Prime → q ∣ denom a k C → q ∣ a^t-1) : k ∣ t := by
  obtain ⟨he,hd,hspec⟩ := denom_spec (C := C) ha hk
  have hn := Nat.one_lt_pow hk.ne' ha
  have ho : Odd (denom a k C) := by
    apply Odd.of_dvd_nat _ hd
    have := dvd_pow heven hk.ne'
    rw [Nat.odd_iff];omega
  apply radical_period ha hk ho hd _ _ ht
  · intro j hj hjk hh
    exact hf _ hj hjk ((hspec _).mp hh)
  · intro q hq hqe
    have hqn := hqe.trans hd
    have hqr := (Nat.le_maxPrimeFac he.ne' hq hqe).trans hr
    have hqb := Nat.le_of_dvd (show 0 < a^k-1 by omega) hqn
    have hC := translated hq (by omega : 1 ≤ a^k) hqn hqr
      (f := f) (fun i hi => ⟨by have := (hu i hi).1;omega,(hu i hi).2⟩) hs
    have h1 : denom a k C * Nat.gcd (a^k-1) C = a^k-1 :=
      Nat.div_mul_cancel (Nat.gcd_dvd_left _ _)
    exact (Nat.mul_dvd_mul (dvd_refl _) (Nat.dvd_gcd hqn hC)).trans (dvd_of_eq h1)

#print axioms period_dvd
end OrbitChain.Period
