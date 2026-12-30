import Mathlib.Combinatorics.SimpleGraph.Extremal.Turan

/-! Heavy-line obstruction in the convex path selection.
Vertices are surviving paired occurrences in tangent order. A heavy
line label at each neighbor is unique after removing multiple labels.
The graph may be any subset of the forbidden ordered pairs. -/

namespace P1085Review
open SimpleGraph

variable {n : ℕ} {Label : Type*} (G : SimpleGraph (Fin n))
    (L R : Fin n → Option Label)
    (distinct : ∀ i c, L i = some c → R i ≠ some c)
    (blocked : ∀ i j, i < j → G.Adj i j → ∃ c, L i = some c ∧ R j = some c)

include distinct blocked in
theorem splice_triangle_free : G.CliqueFree 3 := by
  have step (i j k : Fin n) (hij : i < j) (hjk : j < k)
      (eij : G.Adj i j) (eik : G.Adj i k) (ejk : G.Adj j k) : False := by
    obtain ⟨c, li, rj⟩ := blocked i j hij eij
    obtain ⟨d, li', rk⟩ := blocked i k (lt_trans hij hjk) eik
    obtain ⟨e, lj, rk'⟩ := blocked j k hjk ejk
    have hcd : c = d := Option.some.inj (li.symm.trans li')
    have hde : d = e := Option.some.inj (rk.symm.trans rk')
    subst d
    subst e
    exact distinct j c lj rj
  intro s hs
  obtain ⟨a, b, c, ab, ac, bc, _⟩ := is3Clique_iff.mp hs
  rcases lt_or_gt_of_ne ab.ne with h | h
  · rcases lt_or_gt_of_ne bc.ne with h' | h'
    · exact step a b c h h' ab ac bc
    rcases lt_or_gt_of_ne ac.ne with k | k
    · exact step a c b k h' ac ab bc.symm
    · exact step c a b k h ac.symm bc.symm ab
  · rcases lt_or_gt_of_ne ac.ne with h' | h'
    · exact step b a c h h' ab.symm bc ac
    rcases lt_or_gt_of_ne bc.ne with k | k
    · exact step b c a k h' bc ab.symm ac.symm
    · exact step c b a k h bc.symm ac.symm ab.symm

include distinct blocked in
theorem splice_bad_pairs [DecidableRel G.Adj] :
    4 * G.edgeFinset.card ≤ n ^ 2 := by
  have cf : G.CliqueFree (2 + 1) := splice_triangle_free G L R distinct blocked
  have h := cf.card_edgeFinset_le
  rw [Fintype.card_fin] at h
  have upper := mul_turanNumber_le (n := n) (r := 2)
  omega

#print axioms splice_triangle_free
#print axioms splice_bad_pairs
end P1085Review
