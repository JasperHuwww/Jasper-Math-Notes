import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Finite inequalities for aggregate-energy-endpoints.md. -/
namespace P1109.AggregateEnergyEndpoints
open Finset

/-- Concavity bound for the expected size of a rounded set, t = u^4. -/
theorem clipped_size (u : ℝ) :
    1 ≤ u^4 + 4/3*(1-u^3) := by
  have he : u^4+4/3*(1-u^3)-1=(u-1)^2*((u+1/3)^2+2/9) := by ring
  have hp : 0 ≤ (u-1)^2*((u+1/3)^2+2/9) :=
    mul_nonneg (sq_nonneg _) (by linarith [sq_nonneg (u+1/3)])
  linarith

/-- Transfer a uniform exceptional-count bound to a union of pieces. -/
theorem disjoint_budget {ι : Type*} (s : Finset ι)
    (exc size : ι → ℝ) (ε : ℝ) (h : ∀ i ∈ s, exc i ≤ ε * size i) :
    ∑ i ∈ s, exc i ≤ ε * ∑ i ∈ s, size i := by
  rw [mul_sum]
  exact sum_le_sum h

/-- A list family missing at most half the threshold on average. -/
theorem vertex_count (M good miss t : ℝ)
    (ht : 0 < t) (h1 : (M-good)*t ≤ miss) (h2 : miss ≤ M*t/2) :
    M ≤ 2*good := by
  apply le_of_mul_le_mul_right _ ht
  linarith

/-- If every complement of a half list has mass c, two laws overlap
after applying an arbitrary permutation. The hypotheses here bound
the mass on the larger side of the partition by comparison. -/
theorem overlap {ι : Type*} (s : Finset ι) (p q : ι → ℝ) (c : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hq : ∀ i ∈ s, 0 ≤ q i)
    (h : c ≤ ∑ i ∈ s, (if p i ≤ q i then p i else 0) ∨
         c ≤ ∑ i ∈ s, (if p i ≤ q i then 0 else q i)) :
    c ≤ ∑ i ∈ s, min (p i) (q i) := by
  rcases h with hl | hr
  · apply hl.trans
    apply sum_le_sum
    intro i hi
    split
    · exact le_min le_rfl (by assumption)
    · exact le_min (hp i hi) (hq i hi)
  · apply hr.trans
    apply sum_le_sum
    intro i hi
    split
    · exact le_min (hp i hi) (hq i hi)
    · exact le_min (le_of_not_ge (by assumption)) le_rfl

/-- More than half the branches on each side survive pruning. -/
theorem matched (left right common n η : ℝ) (hl : (1/2+η)*n ≤ left)
    (hr : (1/2+η)*n ≤ right) (hu : left+right ≤ n+common) :
    2*η*n ≤ common := by linarith

/-- Control an exponential order statistic from below by its upper tail. -/
theorem child_moment {ι : Type*} (s : Finset ι) (cost : ι → ℝ) (z m : ℝ)
    (hz : 0 ≤ z) (hm : m ≤ s.card) (h : ∀ i ∈ s, z ≤ cost i) :
    m*z ≤ ∑ i ∈ s, cost i := by
  have h1 : (∑ _i ∈ s, z) ≤ ∑ i ∈ s, cost i := sum_le_sum h
  simp only [sum_const, nsmul_eq_mul] at h1
  exact (mul_le_mul_of_nonneg_right hm hz).trans h1

/-- Iterate the conditional moment bound on a list sampled without replacement. -/
theorem tree_budget (m : ℕ → ℝ) (g : ℝ) (hg : 0 ≤ g) (h0 : m 0 ≤ 1)
    (h : ∀ i, m (i+1) ≤ g*m i) (k : ℕ) : m k ≤ g^k := by
  induction k with
  | zero => simpa using h0
  | succ k ih =>
    rw [pow_succ']
    exact (h k).trans (mul_le_mul_of_nonneg_left ih hg)

/-- The quota does not exhaust half the prime stock before termination. -/
theorem quota (used stock cap size : ℝ)
    (hc : 0 < cap) (h : used*cap < size/2) (hs : size ≤ stock*cap) :
    2*used < stock := by
  apply lt_of_mul_lt_mul_right _ (le_of_lt hc)
  linarith

#print axioms clipped_size
#print axioms disjoint_budget
#print axioms vertex_count
#print axioms overlap
#print axioms matched
#print axioms child_moment
#print axioms tree_budget
#print axioms quota
/-- Marginal of a reserve sum after mixing with its residual distribution. -/
theorem reserve (v p u q : ℝ) (h : (1-v)*q = p-v*u) :
    v*u+(1-v)*q=p := by linarith

/-- Truncating both laws at the uniform mass gives a lower bound. -/
theorem clipped_product (u a b : ℝ) (ha : a ≤ u) (hb : b ≤ u) :
    u^2-u*(u-a)-u*(u-b) ≤ a*b := by
  nlinarith [mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hb)]

/-- If j levels are bad, many slots have at least j/4 defects. -/
theorem exceptional_slots (s j m : ℝ) (hj : 0 < j)
    (h : s*j/2 ≤ m*j+(s-m)*j/4) : s/3 ≤ m := by
  apply le_of_mul_le_mul_right _ hj
  linarith

/-- Use a rational upper bound 1/(1+1.4*x) on the exponential. -/
theorem narrow_margin (x : ℝ) (hx : 0 < x) (hb : x ≤ 0.01) :
    1 < (1-4*x/50)*(1+1.4*x) ∧ 0 < 1-91*x ∧
    (2-20*x)*(0.13+0.6*x)-2*0.13 ≤ -1.4*x := by
  constructor
  · nlinarith [mul_le_mul_of_nonneg_left hb hx.le]
  constructor
  · linarith
  · nlinarith [sq_nonneg x]

#print axioms reserve
#print axioms clipped_product
#print axioms exceptional_slots
#print axioms narrow_margin
end P1109.AggregateEnergyEndpoints
