import OrbitTruncated
import OrbitArtinPowers

/- The explicit interface includes both the class result and the
   strengthened necessary condition on all real paths. -/
namespace OrbitChain.Spacing.Density.Artin

theorem clip_and_omit {q : ℚ} {u v : ℕ} (h : Source) (hq : 1 ≤ q)
    (hu : q ≤ 2) (hm : Real.log 2 < (q:ℝ)*product) (ht : u < v)
    (hpw : (2+q)^u ≤ (2:ℚ)^v) :
    Exponent u v ∧
    (Truncated.Robust u v ↔ ∀ k : ℕ, 4 ≤ k → ∀ C : ℕ, Balance.Growth k C) ∧
    (Truncated.Stable u v ↔ ∀ k : ℕ, 4 ≤ k → ∀ C : ℕ, Balance.Growth k C) := by
  have hr := transfer (by linarith : 0 < q) (weighted h) hm
  exact ⟨from_rate hq hu hpw hr,Truncated.robust_iff hq hu ht hpw hr,
    Truncated.stable_iff hq hu ht hpw hr⟩

theorem stable508 (h : Source) :
    Exponent 508 989 ∧
    (Truncated.Robust 508 989 ↔ ∀ k : ℕ, 4 ≤ k → ∀ C : ℕ, Balance.Growth k C) ∧
    (Truncated.Stable 508 989 ↔ ∀ k : ℕ, 4 ≤ k → ∀ C : ℕ, Balance.Growth k C) := by
  apply clip_and_omit h (by norm_num) (by norm_num) _ (by decide) power508
  push_cast
  linarith [artin_lower,Real.log_two_lt_d9]

#print axioms clip_and_omit
#print axioms stable508

end OrbitChain.Spacing.Density.Artin
