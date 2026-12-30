import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Scalar limiting checks for odd-cliques §§4–5.
The graph selection, partial Latin paths, and passage to the limit are hand proofs. -/
namespace Ramsey.OddCliques

theorem trimming :
    (59:ℝ)/80*(1-(43/50)^2) + 3/4*(43/50)^2 < 239/320 := by norm_num

theorem highDegree (d : ℝ) (cost : 59/80 ≤ d+(1-d)/4) :
    13/20 ≤ d := by linarith

theorem fourAnchors (s : ℝ) (weight : 4*(59/80) ≤ 3*s+5/2*(1-s)) :
    9/10 ≤ s := by linarith

theorem threeAnchors (s : ℝ) (count : 3*(13/20) ≤ 2*s+(1-s)) :
    19/20 ≤ s := by linarith

theorem fourClass (u l r : ℝ) (hu : 43/50 ≤ u)
    (hl : 9/10 ≤ 4*l) (hr : 59/80 ≤ 1-l-3*r/4) :
    1/2+1/1200 < u*(1-l-3*r) ∧
    7/2000 ≤ u*l-(1-u)-u*r := by
  have hh : 5/8 ≤ 1-l-3*r := by linarith
  have h1 : 0 ≤ u := by linarith
  have h2 : r ≤ 1/20 := by linarith
  constructor
  · nlinarith [mul_nonneg h1 (sub_nonneg.mpr hh)]
  · nlinarith [mul_nonneg h1 (sub_nonneg.mpr h2),
      mul_nonneg h1 (show 0 ≤ l-9/40 by linarith)]

theorem threeClass (u l r : ℝ) (hu : 43/50 ≤ u)
    (hl : 19/20 ≤ 3*l) (hr : 13/20 ≤ 1-l-r) :
    301/600 ≤ u*(1-l-3*r) ∧ 1/2+1/1200 < u*(1-l-3*r) ∧
    3/100 < u*l*(1-1/4)-(1-u)-u*r := by
  have hh : 7/12 ≤ 1-l-3*r := by linarith
  have h1 : 0 ≤ u := by linarith
  have h2 : r ≤ 1/30 := by linarith
  have h3 : 301/600 ≤ u*(1-l-3*r) := by
    nlinarith [mul_nonneg h1 (sub_nonneg.mpr hh)]
  refine ⟨h3, by linarith, ?_⟩
  nlinarith [mul_nonneg h1 (sub_nonneg.mpr h2),
    mul_nonneg h1 (show 0 ≤ l-19/60 by linarith)]

#print axioms trimming
#print axioms highDegree
#print axioms fourAnchors
#print axioms threeAnchors
#print axioms fourClass
#print axioms threeClass
end Ramsey.OddCliques
