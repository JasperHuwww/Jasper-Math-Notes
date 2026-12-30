import Mathlib.FieldTheory.Finiteness
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.NormNum

/-! Local formal checks for the all-size proof.
    Geometry, the combinatorial counting identities and growth are separate inputs. -/
namespace RamseyForest

/-- Singletons have to be handled separately from this identity. -/
theorem birth (A L Z F a b d c q : ℤ)
    (joins : 3*L=a+2*b+2*d+3*c+4*q)
    (angles : A=a+b+d+c+q)
    (born : 2*L=A-Z+F)
    (fans : 3*F=b+2*c+4*q) :
    3*L-2*A=q-d-3*Z := by linarith

/-- Score less weight at an incidence with fan indicator f and opposite bit o. -/
def cell (h g f o : ℕ) : ℤ :=
  let j := 1+h-f+o
  if j=1 then -1
  else if j=3 then (if o=1 then 1 else -1)
  else if j=4 then (if h=2 ∧ g=1 then 0 else 2)
  else 0

def row (h g t : ℕ) : ℤ :=
  t * cell h g 1 1 + ((h-t : ℕ) : ℤ) * cell h g 1 0 +
  ((g-t : ℕ) : ℤ) * cell h g 0 1 + ((3+t-h-g : ℕ) : ℤ) * cell h g 0 0

/-- All feasible values of the overlap, with the saving at (1,0). -/
theorem flags (h g t : ℕ) (hh : h ≤ 3) (hg : g ≤ 3)
    (ht : t ≤ h) (hu : t ≤ g) (hs : h+g ≤ 3+t) :
    row h g t + (if h=1 ∧ g=0 then 1 else 0) ≤ 3*((g-1 : ℕ) : ℤ) := by
  interval_cases h <;> interval_cases g <;> interval_cases t <;>
    norm_num [row, cell] at *

/-- Elimination of the diagonal angles and full squares. -/
theorem leafCost (E Z X Y Q D W : ℤ)
    (birthEq : E=Q-D-3*Z)
    (incidence : E ≤ 2*X-6*Q-Y+3*W)
    (sides : 2*X-4*Q ≤ Y+2*D) :
    E ≤ W-2*Z := by omega

/-- Sum of the local charges on a nonempty subforest. -/
theorem deficit (E V A : ℤ)
    (charges : E ≤ -2*V+2*A) (acyclic : A ≤ V-1) : E ≤ -2 := by omega

/-- At most one nonzero vector fits in the kernel of a binary map
    if it has cardinality two. The rank calculation is an input. -/
theorem kernelCollision {U : Type} [Zero U] (ker : Finset U) (x y : U)
    (hz : 0 ∈ ker) (hx : x ∈ ker) (hy : y ∈ ker)
    (hnx : x ≠ 0) (hny : y ≠ 0) (small : ker.card ≤ 2) : x = y := by
  classical
  by_contra h
  have inside : ({0,x,y} : Finset U) ⊆ ker := by
    intro z hmem
    simp only [Finset.mem_insert, Finset.mem_singleton] at hmem
    rcases hmem with rfl | rfl | rfl <;> assumption
  have n : ({0,x,y} : Finset U).card = 3 := by
    simp [h, Ne.symm hnx, Ne.symm hny]
  have bound := Finset.card_le_card inside
  omega

/-- The rank obstruction in the proof that an alternative path is impossible. -/
theorem rankObstruction {K U V : Type} [Field K] [Fintype K] (two : Fintype.card K = 2)
    [AddCommGroup U] [Module K U] [Module.Finite K U] [Fintype U]
    [AddCommGroup V] [Module K V] (f : U →ₗ[K] V)
    (hU : Module.finrank K U = 3) (rank : 2 ≤ Module.finrank K (LinearMap.range f))
    (x y : U) (x0 : x ≠ 0) (y0 : y ≠ 0) (fx : f x = 0) (fy : f y = 0) : x = y := by
  classical
  have hd : Module.finrank K (LinearMap.ker f) ≤ 1 := by
    have h := f.finrank_range_add_finrank_ker
    omega
  have hc : Fintype.card (LinearMap.ker f) ≤ 2 := by
    rw [Module.card_eq_pow_finrank (K := K), two]
    interval_cases q : Module.finrank K (LinearMap.ker f) <;> norm_num
  let a : LinearMap.ker f := ⟨x, LinearMap.mem_ker.mpr fx⟩
  let b : LinearMap.ker f := ⟨y, LinearMap.mem_ker.mpr fy⟩
  have ha : a ≠ 0 := fun h => x0 (congrArg Subtype.val h)
  have hb : b ≠ 0 := fun h => y0 (congrArg Subtype.val h)
  have hab := kernelCollision Finset.univ a b (by simp) (by simp) (by simp)
    ha hb (by simpa using hc)
  exact congrArg Subtype.val hab

/-- A sparse cluster with total deficit at least two pays for its angles. -/
theorem tightBudget (u k E A : ℤ)
    (hu : u < k) (hk : k ≥ 4) (hE : E ≤ -2) (fans : A + 2*E ≤ 6*u) :
    A + 3*k*E ≤ 0 := by
  nlinarith [mul_nonneg (show 0 ≤ 3*k-2 by omega) (show 0 ≤ -2-E by omega)]

/-- A sparse cluster containing a marked member is charged only once. -/
theorem markedBudget (u k E A : ℤ)
    (hu : u < k) (hk : k ≥ 4) (hE : E ≤ 2*u) (fans : A + 2*E ≤ 6*u) :
    A + 3*k*E ≤ 6*k^2 := by
  nlinarith [mul_nonneg (show 0 ≤ 3*k-2 by omega) (show 0 ≤ 2*(k-1)-E by omega)]

/-- Integer form of the last quantitative estimate, with denominators cleared. -/
theorem allSizes (n k N : ℤ) (hn : 96*k^5 ≤ n)
    (ineq : n^3 ≤ 48*k^5*n^2+96*k^4*N) :
    n^3 ≤ 192*k^4*N := by
  have h := mul_le_mul_of_nonneg_right hn (sq_nonneg n)
  linarith

end RamseyForest
#print axioms RamseyForest.birth
#print axioms RamseyForest.flags
#print axioms RamseyForest.leafCost
#print axioms RamseyForest.deficit
#print axioms RamseyForest.kernelCollision

#print axioms RamseyForest.rankObstruction

#print axioms RamseyForest.tightBudget
#print axioms RamseyForest.markedBudget
#print axioms RamseyForest.allSizes
