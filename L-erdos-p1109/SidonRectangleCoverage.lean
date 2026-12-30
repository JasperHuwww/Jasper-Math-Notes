import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Local finite steps for sidon-rectangle-coverage.md. -/
namespace P1109.SidonRectangleCoverage
open Finset

section RingIdentities
variable {R : Type*} [CommRing R]

def rect (x y z w : R) := (x+z)*(x+w)*(y+z)*(y+w)

def delta2 (f : R → R → R) (x x' y y' : R) :=
  f x y - f x' y - f x y' + f x' y'

/-- The full box difference of the four actual edge labels. -/
theorem rectangle_box (x x' y y' z z' w w' : R) :
    delta2 (fun a b => delta2 (rect a b) z z' w w') x x' y y' =
      2*(x-x')*(y-y')*(z-z')*(w-w') := by
  unfold delta2 rect
  ring

def delta3 (f : R → R → R → R) (x x' y y' z z' : R) :=
  delta2 (f x) y y' z z' - delta2 (f x') y y' z z'

theorem triangle_box (x x' y y' z z' : R) :
    delta3 (fun a b c => (a+b)*(b+c)*(c+a)) x x' y y' z z' =
      2*(x-x')*(y-y')*(z-z') := by
  unfold delta3 delta2
  ring

/-- Two consecutive three-edge products contain a full free triple. -/
theorem walk_box (l r x x' y y' z z' : R) :
    delta3 (fun a b c => (l+a)*(a+b)*(b+c)+(a+b)*(b+c)*(c+r))
        x x' y y' z z' = 2*(x-x')*(y-y')*(z-z') := by
  unfold delta3 delta2
  ring

theorem path_reconstruction (a b z c d : R) :
    (a-b)-(z-b)+(z-c)-(d-c) = a-d := by ring

/-- A missing slope gives injectivity without division in the ambient ring. -/
theorem slope_injective (V : Set R) (t : R)
    (h : ∀ a ∈ V, ∀ b ∈ V, ∀ c ∈ V, ∀ d ∈ V, c ≠ d → a-b ≠ t*(c-d)) :
    Function.Injective (fun x : V × V => (x.1 : R) + t*(x.2 : R)) := by
  intro u v huv
  change (u.1 : R) + t*(u.2 : R) = (v.1 : R) + t*(v.2 : R) at huv
  have he : (u.2 : R) = (v.2 : R) := by
    by_contra hn
    apply h _ v.1.property _ u.1.property _ u.2.property _ v.2.property hn
    linear_combination -huv
  rw [he] at huv
  exact Prod.ext (Subtype.ext (add_right_cancel huv)) (Subtype.ext he)

theorem slope_clear (a b c d t x y : R) (ht : (c-d)*t = a-b) :
    (c-d)*(x+(t+1)*y) = (c-d)*x+(a-b+c-d)*y := by
  linear_combination y*ht
end RingIdentities

/-- Local collision estimate after separating the heavy atoms. -/
theorem heavy_collision {ι : Type*} (s : Finset ι) (f : ι → ℝ)
    (lo hi budget : ℝ) (hf : ∀ i ∈ s, 0 ≤ f i)
    (hl : 0 ≤ lo) (hu : 0 ≤ hi) (hm : ∀ i ∈ s, f i ≤ hi)
    (hmass : ∑ i ∈ s, f i ≤ 1)
    (hb : ∑ i ∈ s, (if lo < f i then f i else 0) ≤ budget) :
    ∑ i ∈ s, (f i)^2 ≤ lo + hi*budget := by
  have ht : ∀ i ∈ s, (f i)^2 ≤ lo*f i + hi*(if lo < f i then f i else 0) := by
    intro i hi'
    split
    · nlinarith [mul_nonneg hl (hf i hi'),
        mul_le_mul_of_nonneg_right (hm i hi') (hf i hi')]
    · nlinarith [hf i hi']
  apply (sum_le_sum ht).trans
  rw [sum_add_distrib, ← mul_sum, ← mul_sum]
  nlinarith [mul_le_mul_of_nonneg_left hmass hl, mul_le_mul_of_nonneg_left hb hu]

/-- Cubing the joint estimate cancels the scale of the two bins. -/
theorem bin_interpolation (x s a b : ℝ) (hx : 0 ≤ x) (hs : 0 < s)
    (hm : x*s ≤ a) (hc : x ≤ b*s^2) : x^3 ≤ a^2*b := by
  have ha := mul_nonneg hx hs.le
  have hsq : (x*s)^2 ≤ a^2 := by nlinarith
  apply le_of_mul_le_mul_right _ (pow_pos hs 2)
  calc
    x^3*s^2 = (x*s)^2*x := by ring
    _ ≤ a^2*(b*s^2) := mul_le_mul hsq hc hx (sq_nonneg _)
    _ = a^2*b*s^2 := by ring

theorem numerical_margins :
    (340:ℕ)+2 < 350 ∧
    (1/350-1/10000 : ℝ)/3-16/3000000-2/100000 > 16/18500 ∧
    (1/350-2/10000 : ℝ)/6-12/3000000-2/100000 > 8/19200 ∧
    (63998:ℝ)*(1/18500-1/50000) > 2.17 ∧
    (64000:ℝ)*(1/19200-1/50000) > 2.05 ∧
    (7:ℝ)/400000 < 1/50000 ∧
    (1:ℝ)/100000 < 1/10000 := by norm_num

/-- Powers of two must be retained before bounding odd-prime terms. -/
theorem mod_four (x z : ℕ) (hx : ¬ 4 ∣ x+x) (hz : ¬ 4 ∣ z+z)
    (hs : ¬ 4 ∣ x+z) : (x+z)%4 = 2 ∧ x%4 = z%4 ∧ 4 ∣ z-x := by
  omega

/-- The deletion charge covers the two overlapping four-element supports. -/
theorem cover_drop (cover remaining d : ℕ)
    (h : 7*d < cover) (hc : cover ≤ remaining + 7) (hd : 1 ≤ d) :
    7*(d-1) < remaining := by omega

theorem unused_vertices (m j r h : ℕ) (hj : j ≤ h) (hr : r ≤ j)
    (hm : 100*(11*h+1) ≤ m) :
    100*(7*(j-r)+1+4*(r+h)) ≤ m := by omega

theorem free_slots (m j r : ℕ) (hr : r ≤ j) (hm : 7*j ≤ m) :
    m - 7*(j-r) - 4*r = m - 7*j + 3*r := by omega

/-- Rank from a basis whose product contains all surviving prime marks. -/
theorem support_charge (L r w : ℝ)
    (h : w - 2*L ≤ (4*r+3)*L) (hw : 10*L ≤ w) :
    w ≤ 8*r*L := by nlinarith

theorem prime_cutoff : (2.04:ℝ)*0.99 > 2 ∧ (2.05:ℝ) > 2.04 := by norm_num

#print axioms mod_four
#print axioms cover_drop
#print axioms unused_vertices
#print axioms free_slots
#print axioms support_charge
#print axioms prime_cutoff
#print axioms rectangle_box
#print axioms triangle_box
#print axioms walk_box
#print axioms path_reconstruction
#print axioms slope_injective
#print axioms slope_clear
#print axioms heavy_collision
#print axioms bin_interpolation
#print axioms numerical_margins
end P1109.SidonRectangleCoverage
