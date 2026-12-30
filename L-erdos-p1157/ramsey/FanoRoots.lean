import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

/-! Arithmetic consequences of the incidence and injection lemmas in fano-roots.
No formal proof of the existence of the configurations or of removal is assumed
to follow from these reductions. -/
namespace Ramsey.FanoRoots

theorem mates (p f h n d l b : ℝ)
    (heq : 72*p = n+48*f-d)
    (hbad : b = 3*f-14*h)
    (hmate : d = l + 24*(p-b)) :
    96*p+336*h+l = n+120*f := by
  linarith

theorem leaf (p r m u v w z : ℝ)
    (vertices : m = 12*p+u+v+w+z)
    (squares : 12*p-4*r = v+2*w+3*z)
    (tails : 2*(v+w) ≤ 2*(3*u+v))
    (arcs : 2*w ≤ 3*u+2*v) :
    312*p-44*r ≤ 15*m+18*z := by
  linarith

theorem marked (a b c d a' b' c' d' m f r z t : ℝ)
    (leafEstimate : 312*(a+b+c+d)-44*r ≤ 15*m+18*z)
    (incidents : 3*z ≤ 3*t+6*a+2*b)
    (ha : a ≤ a') (hb : b ≤ b')
    (hit : a'+b'+c'+d' ≤ a+b+c+d+3*f) :
    12*(23*a'+25*b'+26*(c'+d')) ≤ 15*m+18*t+936*f+44*r := by
  linarith

theorem threshold (p n f t e : ℝ)
    (comparison : 12*(26*p) ≤ 15*(n/6)+18*t+936*f)
    (pasches : 24*p ≥ (5/26)*n+e) :
    13*e ≤ 18*t+936*f := by
  linarith

theorem equalityProfile (p m u v w : ℝ)
    (vertices : m = 12*p+u+v+w)
    (squares : 12*p = v+2*w)
    (tails : 2*(v+w) ≤ 2*(3*u+v))
    (arcs : 2*w ≤ 3*u+2*v)
    (sat : 312*p = 15*m) :
    26*u = 2*m ∧ 26*v = 3*m ∧ 26*w = 6*m := by
  constructor
  · linarith
  constructor <;> linarith

#print axioms mates
#print axioms leaf
#print axioms marked
#print axioms threshold
#print axioms equalityProfile
end Ramsey.FanoRoots

