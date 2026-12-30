import Mathlib.Algebra.Group.Basic
import Mathlib.Tactic.Abel

/-! Bilinear phase identities in zeroed-middles and middle-updates. -/
namespace Ramsey.ZeroedMiddles

variable {V E : Type} [AddCommGroup V] [AddCommGroup E]
variable (M : V → V → E)
    (left : ∀ a b c, M (a + b) c = M a c + M b c)
    (right : ∀ a b c, M a (b + c) = M a b + M a c)

include left right in
theorem commute (p j k : V) :
    M j p + M (p+j) k = M p k + M j (p+k) := by
  rw [left, right]
  abel

include left right in
theorem zeroed (two : ∀ z : E, z + z = 0) (x y u v s p j k : V)
    (hv : v = x + u + y + j + k) (hs : s = u + y + j) (hp : p = x+y) :
    M x y + M u v + M (u+j) (y+j) + M (x+k) (v+k) =
      M x x + M y y + M u u + M v v + M s s + M p p +
      M j p + M p k + M j k + M j j + M k k := by
  subst v s p
  have twice : ∀ z : E, (2:ℤ) • z = 0 := fun z => by rw [two_zsmul, two]
  have thrice : ∀ z : E, (3:ℤ) • z = z := fun z => by
    rw [show (3:ℤ) = 2+1 from rfl, add_zsmul, twice, one_zsmul, zero_add]
  have four : ∀ z : E, (4:ℤ) • z = 0 := fun z => by
    rw [show (4:ℤ) = 2+2 from rfl, add_zsmul, twice, zero_add]
  simp only [left, right]
  abel_nf
  simp only [twice, thrice, four, zero_add, add_zero]

/- The two sides of quadratic-return (5), using z = x + y + j. -/
include left right in
theorem sides (two : ∀ a : E, a+a=0) (x y u v s z j k : V)
    (hv : v = x + u + y + j + k) (hs : s = u + y + j) (hz : z = x+y+j) :
    M (u+j) (y+j) + M (x+k) (v+k) =
      (M x y + M x x + M y y + M j j + M z j) +
      (M u v + M u u + M v v + M k k + M z k) + M z z + M s s := by
  subst v s z
  have twice : ∀ a : E, (2:ℤ) • a = 0 := fun a => by rw [two_zsmul, two]
  have thrice : ∀ a : E, (3:ℤ) • a = a := fun a => by
    rw [show (3:ℤ) = 2+1 from rfl, add_zsmul, twice, one_zsmul, zero_add]
  have four : ∀ a : E, (4:ℤ) • a = 0 := fun a => by
    rw [show (4:ℤ) = 2+2 from rfl, add_zsmul, twice, zero_add]
  have five : ∀ a : E, (5:ℤ) • a = a := fun a => by
    rw [show (5:ℤ) = 4+1 from rfl, add_zsmul, four, one_zsmul, zero_add]
  simp only [left, right]
  abel_nf
  simp only [twice, thrice, four, five, zero_add, add_zero]

#print axioms sides
#print axioms commute
#print axioms zeroed

end Ramsey.ZeroedMiddles
