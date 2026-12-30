import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local finite lemmas for three return orders and rerouting.
No geometric or asymptotic result is assumed as an axiom. -/
namespace P1085Review
open Finset

/-- Heavy intersection sites on one middle support, excluding
that support from the columns. The input bound comes from
at most two intersections with each distinct other support. -/
theorem return_site_filter {ι κ : Type*}
    (points : Finset ι) (circles : Finset κ)
    (a : κ → ℝ) (meets : ι → κ → Prop)
    [∀ i j, Decidable (meets i j)] (B : ℝ)
    (ha : ∀ j ∈ circles, 0 ≤ a j)
    (hB : ∀ i ∈ points, B ≤ ∑ j ∈ circles, if meets i j then a j else 0)
    (h2 : ∀ j ∈ circles, (points.filter fun i => meets i j).card ≤ 2) :
    (points.card : ℝ)*B ≤ 2 * ∑ j ∈ circles, a j := by
  calc
    _ = ∑ _i ∈ points, B := by rw [sum_const, nsmul_eq_mul]
    _ ≤ ∑ i ∈ points, ∑ j ∈ circles, if meets i j then a j else 0 :=
      sum_le_sum hB
    _ = ∑ j ∈ circles, ∑ i ∈ points, if meets i j then a j else 0 := sum_comm
    _ ≤ _ := by
      rw [mul_sum]
      refine sum_le_sum fun j hj => ?_
      rw [← sum_filter, sum_const, nsmul_eq_mul]
      refine mul_le_mul_of_nonneg_right ?_ (ha j hj)
      exact_mod_cast h2 j hj

private theorem return_scalar_cs {ι : Type*} (s : Finset ι) (f : ι → ℝ) :
    (∑ i ∈ s, f i)^2 ≤ (s.card : ℝ) * ∑ i ∈ s, (f i)^2 := by
  have hh : (∑ i ∈ s, f i)^2 ≤
      (∑ _i ∈ s, (1 : ℝ)) * ∑ i ∈ s, (f i)^2 := by
    refine sum_sq_le_sum_mul_sum_of_sq_le_mul s (fun _ _ => zero_le_one)
      (fun i _ => sq_nonneg (f i)) ?_
    intro i hi
    rw [one_mul]
  simpa only [sum_const, nsmul_eq_mul, mul_one] using hh

/-- Weighted four-cycle lower bound, including repeated labels.
The matrix may have arbitrary real entries and either shore may be empty. -/
theorem return_walk_bound {ι κ : Type*} (s : Finset ι) (t : Finset κ)
    (B : ι → κ → ℝ) :
    (∑ j ∈ t, ∑ i ∈ s, B i j)^4 ≤
      (t.card : ℝ)^2 * (s.card : ℝ)^2 *
      ∑ i ∈ s, ∑ l ∈ s, (∑ j ∈ t, B i j * B l j)^2 := by
  let A (i l : ι) := ∑ j ∈ t, B i j * B l j
  have hsum : (∑ j ∈ t, (∑ i ∈ s, B i j)^2) =
      ∑ i ∈ s, ∑ l ∈ s, A i l := by
    unfold A
    simp_rw [sq, sum_mul, mul_sum]
    rw [sum_comm]
    exact sum_congr rfl fun _ _ => sum_comm
  have hc := return_scalar_cs t (fun j => ∑ i ∈ s, B i j)
  rw [hsum] at hc
  have hr : (∑ i ∈ s, ∑ l ∈ s, A i l)^2 ≤
      (s.card : ℝ)^2 * ∑ i ∈ s, ∑ l ∈ s, (A i l)^2 := by
    apply (return_scalar_cs s (fun i => ∑ l ∈ s, A i l)).trans
    rw [sq, mul_assoc]
    refine mul_le_mul_of_nonneg_left ?_ (Nat.cast_nonneg _)
    rw [mul_sum]
    exact sum_le_sum fun i _ => return_scalar_cs s (A i)
  have hc2 := mul_self_le_mul_self (sq_nonneg _) hc
  simp only [← sq, mul_pow] at hc2
  rw [show (4 : ℕ) = 2*2 from rfl, pow_mul, mul_assoc ((t.card : ℝ)^2)]
  exact le_trans hc2 (mul_le_mul_of_nonneg_left hr (sq_nonneg _))

/-- Charge one ordered pair of neighboring slots of the walk.
Rows i are first edges, j offending adjacent edges, and k the
third choices. Closing a walk has total mass at most one. -/
theorem return_veto_charge {ι κ τ : Type*}
    (s : Finset ι) (t : ι → Finset κ) (u : ι → κ → Finset τ)
    (a : ι → ℝ) (b : ι → κ → ℝ) (c f : ι → κ → τ → ℝ)
    (L D : ℝ) (hD : 0 ≤ D)
    (ha : ∀ i ∈ s, 0 ≤ a i)
    (hb : ∀ i ∈ s, ∀ j ∈ t i, 0 ≤ b i j)
    (hc : ∀ i ∈ s, ∀ j ∈ t i, ∀ l ∈ u i j, 0 ≤ c i j l)
    (hL : ∀ i ∈ s, (∑ j ∈ t i, b i j) ≤ L)
    (hdeg : ∀ i ∈ s, ∀ j ∈ t i, (∑ l ∈ u i j, c i j l) ≤ D)
    (hf : ∀ i ∈ s, ∀ j ∈ t i, ∀ l ∈ u i j, f i j l ≤ 1) :
    (∑ i ∈ s, a i * ∑ j ∈ t i, b i j * ∑ l ∈ u i j, c i j l * f i j l)
      ≤ (∑ i ∈ s, a i)*L*D := by
  rw [mul_assoc, sum_mul]
  refine sum_le_sum fun i hi => mul_le_mul_of_nonneg_left ?_ (ha i hi)
  apply le_trans _ (mul_le_mul_of_nonneg_right (hL i hi) hD)
  rw [sum_mul]
  refine sum_le_sum fun j hj => mul_le_mul_of_nonneg_left ?_ (hb i hi j hj)
  apply le_trans _ (hdeg i hi j hj)
  exact sum_le_sum fun l hl => mul_le_of_le_one_right
    (hc i hi j hj l hl) (hf i hi j hj l hl)

