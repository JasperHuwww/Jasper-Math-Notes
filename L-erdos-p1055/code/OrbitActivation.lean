import Mathlib.Topology.Algebra.InfiniteSum.Real
import Mathlib.Topology.Algebra.InfiniteSum.Order
import Mathlib.Topology.Algebra.InfiniteSum.Ring
import Mathlib.Tactic.Positivity
import OrbitChain
import Mathlib.Data.Nat.ChineseRemainder
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- One-step lower bounds for the activation of a new prime. -/
namespace OrbitChain.Activation

variable {p a r x y : ℕ}

theorem shift (hp : p.Prime) (ha : ¬ p ∣ a) (hr : ¬ p ∣ r) :
    ∃ g ∈ Finset.Ico 1 p, a*g ≡ r [MOD p] := by
  obtain ⟨k,hk,hk'⟩ := Nat.chineseRemainder (hp.coprime_iff_not_dvd.mpr ha) r 0
  obtain ⟨z,hz⟩ := Nat.modEq_zero_iff_dvd.mp hk'
  rw [hz] at hk
  have he := ((Nat.mod_modEq z p).mul_left a).trans hk
  refine ⟨z%p, Finset.mem_Ico.mpr ⟨?_,Nat.mod_lt _ hp.pos⟩,he⟩
  by_contra! h
  have h0 : z%p = 0 := by omega
  rw [h0,mul_zero] at he
  exact hr (Nat.modEq_zero_iff_dvd.mp he.symm)

theorem target (hp : p.Prime) (hx : ¬ p ∣ x+1) :
    ∃ r ∈ Finset.Ico 1 p, p ∣ x+1+r := by
  have hu := Nat.mod_lt (x+1) hp.pos
  have hl := mt Nat.dvd_iff_mod_eq_zero.mpr hx
  refine ⟨p-((x+1)%p), Finset.mem_Ico.mpr ⟨by omega,by omega⟩,?_⟩
  apply Nat.modEq_zero_iff_dvd.mp
  apply ((Nat.mod_modEq (x+1) p).symm.add_right _).trans
  rw [Nat.add_sub_of_le hu.le]
  exact Nat.modEq_zero_iff_dvd.mpr (dvd_refl _)

theorem new_active (hp : p.Prime) (ha : ¬ p ∣ a) (ht : p ∣ x+1+a)
    (hy : a*y ≡ x+1 [MOD p]) : p ∣ y+1 := by
  have he := (hy.add_right a).trans (Nat.modEq_zero_iff_dvd.mpr ht)
  rw [← Nat.mul_succ] at he
  exact (hp.dvd_mul.mp (Nat.modEq_zero_iff_dvd.mp he)).resolve_left ha

/-- Under shift domination, every nonzero target has mass at least
    1/((p-1) H), with total mass one and distortion bound H. -/
theorem mass_bound {f : ℕ → ℝ} {H : ℝ} (hp : p.Prime)
    (htotal : ∑ a ∈ Finset.Ico 1 p, f a = 1)
    (hshift : ∀ a ∈ Finset.Ico 1 p, ∀ g ∈ Finset.Ico 1 p,
      f a ≤ H * f (a*g%p))
    (hr : r ∈ Finset.Ico 1 p) : 1 ≤ ((p-1 : ℕ) : ℝ) * (H * f r) := by
  have hd (a : ℕ) (ha : a ∈ Finset.Ico 1 p) : ¬ p ∣ a := by
    obtain ⟨hl,hu⟩ := Finset.mem_Ico.mp ha
    exact fun h => (Nat.not_le_of_lt hu) (Nat.le_of_dvd hl h)
  have he := Finset.sum_le_card_nsmul (Finset.Ico 1 p) f (H*f r) (by
    intro a ha
    obtain ⟨g,hg,h⟩ := shift hp (hd a ha) (hd r hr)
    have ht := hshift a ha g hg
    change a*g%p = r%p at h
    rw [h,Nat.mod_eq_of_lt (Finset.mem_Ico.mp hr).2] at ht
    exact ht)
  rw [htotal,Nat.card_Ico,nsmul_eq_mul] at he
  exact he

