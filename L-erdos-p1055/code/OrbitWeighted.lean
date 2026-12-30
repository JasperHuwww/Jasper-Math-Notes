import OrbitBridgeCount
import Mathlib.Tactic.Primality

/- Finite weighted criterion. Nonnegative rational weights can be cleared
   to naturals. The analytic estimates on the weights are separate. -/
namespace OrbitChain.Bridge

variable {L s k b M : ℕ}

def hits (L s k b : ℕ) : Finset ℕ :=
  (Nat.primesLE L).filter fun (p : ℕ) => 0 ∈ (Finset.Icc 1 s).image (fun j => term k b j % p)

def conflicts (L s k : ℕ) : Finset ℕ :=
  (bad L s).filter fun p => p ∣ k

theorem hits_empty (h : hits L s k b = ∅) (p : ℕ) (hp : p.Prime) (hl : p ≤ L)
    (j : ℕ) (hj : 1 ≤ j) (hjs : j ≤ s) : ¬ p ∣ term k b j := by
  intro hd
  have hh : p ∈ hits L s k b := Finset.mem_filter.mpr
    ⟨Nat.mem_primesLE.mpr ⟨hl,hp⟩,Finset.mem_image.mpr ⟨j,Finset.mem_Icc.mpr ⟨hj,hjs⟩,Nat.mod_eq_zero_of_dvd hd⟩⟩
  rw [h] at hh
  exact Finset.notMem_empty p hh

theorem safe_of_empty (hk : 0 < k) (hb : 0 < b) (h : hits L s k b = ∅)
    (hc : conflicts L s k = ∅) : Safe s k := by
  intro p hp hd j hj hjs hjd
  rcases le_or_gt p L with hl|hl
  · apply hits_empty h p hp hl j hj hjs
    rw [Nat.dvd_add_iff_left hjd,term_eq hk hb hj]
    exact dvd_mul_of_dvd_right (dvd_mul_of_dvd_left hd _) _
  have ht : 1 < 2^j := Nat.one_lt_pow (by omega) (by decide)
  have he : p ≤ 2^s := (Nat.le_of_dvd (by omega : 0 < 2^j-1) hjd).trans
    ((Nat.sub_le _ _).trans (Nat.pow_le_pow_right (by decide) hjs))
  have hh : p ∈ conflicts L s k := Finset.mem_filter.mpr
    ⟨Finset.mem_filter.mpr ⟨Nat.mem_primesLE.mpr ⟨he,hp⟩,hl,
        j,Finset.mem_Icc.mpr ⟨hj,hjs⟩,hjd⟩,hd⟩
  rw [hc] at hh
  exact Finset.notMem_empty p hh

/-- Count a prime only once, regardless of how many terms it hits. -/
theorem weighted (S : Finset ℕ) (W : ℕ → ℕ)
    (hL : L ≤ M) (hM : 2 ≤ M) (hs : 1 ≤ s) (hbp : b.Prime)
    (hbM : M < b) (hub : b ≤ 2^s*M)
    (hz : ∀ k ∈ S, 0 < k ∧ 2^s*(2^s*k) < M)
    (hw : ∑ k ∈ S, ((hits L s k b).card + (conflicts L s k).card) * W k <
      ∑ k ∈ S, W k) : CutMiss L M s b := by
  by_contra hn
  apply hw.not_ge
  apply Finset.sum_le_sum
  intro k hk
  obtain ⟨hpos,hsize⟩ := hz k hk
  have h : 0 < (hits L s k b).card + (conflicts L s k).card := by
    by_contra! h
    have hh : hits L s k b = ∅ := Finset.card_eq_zero.mp (by omega)
    have hc : conflicts L s k = ∅ := Finset.card_eq_zero.mp (by omega)
    exact hn (rough_bridge hL hM hs hbp hbM hub hpos hsize
      (safe_of_empty hpos hbp.pos hh hc) (hits_empty hh))
  exact Nat.le_mul_of_pos_left _ h

set_option maxHeartbeats 6000000
set_option maxRecDepth 8192

private theorem factor87211 : Nat.Prime 87211 := by
  primality (cert := .witnesses [
    .lucas { root := 13, primeFactors := [2, 3, 5, 17, 19] }])

theorem terminal28 : Nat.Prime 268435459 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 3, 19, 87211] }]) [factor87211]

theorem sample_clear : hits 1320 7 4864 268435459 = ∅ := by
  have hc : ∀ j : Fin 7, Nat.Coprime (term 4864 268435459 (j.val+1)) (Nat.factorial 1320) :=
    by decide +kernel
  apply Finset.eq_empty_iff_forall_notMem.mpr
  intro p hp
  obtain ⟨hl,hm⟩ := Finset.mem_filter.mp hp
  obtain ⟨hpl,hpr⟩ := Nat.mem_primesLE.mp hl
  obtain ⟨j,hj,h0⟩ := Finset.mem_image.mp hm
  obtain ⟨hj1,hj2⟩ := Finset.mem_Icc.mp hj
  have hh := hc ⟨j-1,by omega⟩
  simp only [Nat.sub_add_cancel hj1] at hh
  exact hpr.not_dvd_one (hh.gcd_eq_one ▸ Nat.dvd_gcd (Nat.dvd_of_mod_eq_zero h0)
    (Nat.dvd_factorial hpr.pos hpl))

theorem sample_hit : Nat.Prime 1321 ∧ 1321 ∣ term 4864 268435459 3 := by decide +kernel

theorem sample_miss : CutMiss 1320 (2^28) 7 268435459 := by
  exact rough_bridge (k := 4864) (by decide) (by decide) (by decide)
    terminal28 (by decide) (by decide) (by decide) (by decide)
    (safe_of_empty (by decide) terminal28.pos sample_clear (by decide +kernel)) (hits_empty sample_clear)

#print axioms hits_empty
#print axioms safe_of_empty
#print axioms weighted
#print axioms terminal28
#print axioms sample_clear
#print axioms sample_hit
#print axioms sample_miss

end OrbitChain.Bridge
