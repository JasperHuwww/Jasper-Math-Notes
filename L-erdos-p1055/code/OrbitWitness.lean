import OrbitChain
import Mathlib.Tactic.Primality
import Mathlib.Tactic.IntervalCases

/- A certified finite lower bound on the K = 1 threshold. -/
namespace OrbitChain.Witness

private theorem pr14633 : Nat.Prime 14633 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 31, 59] }])

private theorem pr88817 : Nat.Prime 88817 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 7, 13, 61] }])

private theorem pr1099511650207 : Nat.Prime 1099511650207 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 3, 47, 14633, 88817] }]) [pr14633, pr88817]

private theorem pr1597 : Nat.Prime 1597 := by
  primality (cert := .witnesses [
    .lucas { root := 11, primeFactors := [2, 3, 7, 19] }])

private theorem pr124567 : Nat.Prime 124567 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 3, 13, 1597] }]) [pr1597]

private theorem pr14698907 : Nat.Prime 14698907 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 59, 124567] }]) [pr124567]

private theorem pr8063085434851 : Nat.Prime 8063085434851 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 3, 5, 23, 53, 14698907] }]) [pr14698907]

private theorem pr48378512609107 : Nat.Prime 48378512609107 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 3, 8063085434851] }]) [pr8063085434851]

private theorem pr96757025218213 : Nat.Prime 96757025218213 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 3, 8063085434851] }]) [pr8063085434851]

private theorem pr1193 : Nat.Prime 1193 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 149] }])

private theorem pr4237537 : Nat.Prime 4237537 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 3, 37, 1193] }]) [pr1193]

private theorem pr228826999 : Nat.Prime 228826999 := by
  primality (cert := .witnesses [
    .lucas { root := 6, primeFactors := [2, 3, 4237537] }]) [pr4237537]

private theorem pr6407155973 : Nat.Prime 6407155973 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 7, 228826999] }]) [pr228826999]

private theorem pr12814311947 : Nat.Prime 12814311947 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 6407155973] }]) [pr6407155973]

private theorem pr25169 : Nat.Prime 25169 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 11, 13] }])

private theorem pr1935140504364259 : Nat.Prime 1935140504364259 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 3, 25169, 12814311947] }]) [pr25169, pr12814311947]

private theorem pr3870281008728517 : Nat.Prime 3870281008728517 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 3, 25169, 12814311947] }]) [pr25169, pr12814311947]

private theorem pr11467 : Nat.Prime 11467 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 3, 7, 13] }])

private theorem pr48849421 : Nat.Prime 48849421 := by
  primality (cert := .witnesses [
    .lucas { root := 7, primeFactors := [2, 3, 5, 71, 11467] }]) [pr11467]

private theorem pr1758579157 : Nat.Prime 1758579157 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 3, 48849421] }]) [pr48849421]

private theorem pr1382243217403 : Nat.Prime 1382243217403 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 3, 131, 1758579157] }]) [pr1758579157]

private theorem pr33173837217673 : Nat.Prime 33173837217673 := by
  primality (cert := .witnesses [
    .lucas { root := 7, primeFactors := [2, 3, 1382243217403] }]) [pr1382243217403]

private theorem pr23221686052371101 : Nat.Prime 23221686052371101 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 5, 7, 33173837217673] }]) [pr33173837217673]

private theorem pr61723 : Nat.Prime 61723 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 3, 127] }])

private theorem pr27281567 : Nat.Prime 27281567 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 13, 17, 61723] }]) [pr61723]

private theorem pr137881039619 : Nat.Prime 137881039619 := by
  primality (cert := .witnesses [
    .lucas { root := 6, primeFactors := [2, 7, 19, 27281567] }]) [pr27281567]

private theorem pr11677 : Nat.Prime 11677 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 3, 7, 139] }])

private theorem pr1207527674723297251 : Nat.Prime 1207527674723297251 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 3, 5, 11677, 137881039619] }]) [pr11677, pr137881039619]

private theorem pr2415055349446594501 : Nat.Prime 2415055349446594501 := by
  primality (cert := .witnesses [
    .lucas { root := 18, primeFactors := [2, 3, 5, 11677, 137881039619] }]) [pr11677, pr137881039619]

