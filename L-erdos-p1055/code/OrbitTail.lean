import OrbitMass
import Mathlib.Data.Nat.PrimeFin
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.NumberTheory.PrimeCounting

/- A uniform rough-number tail, using only finite dyadic intervals. -/
namespace OrbitChain.Aggregate

noncomputable section

def cutoff : ℕ := (2^20)^32

theorem cutoff_large : 5 ≤ cutoff := by unfold cutoff; norm_num

def tail (N : ℕ) : ℝ := ∑ a ∈ Finset.Ioc cutoff N, 1 / tilt a

theorem tail_step {N : ℕ} (h : cutoff ≤ N) :
    tail (2*N) + 50 * ((2*N:ℕ):ℝ) / tilt (2*N) ≤ tail N + 50 * (N:ℝ) / tilt N := by
  have hn : 0 < N := by have := cutoff_large; omega
  have hN := tilt_pos hn
  have hu : tail (2*N) ≤ tail N + (N:ℝ) / tilt N := by
    unfold tail
    rw [← Finset.Ioc_union_Ioc_eq_Ioc h (by omega : N ≤ 2*N),
        Finset.sum_union (Finset.Ioc_disjoint_Ioc_of_le le_rfl)]
    apply add_le_add le_rfl
    calc
      _ ≤ ∑ _a ∈ Finset.Ioc N (2*N), 1 / tilt N := by
        apply Finset.sum_le_sum
        intro a ha
        have hle := (Finset.mem_Ioc.mp ha).1.le
        have hh : tilt N ≤ tilt a := by unfold tilt; gcongr
        exact one_div_le_one_div_of_le hN hh
      _ = _ := by
        rw [Finset.sum_const, nsmul_eq_mul, Nat.card_Ioc, show 2*N-N = N by omega,
          ← mul_div_assoc, mul_one]
  have hw : 50 * ((2*N:ℕ):ℝ) / tilt (2*N) ≤ 49 * (N:ℝ) / tilt N := by
    rw [Nat.cast_mul, Nat.cast_ofNat, tilt_mul, div_le_div_iff₀
      (mul_pos (tilt_pos (by decide)) hN) hN]
    have hc : (100:ℝ) ≤ 49 * tilt 2 := by linarith [tilt_two.1]
    convert mul_le_mul_of_nonneg_right hc (show 0 ≤ (N:ℝ) * tilt N by positivity) using 1 <;> ring
  rw [mul_div_assoc 49] at hw
  rw [mul_div_assoc 50 (N:ℝ)]
  linarith only [hu, hw]

theorem cutoff_ratio : 50 * (cutoff:ℝ) / tilt cutoff ≤ 0.00005 := by
  have hh : tilt cutoff = (cutoff:ℝ) * 2^20 := by
    unfold tilt cutoff
    rw [Nat.cast_pow, Nat.cast_pow, Nat.cast_ofNat, ← Real.rpow_natCast_mul (by norm_num)]
    rw [show (↑(32:ℕ):ℝ) * (33 / 32) = ↑(33:ℕ) by norm_num, Real.rpow_natCast]
    rw [show (33:ℕ) = 32 + 1 by rfl, pow_succ]
  rw [hh]
  have hc : 0 < cutoff := lt_of_lt_of_le (by decide) cutoff_large
  apply (div_le_iff₀ (by positivity)).mpr
  linarith [show (0:ℝ) < cutoff by positivity]

theorem tail_small (B : ℕ) : tail B ≤ 0.00005 := by
  have hc : 0 < cutoff := lt_of_lt_of_le (by decide) cutoff_large
  have h (n : ℕ) : tail (2^n * cutoff) + 50 * ((2^n * cutoff:ℕ):ℝ) / tilt (2^n * cutoff) ≤
      0.00005 := by
    induction n with
    | zero => simpa [tail] using cutoff_ratio
    | succ n ih =>
      rw [pow_succ', mul_assoc]
      exact (tail_step (Nat.le_mul_of_pos_left _ (by positivity))).trans ih
  have hle : B ≤ 2^B * cutoff :=
    (Nat.lt_two_pow_self (n := B)).le.trans (Nat.le_mul_of_pos_right _ hc)
  have he : tail B ≤ tail (2^B * cutoff) := by
    refine Finset.sum_le_sum_of_subset_of_nonneg (Finset.Ioc_subset_Ioc le_rfl hle) ?_
    intro a ha _
    exact (one_div_pos.mpr (tilt_pos (hc.trans (Finset.mem_Ioc.mp ha).1))).le
  have := tilt_pos (show 0 < 2^B * cutoff by positivity)
  have hn : 0 ≤ 50 * ((2^B * cutoff:ℕ):ℝ) / tilt (2^B * cutoff) := by positivity
  exact he.trans ((le_add_of_nonneg_right hn).trans (h B))

theorem rough_bound (B : ℕ) : plain B (Nat.primesLE cutoff) ∅ ≤ 1.00005 := by
  have hc : 1 ≤ cutoff := le_trans (by decide) cutoff_large
  have sub : words B (Nat.primesLE cutoff) ∅ ⊆ insert 1 (Finset.Ioc cutoff B) := by
    intro a ha
    obtain ⟨hb,hpos,hcond⟩ := mem_words.mp ha
    by_cases h : a = 1
    · exact Finset.mem_insert.mpr (.inl h)
    refine Finset.mem_insert.mpr (.inr (Finset.mem_Ioc.mpr ⟨?_,hb⟩))
    by_contra! hle
    have hm := Nat.mem_primesLE.mpr
      ⟨(Nat.minFac_le hpos).trans hle, Nat.minFac_prime h⟩
    exact Finset.notMem_empty _ ((hcond _ hm).mp (Nat.minFac_dvd a))
  have hn : 1 ∉ Finset.Ioc cutoff B := fun h => (Nat.not_lt.mpr hc) (Finset.mem_Ioc.mp h).1
  calc
    _ ≤ ∑ a ∈ insert 1 (Finset.Ioc cutoff B), 1 / tilt a := by
      apply Finset.sum_le_sum_of_subset_of_nonneg sub
      intro a ha _
      have hp : 0 < a := by
        rcases Finset.mem_insert.mp ha with h | h
        · omega
        · exact lt_of_le_of_lt (Nat.zero_le cutoff) (Finset.mem_Ioc.mp h).1
      exact (one_div_pos.mpr (tilt_pos hp)).le
    _ = 1 + tail B := by rw [Finset.sum_insert hn]; simp [tail, tilt]
    _ ≤ _ := by linarith [tail_small B]

#print axioms rough_bound
end
end OrbitChain.Aggregate
