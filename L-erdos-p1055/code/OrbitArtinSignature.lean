import Mathlib
import OrbitArtinScale

/- Re-elaborate the public type in the root namespace, as in the
   upstream entry point. The proof is universally quantified. -/
theorem orbit_artin_signature (goldbach : (by
  classical
  exact
    ∀ a u b : ℤ, a = u*b^2 → (∀ (v : ℤ) (j : ℕ), j ≠ 1 → a ≠ v^j) → Squarefree u → u % 4 ≠ 1 →
      let rate := fun N : ℕ =>
        let P := (Finset.range N).filter Nat.Prime
        ((P.filter (fun p => orderOf (a : ZMod p) = p-1)).card : ℝ) / P.card
      let A := ∏' p : Nat.Primes, (1 - 1 / ((p.val:ℝ)*(p.val-1)))
      Filter.Tendsto rate Filter.atTop (nhds (A)))) :
    OrbitChain.Spacing.Density.Rate (13/7) ∧
    OrbitChain.Spacing.Density.Rate (232/125) ∧
    OrbitChain.Spacing.Density.Artin.Exponent 19 37 :=
  ⟨OrbitChain.Spacing.Density.Artin.rate_of_source goldbach,
   OrbitChain.Spacing.Density.Artin.sharper_rate goldbach,
   OrbitChain.Spacing.Density.Artin.nineteen goldbach⟩

#print axioms orbit_artin_signature