/-- The probability of a fresh activation is bounded from below. The
    input distribution may have infinite support. H bounds the distortion
    from increasing exponents at the already active smaller primes. -/
theorem activation_bound (hp : p.Prime) (hx : ¬ p ∣ x+1)
    {w : ℕ → ℝ} {H : ℝ} (hH : 0 ≤ H) (hw : ∀ a, 0 ≤ w a)
    (hs : Summable w) (ht : ∑' a, w a = 1) (hz : ∀ a, p ∣ a → w a = 0)
    (hd : ∀ a, ∀ g ∈ Finset.Ico 1 p, w a ≤ H * w (a*g)) :
    1 ≤ ((p-1 : ℕ) : ℝ) * (H * ∑' a, if p ∣ x+1+a then w a else 0) := by
  let f (r a : ℕ) := if a%p = r then w a else 0
  have hf (r a : ℕ) : 0 ≤ f r a := by unfold f; split <;> simp [hw]
  have hsum (r : ℕ) : Summable (f r) :=
    Summable.of_nonneg_of_le (hf r) (fun a => by unfold f; split <;> simp [hw]) hs
  have htot : ∑ r ∈ Finset.Ico 1 p, ∑' a, f r a = 1 := by
    rw [← Summable.tsum_finsetSum (s := Finset.Ico 1 p) (f := f) (fun r _ => hsum r), ← ht]
    apply tsum_congr
    intro a
    unfold f
    rw [Finset.sum_ite_eq]
    by_cases h : a%p = 0
    · simp [hz a (Nat.dvd_iff_mod_eq_zero.mpr h)]
    · exact ite_eq_left (Finset.mem_Ico.mpr ⟨by omega,Nat.mod_lt _ hp.pos⟩)
  have he (r : ℕ) (_hr : r ∈ Finset.Ico 1 p) (g : ℕ) (hg : g ∈ Finset.Ico 1 p) :
      ∑' a, f r a ≤ H * ∑' a, f (r*g%p) a := by
    rw [← tsum_mul_left]
    apply Summable.tsum_le_tsum_of_inj (fun a => a*g)
      (fun _ _ h => Nat.mul_right_cancel (Finset.mem_Ico.mp hg).1 h)
      (fun c _ => mul_nonneg hH (hf _ _)) _ (hsum _) ((hsum _).mul_left H)
    intro a
    by_cases h : a%p = r
    · have h' : a*g%p = r*g%p := by rw [← h, Nat.mod_mul_mod]
      unfold f
      rw [ite_eq_left h,ite_eq_left h']
      exact hd a g hg
    · rw [show f r a = 0 from ite_eq_right h]
      exact mul_nonneg hH (hf _ _)
  obtain ⟨r,hr,htr⟩ := target hp hx
  have hite (a : ℕ) : (if p ∣ x+1+a then w a else 0) = f r a := by
    have hi : p ∣ x+1+a ↔ a%p = r := by
      rw [← Nat.modEq_zero_iff_dvd]
      have h0 := Nat.modEq_zero_iff_dvd.mpr htr
      constructor
      · intro h
        have h1 := Nat.ModEq.add_left_cancel' (x+1) (h.trans h0.symm)
        exact (show a%p = r%p from h1).trans (Nat.mod_eq_of_lt (Finset.mem_Ico.mp hr).2)
      · intro h
        have h1 : a ≡ r [MOD p] := h.trans (Nat.mod_eq_of_lt (Finset.mem_Ico.mp hr).2).symm
        exact (h1.add_left _).trans h0
    unfold f
    simp only [hi]
  simp_rw [hite]
  exact mass_bound (f := fun r => ∑' a, f r a) hp htot he hr

#print axioms shift
#print axioms new_active
#print axioms activation_bound
end OrbitChain.Activation