private theorem pr4201 : Nat.Prime 4201 := by
  primality (cert := .witnesses [
    .lucas { root := 11, primeFactors := [2, 3, 5, 7] }])

private theorem pr2722249 : Nat.Prime 2722249 := by
  primality (cert := .witnesses [
    .lucas { root := 7, primeFactors := [2, 3, 4201] }]) [pr4201]

private theorem pr10009 : Nat.Prime 10009 := by
  primality (cert := .witnesses [
    .lucas { root := 11, primeFactors := [2, 3, 139] }])

private theorem pr3823439 : Nat.Prime 3823439 := by
  primality (cert := .witnesses [
    .lucas { root := 7, primeFactors := [2, 191, 10009] }]) [pr10009]

private theorem pr20816705988623 : Nat.Prime 20816705988623 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 2722249, 3823439] }]) [pr2722249, pr3823439]

private theorem pr19320442795572756007 : Nat.Prime 19320442795572756007 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 3, 13, 73, 163, 20816705988623] }]) [pr20816705988623]

private theorem pr38640885591145512013 : Nat.Prime 38640885591145512013 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 3, 13, 73, 163, 20816705988623] }]) [pr20816705988623]

private theorem pr2003 : Nat.Prime 2003 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 7, 11, 13] }])

private theorem pr48073 : Nat.Prime 48073 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 3, 2003] }]) [pr2003]

private theorem pr2801 : Nat.Prime 2801 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 5, 7] }])

private theorem pr8831 : Nat.Prime 8831 := by
  primality (cert := .witnesses [
    .lucas { root := 7, primeFactors := [2, 5, 883] }])

private theorem pr148413787 : Nat.Prime 148413787 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 3, 2801, 8831] }]) [pr2801, pr8831]

private theorem pr11279447813 : Nat.Prime 11279447813 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 19, 148413787] }]) [pr148413787]

private theorem pr3338716552649 : Nat.Prime 3338716552649 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 37, 11279447813] }]) [pr11279447813]

private theorem pr309127084729164096103 : Nat.Prime 309127084729164096103 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 3, 107, 48073, 3338716552649] }]) [pr48073, pr3338716552649]

def u (i : ℕ) : ℕ :=
  [309127084729164096103, 38640885591145512013, 19320442795572756007, 2415055349446594501,
   1207527674723297251, 23221686052371101, 3870281008728517, 1935140504364259,
   96757025218213, 48378512609107, 1099511650207][i]?.getD 0

private def a (i : ℕ) : ℕ :=
  [8, 2, 8, 2, 52, 6, 2, 20, 2, 44][i]?.getD 0

theorem primes40 (i : ℕ) (hi : i ≤ 10) : (u i).Prime := by
  interval_cases i
  · exact pr309127084729164096103
  · exact pr38640885591145512013
  · exact pr19320442795572756007
  · exact pr2415055349446594501
  · exact pr1207527674723297251
  · exact pr23221686052371101
  · exact pr3870281008728517
  · exact pr1935140504364259
  · exact pr96757025218213
  · exact pr48378512609107
  · exact pr1099511650207

theorem chain40 : Chain (2^40) 10 1099511650207 := by
  refine ⟨u, a, rfl, ?_, ?_, ?_⟩
  · intro i hi
    have hp := primes40 i hi
    refine ⟨?_, ?_, hp⟩ <;> interval_cases i <;> decide
  · intro i hi
    interval_cases i <;> decide
  · norm_num [Finset.prod_range_succ, a]

theorem miss40 : Miss (2^40) 10 1099511650207 := miss_of_chain chain40

theorem threshold_ge_41 {m₀ : ℕ}
    (h : ∀ m ≥ m₀, ∀ s b : ℕ, 2 ≤ s → m ≤ 4*1*s → ¬ Miss (2^m) s b) :
    41 ≤ m₀ := by
  by_contra! hlt
  exact h 40 (by omega) 10 1099511650207 (by decide) (by decide) miss40

#print axioms primes40
#print axioms miss40
#print axioms threshold_ge_41
end OrbitChain.Witness
