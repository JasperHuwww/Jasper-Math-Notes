import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Fin

/-!
The two fixed labels of upper-eight-eleven.md, §4 give two quadratic
congruences for the remaining prime product. The common integer may be
negative, so supply its residues as natural numbers separately. This
file verifies the cardinality bound for products satisfying them.
-/
namespace P1109.ThreePrime

private theorem roots_ordered {p x y : ℕ} (hp : p.Prime) (hy : ¬ p ∣ 2*y) (le : y ≤ x)
    (hs : y^2 ≡ x^2 [MOD p^2]) : x ≡ y [MOD p^2] ∨ x+y ≡ 0 [MOD p^2] := by
  have hd := (Nat.modEq_iff_dvd' (Nat.pow_le_pow_left le 2)).mp hs
  rw [Nat.sq_sub_sq] at hd
  by_cases h : p ∣ x+y
  · have hn : ¬ p ∣ x-y := by
      intro h'
      apply hy
      rw [show 2*y = x+y-(x-y) by omega]
      exact Nat.dvd_sub h h'
    exact Or.inr (Nat.modEq_zero_iff_dvd.mpr
      ((hp.coprime_pow_of_not_dvd hn).symm.dvd_of_dvd_mul_right hd))
  · exact Or.inl ((Nat.modEq_iff_dvd' le).mpr
      ((hp.coprime_pow_of_not_dvd h).symm.dvd_of_dvd_mul_left hd)).symm

theorem two_roots {p x y : ℕ} (hp : p.Prime) (hx : ¬ p ∣ 2*x) (hy : ¬ p ∣ 2*y)
    (hs : x^2 ≡ y^2 [MOD p^2]) : x ≡ y [MOD p^2] ∨ x+y ≡ 0 [MOD p^2] := by
  rcases Nat.le_total y x with h | h
  · exact roots_ordered hp hy h hs.symm
  · rcases roots_ordered hp hx h hs with hxy | hxy
    · exact Or.inl hxy.symm
    · rw [Nat.add_comm]
      exact Or.inr hxy

private theorem same_sign {p a r x y z : ℕ} (hp : p.Prime) (hc : (p^2).Coprime a)
    (hx : ¬ p ∣ 2*x) (hy : ¬ p ∣ 2*y) (hz : ¬ p ∣ 2*z)
    (ex : a*x^2 ≡ r [MOD p^2]) (ey : a*y^2 ≡ r [MOD p^2]) (ez : a*z^2 ≡ r [MOD p^2])
    (hs : decide (x ≡ z [MOD p^2]) = decide (y ≡ z [MOD p^2])) :
    x ≡ y [MOD p^2] := by
  have he : x ≡ z [MOD p^2] ↔ y ≡ z [MOD p^2] := by simpa using hs
  by_cases h : x ≡ z [MOD p^2]
  · exact h.trans (he.mp h).symm
  · have hx' := (two_roots hp hx hz
      (Nat.ModEq.cancel_left_of_coprime hc (ex.trans ez.symm))).resolve_left h
    have hy' := (two_roots hp hy hz
      (Nat.ModEq.cancel_left_of_coprime hc (ey.trans ez.symm))).resolve_left (mt he.mpr h)
    exact Nat.ModEq.add_right_cancel' z (hx'.trans hy'.symm)

theorem completion_products {p q a b r s : ℕ} (S : Finset ℕ)
    (hp : p.Prime) (hq : q.Prime) (hpq : p.Coprime q)
    (ha : (p^2).Coprime a) (hb : (q^2).Coprime b)
    (hsmall : ∀ x ∈ S, x < 16*(p^2*q^2))
    (hup : ∀ x ∈ S, ¬ p ∣ 2*x) (huq : ∀ x ∈ S, ¬ q ∣ 2*x)
    (hep : ∀ x ∈ S, a*x^2 ≡ r [MOD p^2]) (heq : ∀ x ∈ S, b*x^2 ≡ s [MOD q^2]) :
    S.card ≤ 64 := by
  rcases S.eq_empty_or_nonempty with h | ⟨z, hz⟩
  · simp [h]
  have hpos : 0 < p^2*q^2 := Nat.mul_pos (Nat.pow_pos hp.pos) (Nat.pow_pos hq.pos)
  let code : ↥S → Fin 16 × Bool × Bool := fun x =>
    (⟨x.val/(p^2*q^2), (Nat.div_lt_iff_lt_mul hpos).mpr (hsmall x x.property)⟩,
      decide (x.val ≡ z [MOD p^2]), decide (x.val ≡ z [MOD q^2]))
  have hi : Function.Injective code := by
    rintro ⟨x,hx⟩ ⟨y,hy⟩ h
    apply Subtype.ext
    refine Nat.ext_div_modEq (n := p^2*q^2) (congrArg (fun t => t.1.val) h) ?_
    apply (Nat.modEq_and_modEq_iff_modEq_mul (hpq.pow 2 2)).mp
    exact ⟨same_sign hp ha (hup x hx) (hup y hy) (hup z hz)
        (hep x hx) (hep y hy) (hep z hz) (congrArg (fun t => t.2.1) h),
      same_sign hq hb (huq x hx) (huq y hy) (huq z hz)
        (heq x hx) (heq y hy) (heq z hz) (congrArg (fun t => t.2.2) h)⟩
  simpa using Fintype.card_le_of_injective code hi

#print axioms two_roots
#print axioms completion_products
end P1109.ThreePrime
