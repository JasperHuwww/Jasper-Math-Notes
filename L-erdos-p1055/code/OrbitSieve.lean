import OrbitChain
import Mathlib.Algebra.BigOperators.Associated
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace OrbitChain.Sieve

-- A pair of different offsets cannot collide at too many large primes.
theorem pair_budget {x y m r : ℕ} (hx : x < 2^m) (hy : y < 2^m) (B : Finset ℕ)
    (hb : ∀ p ∈ B, p.Prime ∧ 2^r ≤ p) :
    r * (B.filter fun p => y ≠ x ∧ y % p = x % p).card ≤ m := by
  by_cases h : y = x
  · simp [h]
  let S := B.filter fun p => y ≠ x ∧ y % p = x % p
  let d := if y < x then x-y else y-x
  have hd : 0 < d ∧ d < 2^m := by unfold d; split <;> omega
  have hp (p : ℕ) (h : p ∈ S) := hb p (Finset.mem_filter.mp h).1
  have dvd (p : ℕ) (hm : p ∈ S) : p ∣ d := by
    have hc : y ≡ x [MOD p] := (Finset.mem_filter.mp hm).2.2
    unfold d
    split
    · exact (Nat.modEq_iff_dvd' (by omega)).mp hc
    · exact (Nat.modEq_iff_dvd' (by omega)).mp hc.symm
  have hdiv := Finset.prod_primes_dvd d (fun p h => (hp p h).1.prime) dvd
  have hs : (∏ _p ∈ S, 2^r) ≤ ∏ p ∈ S, p :=
    Finset.prod_le_prod (fun p h => (hp p h).2)
  rw [Finset.prod_const, ← pow_mul] at hs
  exact (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
    (hs.trans ((Nat.le_of_dvd hd.1 hdiv).trans hd.2.le))

def hit (p x y : ℕ) : ℕ := if y ≠ x ∧ y % p = x % p then 1 else 0

theorem many_pairs (A : Finset ℕ) (p : ℕ)
    (h : 2 * (A.image (fun x => x%p)).card ≤ A.card) :
    A.card ≤ ∑ x ∈ A, ∑ y ∈ A, hit p x y := by
  have hb := OrbitChain.collision_bound A (fun x => x%p) _ le_rfl 1
  have he (x : ℕ) (hx : x ∈ A) :
      (A.filter fun y => y%p = x%p).card = 1 + ∑ y ∈ A, hit p x y := by
    have eq (y : ℕ) : (if y%p = x%p then 1 else 0 : ℕ) =
        (if x=y then 1 else 0) + hit p x y := by
      by_cases h : x=y
      · subst y; simp [hit]
      simp [hit, h, Ne.symm h]
    have ht := Finset.sum_congr (s₁ := A) (s₂ := A) rfl (fun y _ => eq y)
    rw [Finset.sum_add_distrib, Finset.sum_ite_eq, ite_eq_left hx, Finset.sum_boole] at ht
    simpa using ht
  rw [Finset.sum_congr rfl he, Finset.sum_add_distrib] at hb
  simp only [Finset.sum_const, smul_eq_mul, Nat.mul_one] at hb
  omega

theorem exceptional_budget (A B : Finset ℕ) (m r : ℕ)
    (hne : A.Nonempty) (hx : ∀ x ∈ A, x < 2^m)
    (hb : ∀ p ∈ B, p.Prime ∧ 2^r ≤ p)
    (hbad : ∀ p ∈ B, 2 * (A.image (fun x => x%p)).card ≤ A.card) :
    r * B.card ≤ m * A.card := by
  have hpair (x : ℕ) (hxi : x ∈ A) (y : ℕ) (hyi : y ∈ A) :
      r * (∑ p ∈ B, hit p x y) ≤ m := by
    simpa [hit, Finset.sum_boole] using pair_budget (hx x hxi) (hx y hyi) B hb
  have hl := Finset.sum_le_sum (fun p hp => many_pairs A p (hbad p hp))
  have hu := Finset.sum_le_sum (fun x h => Finset.sum_le_sum (hpair x h))
  rw [Finset.sum_comm (s := B)] at hl
  have hsw (x : ℕ) : (∑ p ∈ B, ∑ y ∈ A, hit p x y) = ∑ y ∈ A, ∑ p ∈ B, hit p x y :=
    Finset.sum_comm
  simp only [hsw, Finset.sum_const, smul_eq_mul] at hl
  simp only [← Finset.mul_sum, Finset.sum_const, smul_eq_mul] at hu
  have h := (Nat.mul_le_mul_left r hl).trans hu
  apply Nat.le_of_mul_le_mul_right _ (Finset.card_pos.mpr hne)
  simpa only [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm] using h

-- The final second-moment step. The squarefree products of local centered
-- indicators are indexed by j. CRT estimates of the Gram entries must be
-- supplied separately. The error e accounts for incomplete periods.
theorem centered_bound {ι : Type} [DecidableEq ι] (J : Finset ι) (I E : Finset ℕ)
    (f : ι → ℕ → ℝ) (w : ι → ℝ) (e : ℝ)
    (hsub : E ⊆ I) (hconst : ∀ b ∈ E, ∀ j ∈ J, f j b = w j)
    (hgram : ∀ j ∈ J, ∀ k ∈ J, (∑ b ∈ I, f j b * f k b) ≤
      (if j=k then (I.card:ℝ) * w j else 0) + e) :
    (E.card:ℝ) * (∑ j ∈ J, w j)^2 ≤
      (I.card:ℝ) * (∑ j ∈ J, w j) + (J.card:ℝ)^2 * e := by
  let T (b : ℕ) := ∑ j ∈ J, f j b
  have ht (b : ℕ) : T b ^ 2 = ∑ j ∈ J, ∑ k ∈ J, f j b * f k b := by
    unfold T
    rw [pow_two, Finset.sum_mul]
    exact Finset.sum_congr rfl fun _ _ => Finset.mul_sum ..
  have hdiag (j : ι) (hj : j ∈ J) :
      (∑ k ∈ J, ∑ b ∈ I, f j b * f k b) ≤ (I.card:ℝ)*w j + J.card*e := by
    apply (Finset.sum_le_sum (hgram j hj)).trans
    rw [Finset.sum_add_distrib, Finset.sum_ite_eq, ite_eq_left hj,
      Finset.sum_const, nsmul_eq_mul]
  calc
    _ = ∑ _b ∈ E, (∑ j ∈ J, w j)^2 := by rw [Finset.sum_const, nsmul_eq_mul]
    _ = ∑ b ∈ E, T b ^ 2 :=
      Finset.sum_congr rfl fun b hb => congrArg (· ^ 2) (Finset.sum_congr rfl (hconst b hb)).symm
    _ ≤ ∑ b ∈ I, T b ^ 2 :=
      Finset.sum_le_sum_of_subset_of_nonneg hsub (fun _ _ _ => sq_nonneg _)
    _ = ∑ j ∈ J, ∑ k ∈ J, ∑ b ∈ I, f j b * f k b := by
      simp only [ht]
      rw [Finset.sum_comm]
      exact Finset.sum_congr rfl fun _ _ => Finset.sum_comm
    _ ≤ ∑ j ∈ J, ((I.card:ℝ)*w j + J.card*e) := Finset.sum_le_sum hdiag
    _ = _ := by
      rw [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_const, nsmul_eq_mul]
      ring

-- For p coprime to D the normalized target reduces to an ordinary residue.
theorem drop_gcd {D p x b : ℕ} (hc : p.Coprime D) :
    D*b ≡ x [MOD p*Nat.gcd D x] ↔ D*b ≡ x [MOD p] := by
  refine ⟨fun h => h.of_dvd (dvd_mul_right _ _), ?_⟩
  let d := Nat.gcd D x
  have hd : d ∣ D := Nat.gcd_dvd_left _ _
  have hcop := hc.of_dvd_right hd
  obtain ⟨u, hu⟩ := dvd_mul_of_dvd_left hd b
  obtain ⟨v, hv⟩ := (show d ∣ x from Nat.gcd_dvd_right D x)
  change D*b ≡ x [MOD p] → D*b ≡ x [MOD p*d]
  intro h
  have he : u ≡ v [MOD p] := Nat.ModEq.cancel_left_of_coprime hcop
    (by rw [← hu, ← hv]; exact h)
  have he' := he.mul_left' d
  rwa [← hu, ← hv, Nat.mul_comm d p] at he'

def classes (R : Finset ℕ) (p : ℕ) := (R.erase 0).image (fun x => x%p)
noncomputable def weight (R : Finset ℕ) (p : ℕ) := ((classes R p).card:ℝ) / p
noncomputable def Z (D : ℕ) (R : Finset ℕ) (p b : ℕ) :=
  weight R p - if (D*b)%p ∈ classes R p then 1 else 0
noncomputable def Zprod (D : ℕ) (R S : Finset ℕ) (b : ℕ) := ∏ p ∈ S, Z D R p b
noncomputable def W (R S : Finset ℕ) := ∏ p ∈ S, weight R p

theorem terminal_bound {M D : ℕ} {R I E : Finset ℕ} {J : Finset (Finset ℕ)} {e : ℝ}
    (hsub : E ⊆ I) (hmiss : ∀ b ∈ E, ¬ Covered D M b R)
    (hp : ∀ S ∈ J, ∀ p ∈ S, p ∈ Nat.primesLE M ∧ p.Coprime D)
    (hgram : ∀ S ∈ J, ∀ U ∈ J, (∑ b ∈ I, Zprod D R S b * Zprod D R U b) ≤
      (if S=U then (I.card:ℝ)*W R S else 0) + e) :
    (E.card:ℝ) * (∑ S ∈ J, W R S)^2 ≤
      (I.card:ℝ) * (∑ S ∈ J, W R S) + (J.card:ℝ)^2 * e := by
  apply centered_bound J I E (Zprod D R) (W R) e hsub _ hgram
  intro b hb S hS
  apply Finset.prod_congr rfl
  intro p hps
  obtain ⟨hpM, hc⟩ := hp S hS p hps
  have hn : (D*b)%p ∉ classes R p := by
    intro hm
    obtain ⟨x, hx, he⟩ := Finset.mem_image.mp hm
    exact hmiss b hb ⟨x, hx, p, hpM, (drop_gcd hc).mpr (show D*b ≡ x [MOD p] from he.symm)⟩
  simp [Z, hn]

#print axioms terminal_bound
#print axioms centered_bound
#print axioms exceptional_budget
end OrbitChain.Sieve
