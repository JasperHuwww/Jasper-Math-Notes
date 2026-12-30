import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring

/-! Local algebra for the quartic example and the cyclic cancellation. -/
namespace Ramsey.QuarterWords

abbrev F := ZMod 2

theorem two (x : F) : x+x=0 := by
  calc
    _ = (2:F)*x := by ring
    _ = 0 := by rw [show (2:F)=0 by decide,zero_mul]

theorem term (xi yj xij yji gk gl gjk gjl gik gil gijk gijl gjik gjil : F) :
    (xij*gk+xi*gjk+gijk)*gl+(xij*gl+xi*gjl+gijl)*gk+
     gk*(yji*gl+yj*gil+gjil)+gl*(yji*gk+yj*gik+gjik)+
     (xi*gk+gik)*(yj*gl+gjl)+(xi*gl+gil)*(yj*gk+gjk)
    = (gijk+gjik)*gl+(gijl+gjil)*gk+gik*gjl+gil*gjk := by
  let z := xij*gk*gl+yji*gk*gl+xi*gjk*gl+xi*gjl*gk+
           yj*gil*gk+yj*gik*gl+xi*yj*gk*gl
  apply sub_eq_zero.mp
  calc
    _ = z+z := by dsimp [z]; ring
    _ = 0 := two z

theorem pairPartition (a b c d : F) :
    a*c+b*c+a*d+b*d=(a+b)*(c+d) := by ring

theorem quartic (x : F) : (x+x+x+x)+(x+x+x)=x := by
  simp only [two, zero_add]

theorem commutator (a b c : F) :
    (1+a+b)+(1+b+c)+(1+c+a)=1 := by
  calc
    _ = 1+((1:F)+1)+(a+a)+(b+b)+(c+c) := by ring
    _ = 1 := by rw [two,two,two,two]; simp

theorem cyclic (a b c : F) : (a+b)+(b+c)+(c+a)=0 := by
  calc
    _ = (a+a)+(b+b)+(c+c) := by ring
    _ = 0 := by rw [two a,two b,two c]; simp

theorem lowerBits (a b c d : F) :
    a+b+c+d+(a*b+a*c+a*d+b*c+b*d+c*d)+
    (a*b*c+a*b*d+a*c*d+b*c*d)+a*b*c*d =
    1+(1+a)*(1+b)*(1+c)*(1+d) := by
  have h : (1:F)+1=0 := two 1
  symm
  apply sub_eq_zero.mp
  calc
    _ = (1:F)+1 := by ring
    _ = 0 := h

#print axioms term
#print axioms pairPartition
#print axioms quartic
#print axioms commutator
#print axioms cyclic
#print axioms lowerBits
end Ramsey.QuarterWords
