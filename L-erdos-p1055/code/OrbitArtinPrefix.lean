import OrbitArtinInteger
namespace OrbitChain.Spacing.Density.Artin
noncomputable section
theorem denom (p : ℕ) (hp : 2 ≤ p) : 1 < den p := by
  exact Nat.mul_le_mul hp (by omega : 1 ≤ p-1)

theorem as_ratio (p : ℕ) (hp : 2 ≤ p) : term p = (num p:ℝ) / den p := by
  have hd := denom p hp
  have hn : (den p:ℝ) ≠ 0 := by exact_mod_cast (show den p ≠ 0 by omega)
  rw [num,Nat.cast_sub (by omega : 1 ≤ den p),Nat.cast_one,sub_div,div_self hn]
  simp [term,den,Nat.cast_sub (by omega : 1 ≤ p)]

theorem positive (p : ℕ) (hp : 2 ≤ p) : 0 ≤ term p := by
  rw [as_ratio p hp]
  positivity

theorem small (p : ℕ) (hp : 2 ≤ p) : term p ≤ 1 := by
  have h : (0:ℝ) ≤ (p:ℝ)-1 := sub_nonneg.mpr (by exact_mod_cast (show 1 ≤ p by omega))
  unfold term
  exact sub_le_self _ (by positivity)

theorem prefix_bound : (3736:ℝ)/10000 < partialProd*(997/998) := by
  let S := Nat.primesLE 500
  have hp (p : ℕ) (h : p ∈ S) : 2 ≤ p := (Nat.mem_primesLE.mp h).2.two_le
  have hd : 0 < ∏ p ∈ S, den p := Finset.prod_pos fun p h =>
    (show 0 < 1 by decide).trans (denom p (hp p h))
  have he : partialProd = (↑(∏ p ∈ S, num p) : ℝ) / (↑(∏ p ∈ S, den p) : ℝ) := by
    rw [Nat.cast_prod,Nat.cast_prod,← Finset.prod_div_distrib]
    exact Finset.prod_congr rfl fun p h => as_ratio p (hp p h)
  have hc : (3736:ℝ)*998*(↑(∏ p ∈ S, den p) : ℝ) <
      10000*997*(↑(∏ p ∈ S, num p) : ℝ) := by exact_mod_cast integer_test
  rw [he]
  have hd' : (0:ℝ) < ↑(∏ p ∈ S, den p) := by exact_mod_cast hd
  field_simp
  linarith

#print axioms prefix_bound
end
end OrbitChain.Spacing.Density.Artin
