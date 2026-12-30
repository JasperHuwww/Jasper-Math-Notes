import Mathlib.NumberTheory.LegendreSymbol.QuadraticReciprocity
import Mathlib.Tactic.Ring

/-!
Finite algebraic checks for sidon-quartic-obstruction.md.
In the prime-field result x,y are the reductions of input primes.
The resultant identity is valid over any commutative ring.
The asymptotic construction and large-factor estimates are separate.
-/
namespace P1109.SidonQuartic

variable {R : Type*} [CommRing R]

def quartic (a x : R) := x^4 - 4*a*x^2 + 2*a^2

theorem square_translate (a x : R) :
    quartic a x = (x^2-2*a)^2 - 2*a^2 := by
  unfold quartic
  ring

theorem parameter_form (a x : R) :
    quartic a x = 2*(a-x^2)^2 - x^4 := by
  unfold quartic
  ring

theorem difference (a x y : R) :
    quartic a x - quartic a y = (x^2-y^2)*(x^2+y^2-4*a) := by
  unfold quartic
  ring

theorem sum_norm (a x y : R) :
    quartic a x + quartic a y = (2*a-x^2-y^2)^2 - 2*(x*y)^2 := by
  unfold quartic
  ring

theorem nonsplit {p : ℕ} [Fact p.Prime] (hp : p % 8 = 3 ∨ p % 8 = 5)
    (a x y : ZMod p) (hx : x ≠ 0) (hy : y ≠ 0) :
    quartic a x + quartic a y ≠ 0 := by
  intro h
  rw [sum_norm, sub_eq_zero] at h
  have hs : IsSquare (2 : ZMod p) := by
    refine ⟨(2*a-x^2-y^2)/(x*y), ?_⟩
    rw [← sq, div_pow, h, mul_div_cancel_right₀ _ (pow_ne_zero 2 (mul_ne_zero hx hy))]
  have hh := (ZMod.exists_sq_eq_two_iff (p := p) (by omega)).mp hs
  omega

theorem common_root (z s t v w : R)
    (hv : (z-s)^2 = 2*v^2) (hw : (z-t)^2 = 2*w^2) :
    ((s-t)^2-2*(v+w)^2)*((s-t)^2-2*(v-w)^2) = 0 := by
  calc
    _ = ((s-t)^2 - 2*v^2 - 2*w^2)^2 - 4*(2*v^2)*(2*w^2) := by ring
    _ = 0 := by rw [← hv, ← hw]; ring

theorem common_difference (z s t v : R)
    (hv : (z-s)^2 = 2*v^2) (ht : t = 2*z) :
    (t-2*s)^2 = 8*v^2 := by
  rw [ht]
  calc
    _ = 4*(z-s)^2 := by ring
    _ = _ := by rw [hv]; ring

#print axioms square_translate
#print axioms parameter_form
#print axioms difference
#print axioms sum_norm
#print axioms nonsplit
#print axioms common_root
#print axioms common_difference
end P1109.SidonQuartic
