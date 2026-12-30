import OrbitSingleJump
import OrbitDensityRate
import Mathlib.NumberTheory.LSeries.WeakPNT

/- The logarithmic deficit on ANY subset of the primes is bounded
   by the total deficit. No uniformity in a counting error is needed. -/
namespace OrbitChain.Spacing.Density.Artin
open Filter Topology
noncomputable section

def full (n : ℕ) : Finset ℕ := by
  classical
  exact n.primesLE.filter (fun p => orderOf (2 : ZMod p) = p-1)

theorem sub (n : ℕ) : full n ⊆ n.primesLE := Finset.filter_subset _ _

theorem sweep (n : ℕ) (p : ℕ) (hp : p ∈ full n) :
    p.Prime ∧ p ≤ n+1 ∧ Contact.Sweep p := by
  obtain ⟨hl,hr⟩ := Finset.mem_filter.mp hp
  obtain ⟨hle,ht⟩ := Nat.mem_primesLE.mp hl
  refine ⟨ht,by omega,?_⟩
  rcases ht.eq_two_or_odd with rfl|h
  · decide +kernel
  exact (Contact.SingleJump.sweep_iff_order ht (by have := ht.two_le;omega)).mpr hr

def deficit (n : ℕ) := (n.primeCounting:ℝ)*Real.log n - Chebyshev.theta n

theorem deficit_limit : Tendsto (fun n : ℕ => deficit n / n) atTop (𝓝 0) := by
  have hh := Chebyshev.isLittleO_primeCounting_mul_log_sub_theta.tendsto_div_nhds_zero
  simpa [Function.comp_def,deficit] using hh.comp (tendsto_natCast_atTop_atTop (R:=ℝ))

theorem total_limit : Tendsto (fun n : ℕ => (n.primeCounting:ℝ)*Real.log n / n)
    atTop (𝓝 1) := by
  have hh := Chebyshev.tendsto_theta_div_atTop.comp (tendsto_natCast_atTop_atTop (R:=ℝ))
  have hg := deficit_limit.add hh
  rw [zero_add] at hg
  refine hg.congr fun n => ?_
  simp only [Function.comp_apply,deficit,← add_div,sub_add_cancel]

theorem log_bounds {n : ℕ} (S : Finset ℕ) (hs : S ⊆ n.primesLE) :
    (S.card:ℝ)*Real.log n - deficit n ≤ Real.log (∏ p ∈ S,p : ℕ) ∧
    Real.log (∏ p ∈ S,p : ℕ) ≤ (S.card:ℝ)*Real.log n := by
  let f (p : ℕ) := Real.log n - Real.log p
  have hf (p : ℕ) (hp : p ∈ n.primesLE) : 0 ≤ f p := by
    obtain ⟨hl,hp'⟩ := Nat.mem_primesLE.mp hp
    exact sub_nonneg.mpr (Real.log_le_log (by exact_mod_cast hp'.pos) (by exact_mod_cast hl))
  have hn : 0 ≤ ∑ p ∈ S, f p := Finset.sum_nonneg fun p hp => hf p (hs hp)
  have hu : ∑ p ∈ S, f p ≤ ∑ p ∈ n.primesLE, f p :=
    Finset.sum_le_sum_of_subset_of_nonneg hs (fun p hp _ => hf p hp)
  simp only [f,Finset.sum_sub_distrib,Finset.sum_const,nsmul_eq_mul,
    Nat.primesLE_card_eq_primeCounting,← Chebyshev.theta_eq_sum_primesLE_log] at hn hu
  rw [Nat.cast_prod,Real.log_prod (fun p hp => by
    exact_mod_cast (Nat.mem_primesLE.mp (hs hp)).2.ne_zero)]
  unfold deficit
  constructor <;> linarith

theorem log_limit {S : ℕ → Finset ℕ} {a : ℝ} (hs : ∀ n, S n ⊆ n.primesLE)
    (hc : Tendsto (fun n => ((S n).card:ℝ) / n.primeCounting) atTop (𝓝 a)) :
    Tendsto (fun n => Real.log (∏ p ∈ S n,p : ℕ) / n) atTop (𝓝 a) := by
  have h₁ : Tendsto (fun n => ((S n).card:ℝ)*Real.log n / n) atTop (𝓝 a) := by
    have hh := hc.mul total_limit
    rw [mul_one] at hh
    refine hh.congr' ?_
    filter_upwards [Nat.tendsto_primeCounting.eventually (eventually_gt_atTop 0)] with n hn
    have hp : (n.primeCounting:ℝ) ≠ 0 := by exact_mod_cast hn.ne'
    change ((S n).card:ℝ) / n.primeCounting * (n.primeCounting * Real.log n / n) = _
    rw [← mul_div_assoc,← mul_assoc,div_mul_cancel₀ _ hp]
  have h₀ := h₁.sub deficit_limit
  rw [sub_zero] at h₀
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le' h₀ h₁
  · filter_upwards with n
    simp only [← sub_div]
    exact div_le_div_of_nonneg_right (log_bounds _ (hs n)).1 (Nat.cast_nonneg _)
  filter_upwards with n
  exact div_le_div_of_nonneg_right (log_bounds _ (hs n)).2 (Nat.cast_nonneg _)

#print axioms sweep
#print axioms total_limit
#print axioms log_limit
end
end OrbitChain.Spacing.Density.Artin
