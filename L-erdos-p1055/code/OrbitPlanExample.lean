import OrbitPlans
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Primality

/- A small example where keeping the terminal prime is impossible. -/
namespace OrbitChain.Spacing.ReturnCost.Flank.Plans.Example

set_option maxHeartbeats 1500000
set_option maxRecDepth 8192

private theorem luc709921 : Nat.Prime 709921 := by
  primality (cert := .witnesses [
    .lucas { root := 31, primeFactors := [2, 3, 5, 17, 29] }])

private theorem luc354961 : Nat.Prime 354961 := by
  primality (cert := .witnesses [
    .lucas { root := 7, primeFactors := [2, 3, 5, 17, 29] }])

private theorem luc177481 : Nat.Prime 177481 := by
  primality (cert := .witnesses [
    .lucas { root := 11, primeFactors := [2, 3, 5, 17, 29] }])

private theorem luc88741 : Nat.Prime 88741 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 3, 5, 17, 29] }])

private theorem luc44371 : Nat.Prime 44371 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 3, 5, 17, 29] }])

private theorem luc11093 : Nat.Prime 11093 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 47, 59] }])

def u : ℕ → ℕ
  | 0 => 709921
  | 1 => 354961
  | 2 => 177481
  | 3 => 88741
  | 4 => 44371
  | _ => 11093

def ratio (i : ℕ) := if i=4 then 4 else 2

theorem finite {s : ℕ} (hs : s ≤ 5) :
    let D := ∏ i ∈ Finset.range s, ratio i
    Uncovered (2^12) (2^12) s (u s) D (D*u s-u 0) := by
  have hp (i : ℕ) (hi : i ≤ 5) : (u i).Prime := by
    interval_cases i
    · exact luc709921
    · exact luc354961
    · exact luc177481
    · exact luc88741
    · exact luc44371
    · exact luc11093
  have hl (i : ℕ) (hi : i ≤ 5) : 2^12 < u i := by
    interval_cases i <;> decide
  have he (i : ℕ) (hi : i < s) :
      2 ∣ ratio i ∧ 2 ≤ ratio i ∧ u i+1 = ratio i*u (i+1) := by
    have hh : i < 5 := by omega
    interval_cases i <;> decide
  have hb : 2^s * (∏ i ∈ Finset.range s, ratio i) < 2^12 := by
    interval_cases s <;> norm_num [Finset.prod_range_succ, ratio]
  have hc (i : ℕ) (hi : i ≤ s) : (u i).Coprime (∏ j ∈ Finset.range s, ratio j) := by
    apply (hp i (hi.trans hs)).coprime_iff_not_dvd.mpr
    intro hd
    have hpos : 0 < ∏ j ∈ Finset.range s, ratio j :=
      Finset.prod_pos fun j hj => by have := (he j (Finset.mem_range.mp hj)).2.1;omega
    exact (hl i (hi.trans hs)).not_ge
      (((Nat.le_of_dvd hpos hd).trans (Nat.le_mul_of_pos_left _ (Nat.two_pow_pos s))).trans hb.le)
  have hr (i : ℕ) (hi : i ≤ s) :=
    rough_of_prime (hl i (hi.trans hs)) (hp i (hi.trans hs))
  exact (exact_of_rough u u ratio rfl (hp s hs) (hl s hs) (by decide)
    he hb hc hr (fun i hi => (he i hi).2.2) hr).2

theorem mixed12 : Uncovered (2^12) (2^12) 5 11093 64 31 := by
  have h := finite (s := 5) (by decide)
  dsimp only at h
  rw [show (∏ i ∈ Finset.range 5, ratio i) = 64 by norm_num [Finset.prod_range_succ, ratio]] at h
  exact h

theorem pure12 : Uncovered (2^12) (2^12) 4 44371 16 15 := by
  have h := finite (s := 4) (by decide)
  dsimp only at h
  rw [show (∏ i ∈ Finset.range 4, ratio i) = 16 by norm_num [Finset.prod_range_succ, ratio]] at h
  exact h

theorem via_plan : ∃ v A, Uncovered (2^12) (2^12) 4 v 16 A := by
  have P : Plan 4 (4+loss 1+0) (1+1+0) := .cons (by decide) .nil
  exact same_scale (by decide) P (by decide +kernel : 4+loss 1+0 ≤ 5) (by decide : 64 < 2^(5+(1+1+0))) mixed12

theorem cannot_keep (A : ℕ) : ¬ Uncovered (2^12) (2^12) 4 11093 16 A := by
  rintro ⟨_,_,ha,hend,hcard,_,_,_,_,_,_,_,hmiss⟩
  let X := fun j : ℕ => (fun x => x-Nat.gcd 16 x)^[j] A
  have hinj : Set.InjOn X (Finset.Iic 4 : Finset ℕ) :=
    Finset.card_image_iff.mp (by rw [Nat.card_Iic]; exact hcard)
  have h3 : X 3 ≠ 0 := by
    intro hz
    have he : X 3 = X 4 := hz.trans hend.symm
    exact (by decide : (3:ℕ) ≠ 4) (hinj (Finset.mem_Iic.mpr (by decide)) (Finset.mem_Iic.mpr le_rfl) he)
  have ha' : A = 15 := by
    by_contra! hne
    have hlt : A < 15 := by omega
    apply h3
    unfold X
    interval_cases A <;> decide
  apply hmiss
  refine ⟨8, Finset.mem_erase.mpr ⟨by decide, Finset.mem_image.mpr
    ⟨3,Finset.mem_Iic.mpr (by decide),?_⟩⟩,3,Nat.mem_primesLE.mpr ⟨by decide,by decide⟩,by decide⟩
  subst A
  decide

#print axioms finite
#print axioms mixed12
#print axioms pure12
#print axioms via_plan
#print axioms cannot_keep

end OrbitChain.Spacing.ReturnCost.Flank.Plans.Example
