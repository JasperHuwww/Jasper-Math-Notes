import Mathlib.Tactic.Linarith

/-! Local algebraic steps of the additive-array proof.
    No assertion here about Hales-Jewett, probability or the existence of an array. -/
namespace RamseyArray

/-- Labels are read either from the initial row or the initial column.
    The two required instances of the array identity are explicit. -/
theorem cancelLabels {R X Y : Type} (P : R → X → Y) (r s : R) (a b : X)
    (inj : ∀ x, Function.Injective (fun i => P i x))
    (c d u v : Y) (hc : c = P r a) (hd : d = P s a)
    (hu : u = P r b) (hv : v = P s b) :
    u = v ↔ c = d := by
  subst c d u v
  constructor
  · intro h
    rw [inj b h]
  · intro h
    rw [inj a h]

/-- At the first return, the label of the shift need not be the identity.
    Its representative in the closed set suffices. -/
theorem wrap {V Y : Type} [AddCommMonoid V] (label : V → Y)
    (x y z d w h r : V)
    (lower : label (x + y + (d + r)) = label (z + (d + r)))
    (shift : label (d + (z + r)) = label (w + (z + r)))
    (closed : label (z + w + r) = label (h + r)) :
    label (x + y + (d + r)) = label (h + r) := by
  rw [lower, add_left_comm z d r, shift, add_left_comm w z r, ← add_assoc, closed]

/-- The two prefix estimates, allowing equality with 2s-1. -/
theorem prefixSize (a b r : ℤ) (ha : 1 ≤ a) :
    (2*b-1)*a ≤ 2*(b*a)-1 ∧ 2*b*a+(2*r-1) = 2*(b*a+r)-1 := by
  constructor <;> linarith

/-- For at least ten cells the off-diagonal pairs fit on the ordinary indices. -/
theorem ordinary (k q b : ℕ) (hk : k ≥ 10) (hq : q = (k+6)/4) (hb : b = k/2) :
    q ≤ b ∧ 2*q ≤ b+3 ∧ 2*b ≤ q*(q-1) ∧ k-2*b ≤ 1 := by
  have h : q ≥ 4 := by omega
  have e : b ≤ 2*q-2 := by omega
  have f : 2*b ≤ 4*(q-1) := by omega
  exact ⟨by omega, by omega, f.trans (Nat.mul_le_mul_right _ h), by omega⟩

/-- Two bounds on restoring omitted vertices and on recovering the link. -/
theorem transfer (a k t : ℤ) (hk : 4 ≤ k) :
    k+3+(a-3)*k+t-2 = (a-2)*k+t+1 ∧ (a-2)*k+3 < (a-1)*k+1 := by
  constructor <;> linarith

end RamseyArray
#print axioms RamseyArray.cancelLabels
#print axioms RamseyArray.wrap
#print axioms RamseyArray.prefixSize
#print axioms RamseyArray.ordinary
#print axioms RamseyArray.transfer
