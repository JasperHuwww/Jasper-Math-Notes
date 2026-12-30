import Mathlib.Algebra.Group.Basic
import Mathlib.Tactic.Abel

/-!
Only the finite obstruction in binary-pivot.md §4 and the identities
behind (12) are formalized. This file contains no counting theorem.
-/

namespace Ramsey.BinaryPivot

def equalDiagonals (a b c d : Bool) : Prop := a = d ∧ b = c

instance (a b c d : Bool) : Decidable (equalDiagonals a b c d) :=
  inferInstanceAs (Decidable (a = d ∧ b = c))

set_option maxHeartbeats 800000 in
theorem ternaryGrid :
    ∀ a b c d e f g h i : Bool,
      equalDiagonals a b d e ∨ equalDiagonals a c d f ∨ equalDiagonals b c e f ∨
      equalDiagonals a b g h ∨ equalDiagonals a c g i ∨ equalDiagonals b c h i ∨
      equalDiagonals d e g h ∨ equalDiagonals d f g i ∨ equalDiagonals e f h i := by
  decide

variable {G : Type} [AddCommGroup G]

/-- At the outer equality coordinates both additive sums vanish. -/
theorem outer (two : ∀ z : G, z + z = 0) (x u y v : G) (a : x = y) (d : u = v) :
    x + y = 0 ∧ v + u = 0 := by
  exact ⟨by rw [a, two], by rw [d, two]⟩

/-- At the first middle equality the other sum has a known shift. -/
theorem shift (x u y v : G)
    (b : u = y) (comp : v = x + u) :
    v + u = (x + y) + y := by
  rw [comp, b]

/-- At the second middle equality the two sums are copied letters. -/
theorem copies (two : ∀ z : G, z + z = 0) (x u y v : G)
    (c : x = v) (comp : x = u + y) :
    x + y = u ∧ v + u = y := by
  rw [← c, comp]
  constructor
  · rw [add_assoc, two, add_zero]
  · rw [add_comm u y, add_assoc, two, add_zero]

theorem background (two : ∀ z : G, z + z = 0) (x u y v : G)
    (comp : v = x + u + y) : v + u = x + y := by
  rw [comp, show x + u + y + u = x + y + (u + u) by abel, two, add_zero]

#print axioms ternaryGrid
#print axioms outer
#print axioms shift
#print axioms copies
#print axioms background

end Ramsey.BinaryPivot