/-- Wedges V in the chosen order and their reversals together
cover the square of each row. Ties may count twice. -/
theorem return_ordered_wedges {ι κ : Type*}
    (s : Finset ι) (t : Finset κ)
    (d : ι → ℝ) (V : κ → κ → ℝ)
    (h : (∑ i ∈ s, (d i)^2) ≤ ∑ j ∈ t, ∑ l ∈ t, (V j l + V l j)) :
    (∑ i ∈ s, d i)^4 ≤ 4 * (s.card : ℝ)^2 * (t.card : ℝ)^2 *
      ∑ j ∈ t, ∑ l ∈ t, (V j l)^2 := by
  have h₀ : (∑ i ∈ s, (d i)^2) ≤ 2*(∑ j ∈ t, ∑ l ∈ t, V j l) := by
    simp only [sum_add_distrib] at h
    rw [sum_comm (s := t) (t := t) (f := fun j l => V l j)] at h
    linarith only [h]
  have h₁ := (return_scalar_cs s d).trans
    (mul_le_mul_of_nonneg_left h₀ (Nat.cast_nonneg _))
  have h₂ : (∑ j ∈ t, ∑ l ∈ t, V j l)^2 ≤
      (t.card : ℝ)^2 * ∑ j ∈ t, ∑ l ∈ t, (V j l)^2 := by
    apply (return_scalar_cs t (fun j => ∑ l ∈ t, V j l)).trans
    rw [sq, mul_assoc]
    refine mul_le_mul_of_nonneg_left ?_ (Nat.cast_nonneg _)
    rw [mul_sum]
    exact sum_le_sum fun j _ => return_scalar_cs t (V j)
  have h₃ := mul_self_le_mul_self (sq_nonneg _) h₁
  have h₄ := mul_le_mul_of_nonneg_left h₂ (sq_nonneg (s.card : ℝ))
  linarith only [h₃, h₄]

/-- The two halves of an even walk are indexed by their ordered
initial and opposite vertices. b counts favorable initial wedges. -/
theorem return_two_turns {ι : Type*} (s : Finset ι) (a b : ι → ℝ)
    {T : ℝ} (ht : 0 < T)
    (hall : (∑ i ∈ s, (a i)^2) = T/2)
    (hone : T/4 ≤ ∑ i ∈ s, a i*b i) :
    T/8 ≤ ∑ i ∈ s, (b i)^2 := by
  have hcs : (∑ i ∈ s, a i*b i)^2 ≤
      (∑ i ∈ s, (a i)^2) * ∑ i ∈ s, (b i)^2 := by
    refine sum_sq_le_sum_mul_sum_of_sq_le_mul s
      (fun i _ => sq_nonneg _) (fun i _ => sq_nonneg _) ?_
    intro i hi
    rw [mul_pow]
  rw [hall] at hcs
  apply le_of_mul_le_mul_left _ ht
  have hl := mul_self_le_mul_self (show 0 ≤ T/4 by linarith) hone
  linarith only [hl,hcs]

/-- Row and column controls for an oriented veto matrix imply
an operator estimate. The two index types may be different. -/
theorem return_veto_norm {ι κ : Type*} (s : Finset ι) (t : Finset κ)
    (V : ι → κ → ℝ) (x : κ → ℝ) (p : ℝ) (hp : 0 ≤ p)
    (hv : ∀ i ∈ s, ∀ j ∈ t, 0 ≤ V i j)
    (hr : ∀ i ∈ s, (∑ j ∈ t, V i j) ≤ p)
    (hc : ∀ j ∈ t, (∑ i ∈ s, V i j) ≤ 1) :
    (∑ i ∈ s, (∑ j ∈ t, V i j*x j)^2) ≤ p * ∑ j ∈ t, (x j)^2 := by
  calc
    _ ≤ ∑ i ∈ s, p * ∑ j ∈ t, V i j*(x j)^2 := by
      refine sum_le_sum fun i hi => ?_
      have hn : ∀ j ∈ t, 0 ≤ V i j*(x j)^2 :=
        fun j hj => mul_nonneg (hv i hi j hj) (sq_nonneg _)
      refine le_trans (sum_sq_le_sum_mul_sum_of_sq_le_mul t (hv i hi) hn ?_)
        (mul_le_mul_of_nonneg_right (hr i hi) (sum_nonneg hn))
      intro j hj
      exact le_of_eq (by ring)
    _ ≤ _ := by
      rw [← mul_sum, sum_comm]
      refine mul_le_mul_of_nonneg_left (sum_le_sum fun j hj => ?_) hp
      rw [← sum_mul]
      exact mul_le_of_le_one_left (sq_nonneg _) (hc j hj)

#print axioms return_two_turns
#print axioms return_veto_norm
#print axioms return_ordered_wedges
#print axioms return_site_filter
#print axioms return_walk_bound
#print axioms return_veto_charge
end P1085Review
