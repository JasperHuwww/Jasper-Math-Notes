import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

/-! Local arithmetic checks for the maximum-count proof and the binary arrays.
    The ordering, sampling and Ramsey arguments are mathematical inputs. -/
namespace RamseyMaximum

/-- Two priority orders, with their savings scaled by 15. -/
theorem fringe (p b₁ b₂ r₀ r₁ saving : ℤ)
    (h₁ : 0 ≤ b₁) (hr : 0 ≤ r₁)
    (hp : r₀+r₁ ≤ p) (hdeg : 2*r₀+r₁ ≤ 2*b₁+b₂)
    (first : 2*p ≤ saving)
    (last : 5*(2*b₁+b₂)-5*r₀+2*(p-r₀-r₁) ≤ saving) :
    p + b₁ + b₂ ≤ saving := by linarith

/-- Scalar form of the pruning estimate for sqrt(k) at least 100. -/
theorem capacity (p b q Q : ℝ)
    (hp : 0 ≤ p) (hb : 0 ≤ b)
    (shortfall : Q-q ≤ (1+b)/25 + p/250) :
    2*Q/3+(p+b)/30+2*max (q-Q) 0/3 ≤ 2*q/3+(p+b)/15+1 := by
  rcases le_total (q-Q) 0 with h|h
  · rw [max_eq_right h]
    linarith
  · rw [max_eq_left h]
    linarith

/-- Degree demand on outside points during one closure stage. -/
theorem growth (s d outside total : ℕ)
    (hs : 2*s ≤ d) (hd : d ≤ total) (hout : total ≤ s+outside) :
    d ≤ 2*outside := by omega

/-- In a binary cube, retaining b points of a second coset in each part
    gives q^2 + 3 b^2 triples. -/
theorem binarySpan (q b : ℝ) : (3*(q+b))^2 ≤ 12*(q^2+3*b^2) := by
  nlinarith [sq_nonneg (q-3*b)]

/-- The ceiling used to select the second coset, when at least one
    additional point is needed. -/
theorem rounding (q b h : ℤ) 
    (hm : q^2+3*(b-1)^2 < h) : (3*(q+b)-3)^2 ≤ 12*h := by
  nlinarith [sq_nonneg (q-3*(b-1))]

/-- Equal wildcard index sums give equal sums of formal shifts. -/
theorem shift {G : Type} [AddCommGroup G]
    (u v u' v' : ℕ) (a b g g' : G) (eq : u+v=u'+v') :
    (a+u • (g-g')) + (b+v • (g-g')) =
    (a+u' • (g-g')) + (b+v' • (g-g')) := by
  rw [add_add_add_comm a _ b, add_add_add_comm a (u' • (g-g')) b,
    ← add_nsmul, ← add_nsmul, eq]

#print axioms fringe
#print axioms capacity
#print axioms growth
#print axioms binarySpan
#print axioms rounding
#print axioms shift
end RamseyMaximum
