import OrbitDensityPowers
import OrbitArtinScale

/- Reuse the exact public type. No external theorem is postulated. -/
namespace OrbitChain.Spacing.Density.Artin

theorem interval_powers {q : ℚ} {u v : ℕ} (h : Source) (hq : 1 ≤ q)
    (hu : q ≤ 2) (hm : Real.log 2 < (q:ℝ)*product) (ht : u < v)
    (hpw : (2+q)^u ≤ (2:ℚ)^v) :
    Exponent u v ∧
    (Powers.Gain u v ↔ ∀ k : ℕ, 4 ≤ k → ∀ C : ℕ, Balance.Growth k C) :=
  ⟨powers h hq hu hm hpw,
   Powers.power_iff hq hu ht hpw (transfer (by linarith) (weighted h) hm)⟩

theorem interval_nineteen (h : Source) :
    Powers.Gain 19 37 ↔ ∀ k : ℕ, 4 ≤ k → ∀ C : ℕ, Balance.Growth k C :=
  Powers.power_iff (by norm_num : (1:ℚ) ≤ 232/125) (by norm_num) (by decide)
    (by norm_num) (sharper_rate h)

theorem power508 :
    (2+(18553191:ℚ)/10000000)^508 ≤ (2:ℚ)^989 := by
  rw [show (2:ℚ)+18553191/10000000 = 38553191/10000000 by norm_num,
    div_pow,div_le_iff₀ (by positivity)]
  exact_mod_cast (show (38553191:ℕ)^508 ≤ 2^989 * 10000000^508 by decide +kernel)

theorem refined (h : Source) :
    Exponent 508 989 ∧
    (Powers.Gain 508 989 ↔ ∀ k : ℕ, 4 ≤ k → ∀ C : ℕ, Balance.Growth k C) := by
  apply interval_powers h (by norm_num) (by norm_num) _ (by decide) power508
  push_cast
  linarith [artin_lower,Real.log_two_lt_d9]

#print axioms interval_powers
#print axioms interval_nineteen
#print axioms power508
#print axioms refined

end OrbitChain.Spacing.Density.Artin
