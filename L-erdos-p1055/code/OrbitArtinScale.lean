import OrbitArtinRate

namespace OrbitChain.Spacing.Density.Artin

theorem sharper_rate (h : Source) : Rate (232/125) := by
  apply transfer (by norm_num) (weighted h)
  push_cast
  linarith [artin_lower,Real.log_two_lt_d9]

/-- Every admissible rational pair of powers gives a uniform result.
    The integer constant may be chosen independently of the prime. -/
theorem scale {q : ℚ} {m t D : ℕ} (hq : 1 ≤ q) (hu : q ≤ 2)
    (ht : (2+q)^m ≤ (2:ℚ)^t) (hd : 2 ≤ D) {a : ℕ+} {p : ℕ}
    (hs : Stock q D a) (ha : 2 ≤ (a:ℕ)) (hp : p.Prime) (hc : IsOfClass a p) :
    (a:ℕ)^m ≤ (3*(D+2))^m * 4^t * (Nat.log 2 p-(a:ℕ))^t := by
  let w := Nat.log 2 p-(a:ℕ)
  have hw : 1 ≤ w := by unfold w; have := base_log ha hp hc; omega
  have hh : ((a:ℕ):ℚ)^m ≤ ((1+q)*((D:ℚ)+2))^m * (2*((w+1:ℕ):ℚ))^t := by
    by_contra! h
    have hu' := threshold (by linarith : 0 ≤ q) (by omega : 0 < w+1) ht h
    have hl := class_bound (by linarith) hd hs hu' ha hp hc
    exact hl.not_ge ((Nat.lt_pow_succ_log_self (by decide : 1 < 2) p).le.trans
      (Nat.pow_le_pow_right (by decide) (by unfold w;omega)))
  have hb : (1+q)*((D:ℚ)+2) ≤ 3*((D:ℚ)+2) :=
    mul_le_mul_of_nonneg_right (by linarith) (by positivity)
  have hw' : 2*((w+1:ℕ):ℚ) ≤ 4*(w:ℚ) := by
    exact_mod_cast (show 2*(w+1) ≤ 4*w by omega)
  have hn : 0 ≤ (1+q)*((D:ℚ)+2) := mul_nonneg (by linarith) (by positivity)
  have hh' := hh.trans (mul_le_mul (pow_le_pow_left₀ hn hb m)
    (pow_le_pow_left₀ (by positivity) hw' t) (by positivity) (by positivity))
  rw [mul_pow (4:ℚ),← mul_assoc] at hh'
  exact_mod_cast hh'

def Exponent (m t : ℕ) : Prop :=
  ∃ C : ℕ, 0 < C ∧ ∀ a : ℕ+, 2 ≤ (a:ℕ) → ∀ p : ℕ, p.Prime → IsOfClass a p →
    (a:ℕ)^m ≤ C * (Nat.log 2 p-(a:ℕ))^t

theorem from_rate {q : ℚ} {m t : ℕ} (hq : 1 ≤ q) (hu : q ≤ 2)
    (ht : (2+q)^m ≤ (2:ℚ)^t) (hr : Rate q) : Exponent m t := by
  obtain ⟨D,hd,hs⟩ := stock_of_rate hq hr
  exact ⟨(3*(D+2))^m*4^t,by positivity,fun a ha _ hp hc => scale hq hu ht hd (hs a) ha hp hc⟩

theorem powers {q : ℚ} {m t : ℕ} (h : Source) (hq : 1 ≤ q) (hu : q ≤ 2)
    (hm : Real.log 2 < (q:ℝ)*product) (ht : (2+q)^m ≤ (2:ℚ)^t) : Exponent m t :=
  from_rate hq hu ht (transfer (by linarith) (weighted h) hm)

theorem nineteen (h : Source) : Exponent 19 37 :=
  from_rate (by norm_num : (1:ℚ) ≤ 232/125) (by norm_num) (by norm_num) (sharper_rate h)

#print axioms sharper_rate
#print axioms scale
#print axioms from_rate
#print axioms powers
#print axioms nineteen

end OrbitChain.Spacing.Density.Artin
