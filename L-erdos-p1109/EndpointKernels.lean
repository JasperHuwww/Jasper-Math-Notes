import Mathlib.Basic.Real.Basic
import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-!
Selected finite steps of prime-conditional-tv.md, full-shift-tv.md and
endpoint-kernels.md. No limit statement is formalized here.
-/
namespace P1109.EndpointKernels

open Finset

/-- Bregman divergence for the integrated positive-part tests. -/
theorem convex_gap (z v : ℝ) (hz : 0 ≤ z) (hv : 0 ≤ v) :
    z^2/(1+z) - v^2/(1+v) - (1-1/(1+v)^2)*(z-v) =
    (z-v)^2/((1+z)*(1+v)^2) := by
  have ha : 0 < 1+z := by linarith
  have hb : 0 < 1+v := by linarith
  field_simp
  ring

/-- The factor 2 in the centred Gaussian test is the cross term. -/
theorem collision_to_square {J : Type*} [Fintype J] (P Q : J → ℝ) :
    ∑ j, (P j-Q j)^2 =
       (∑ j, P j^2) - 2*(∑ j, P j*Q j) + ∑ j, Q j^2 := by
  rw [mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
  exact sum_congr rfl fun j _ => by ring

/-- An exact sum over two replicates given a common shift. -/
theorem conditional_collision {X J : Type*} [Fintype X] [Fintype J]
    [DecidableEq J] (π : X → J) (p : X → ℝ) :
    (∑ j, (∑ x, if π x = j then p x else 0)^2) =
    ∑ x, ∑ y, if π x = π y then p x * p y else 0 := by
  simp only [sq, sum_mul, mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro x _
  rw [sum_comm]
  apply sum_congr rfl
  intro y _
  simp [Eq.comm, mul_comm]

/-- Detailed balance for the kernel with one endpoint fixed. -/
theorem balance {J : Type*} [AddCommGroup J] [Fintype J]
    (D : J → ℝ) (z u v : J)
    (hu : (∑ w, D w * D (u+w-z)) ≠ 0)
    (hv : (∑ w, D w * D (v+w-z)) ≠ 0) :
    (D u * (∑ w, D w * D (u+w-z))) *
        (D v * D (u+v-z) / ∑ w, D w * D (u+w-z)) =
    (D v * (∑ w, D w * D (v+w-z))) *
        (D u * D (v+u-z) / ∑ w, D w * D (v+w-z)) := by
  rw [add_comm v u]
  field_simp

/-- Contraction of one approximate invariant measure under minorization.
The two tail terms must stay outside the division by ε. -/
theorem minorization (d d' err ε a b : ℝ) (he : 0 < ε)
    (htri : d ≤ err+d') (hover : d' ≤ d-ε*max (d-a-b) 0) :
    d ≤ a+b+err/ε := by
  have h := mul_le_mul_of_nonneg_left (le_max_left (d-a-b) 0) he.le
  have hc : d-a-b ≤ err/ε := (le_div_iff₀ he).2 (by linarith)
  linarith

/-- Gaussian precision after integrating out the second free endpoint. -/
theorem conditional_square (z u : ℝ) :
    u^2+(u-z)^2/2 = 3/2*(u-z/3)^2+z^2/3 := by ring

#print axioms convex_gap
#print axioms collision_to_square
#print axioms conditional_collision
#print axioms balance
#print axioms minorization
#print axioms conditional_square

end P1109.EndpointKernels
