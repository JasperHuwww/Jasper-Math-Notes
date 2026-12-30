import OrbitSeedWord
import Mathlib.Tactic.Primality
import Mathlib.Data.Nat.Factorial.Basic

/- A genuine prime seed with 24 alternating steps.
   The change of cutoff from 1128 to 1129 is decisive. -/
namespace OrbitChain.SeedExample
open Barrier

set_option maxHeartbeats 4000000
set_option maxRecDepth 8192

private theorem luc101 : Nat.Prime 101 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 5] }])

private theorem luc103 : Nat.Prime 103 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 3, 17] }])

private theorem luc3083 : Nat.Prime 3083 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 23, 67] }])

private theorem luc271 : Nat.Prime 271 := by
  primality (cert := .witnesses [
    .lucas { root := 6, primeFactors := [2, 3, 5] }])

private theorem luc48239 : Nat.Prime 48239 := by
  primality (cert := .witnesses [
    .lucas { root := 7, primeFactors := [2, 89, 271] }]) [luc271]

private theorem luc6571 : Nat.Prime 6571 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 3, 5, 73] }])

private theorem luc349 : Nat.Prime 349 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 3, 29] }])

private theorem luc109 : Nat.Prime 109 := by
  primality (cert := .witnesses [
    .lucas { root := 6, primeFactors := [2, 3] }])

private theorem luc2399 : Nat.Prime 2399 := by
  primality (cert := .witnesses [
    .lucas { root := 11, primeFactors := [2, 11, 109] }]) [luc109]

private theorem luc1674503 : Nat.Prime 1674503 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 349, 2399] }]) [luc349, luc2399]

private theorem luc154044228983 : Nat.Prime 154044228983 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 7, 6571, 1674503] }]) [luc6571, luc1674503]

private theorem luc308088457967 : Nat.Prime 308088457967 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 154044228983] }]) [luc154044228983]

private theorem luc488174334208339375063349473 : Nat.Prime 488174334208339375063349473 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 3, 29, 43, 89, 3083, 48239, 308088457967] }]) [luc3083, luc48239, luc308088457967]

private theorem luc6277101771116950616574302776386774675195533691750830794171 : Nat.Prime 6277101771116950616574302776386774675195533691750830794171 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 3, 5, 7, 13, 19, 29, 43, 47, 53, 59, 61, 67, 71, 73, 79, 89, 97, 101, 103, 488174334208339375063349473] }]) [luc101, luc103, luc488174334208339375063349473]

def b : ℕ := 6277101771116950616574302776386774675195533691750830794171
def D : ℕ := 244^12
def A : ℕ := Period.offsetAt ratio 0 24

theorem seed_prime : b.Prime := luc6277101771116950616574302776386774675195533691750830794171

theorem rough1128 (i : ℕ) (hi : i ≤ 24) : Rough 1128 (up b i) := by
  have hh : ∀ j : Fin 25, Nat.Coprime (Nat.factorial 1128) (up b j.val) := by
    decide +kernel
  intro p hp hl
  have hc : Nat.Coprime p (up b i) :=
    Nat.Coprime.coprime_dvd_left (Nat.dvd_factorial hp.pos hl) (hh ⟨i, by omega⟩)
  exact hp.coprime_iff_not_dvd.mp hc

theorem miss1128 : Uncovered 1128 (2^192) 24 b D A := by
  exact SeedWord.alternating_near (n := 12) (by decide) seed_prime
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide) rough1128

theorem hit1129 :
    let X := fun i : ℕ => (fun x => x-Nat.gcd D x)^[i] A
    Covered D 1129 b ((Finset.Iic 24).image X) := by
  intro X
  refine ⟨X 3,Finset.mem_erase.mpr ⟨?_,Finset.mem_image.mpr
    ⟨3,Finset.mem_Iic.mpr (by decide),rfl⟩⟩,
    1129,Nat.mem_primesLE.mpr ⟨le_rfl,by norm_num⟩,?_⟩
  · unfold X
    decide +kernel
  · unfold X
    decide +kernel

theorem no_miss1129 : ¬ Uncovered 1129 (2^192) 24 b D A := by
  rintro ⟨_,_,_,_,_,_,_,_,_,_,_,_,h⟩
  exact h hit1129

#print axioms seed_prime
#print axioms rough1128
#print axioms miss1128
#print axioms hit1129
#print axioms no_miss1129

end OrbitChain.SeedExample
