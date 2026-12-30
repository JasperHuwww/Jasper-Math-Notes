import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

/-! Finite parts of the cyclic window argument. The one-circle
covering estimate and the geometric multiplicity bounds are inputs. -/
namespace P1085Review
open Finset

/-- Count a different exceptional set at each position using a separate
cyclic covering for each external support. -/
theorem sum_cyclic_exceptions {ι κ : Type*}
    (s : Finset ι) (t : Finset κ)
    (bad flag : ι → κ → ℝ) (θ : ℝ)
    (hc : ∀ G ∈ t, θ * (∑ i ∈ s, bad i G) ≤ 6 * ∑ i ∈ s, flag i G) :
    θ * (∑ i ∈ s, ∑ G ∈ t, bad i G) ≤
      6 * ∑ i ∈ s, ∑ G ∈ t, flag i G := by
  have h := sum_le_sum hc
  rw [← mul_sum, ← mul_sum, sum_comm, sum_comm (s := t) (t := s) (f := fun G i => flag i G)] at h
  exact h

/-- Weighted completion charge, summed over all flagged neighbor choices. -/
theorem window_completion_sum {ι κ : Type*} (s : Finset ι) (t : Finset κ)
    (p : ι → ℝ) (q : κ → ℝ) (m : ι → κ → ℝ) (R W : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hq : ∀ j ∈ t, 0 ≤ q j)
    (hm : ∀ i ∈ s, ∀ j ∈ t, m i j ≤ R)
    (hR : 0 ≤ R) (hW : (∑ j ∈ t, q j) ≤ 2*W) :
    (∑ i ∈ s, p i * ∑ j ∈ t, q j * m i j) ≤ (∑ i ∈ s, p i) * (2*W*R) := by
  rw [sum_mul]
  refine sum_le_sum fun i hi => mul_le_mul_of_nonneg_left ?_ (hp i hi)
  apply le_trans _ (mul_le_mul_of_nonneg_right hW hR)
  rw [sum_mul]
  exact sum_le_sum fun j hj => mul_le_mul_of_nonneg_left (hm i hi j hj) (hq j hj)

/-- Ceiling of half of the integer length d is at most (d+1)/2.
Here old positions are excluded along with their two neighbors. -/
theorem online_density (d i : ℝ) (hi : 0 ≤ i) (hd : 100+90*i ≤ d) :
    d/4 ≤ d-(d+1)/2-d/16-3*d/1000-12*(1+i)-3*i := by
  linarith

/-- Quadratic absorption after counting ordered pairs of distinct
supports at weighted points. The empty family is allowed. -/
theorem excess_absorb (T D r N : ℝ) (hd : 0 ≤ D)
    (hr : 0 ≤ r) (hn : 0 ≤ N) (hlarge : 8*D ≤ r^2)
    (hmass : r*N ≤ T) (hcs : T^2 ≤ 2*D*(T+2*N^2)) :
    T ≤ 4*D := by
  have h₁ := mul_le_mul_of_nonneg_right hlarge (sq_nonneg N)
  have h₂ := mul_self_le_mul_self (mul_nonneg hr hn) hmass
  by_contra! h
  have ht : 0 < T := by linarith
  linarith only [h₁,h₂,hcs,mul_lt_mul_of_pos_right h ht]

/-- A large total at a set of marks costs the sum over distinct marks
once per old support. This estimate is independent of list lengths. -/
theorem exceptional_marks {ι κ : Type*} (s u : Finset ι) (t : Finset κ)
    (H : ι → κ → ℝ) (b : ℝ) (hs : u ⊆ s)
    (hn : ∀ i ∈ s, ∀ G ∈ t, 0 ≤ H i G)
    (ht : ∀ G ∈ t, (∑ i ∈ s, H i G) ≤ b/2)
    (hu : ∀ i ∈ u, 100*(t.card : ℝ) ≤ ∑ G ∈ t, H i G) :
    (u.card : ℝ) * (100*t.card) ≤ t.card * (b/2) := by
  calc
    _ = ∑ _i ∈ u, 100*(t.card : ℝ) := by rw [sum_const, nsmul_eq_mul]
    _ ≤ ∑ i ∈ u, ∑ G ∈ t, H i G := sum_le_sum hu
    _ = ∑ G ∈ t, ∑ i ∈ u, H i G := sum_comm
    _ ≤ ∑ _G ∈ t, b/2 := by
      refine sum_le_sum fun G hG => le_trans ?_ (ht G hG)
      exact sum_le_sum_of_subset_of_nonneg hs (fun i hi _ => hn i hi G hG)
    _ = _ := by rw [sum_const, nsmul_eq_mul]

#print axioms sum_cyclic_exceptions
#print axioms window_completion_sum
#print axioms online_density
#print axioms excess_absorb
#print axioms exceptional_marks
end P1085Review
