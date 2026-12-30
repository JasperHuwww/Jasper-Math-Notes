import OrbitJumpExponent
import OrbitArtinRate
import OrbitReturnWindow

/- Consequences of the public Artin statement as an explicit input. -/
namespace OrbitChain.Contact.SingleJump
open OrbitChain.Spacing.Density

theorem projected_square_of_source (h : Artin.Source) :
    ∃ N : ℕ, ∀ l ≥ N, ∀ a c Y z : ℕ, 1 ≤ z → l ≤ a → l ≤ c → l+1 ≤ Y →
    Projects Y a c z → l^2 ≤ 16*z*(Nat.log 2 (l+1)+1)^2 :=
  projected_square (Artin.rate_of_source h)

theorem miss_square_of_source (h : Artin.Source) :
    ∃ N : ℕ, ∀ {a c l L m z b : ℕ}, N ≤ l → l ≤ a → l ≤ c → 1 ≤ z →
    Uncovered L (2^m) (c+1+a) b (scale a c z) (center a c z-1) →
    l^2 ≤ 16*z*(Nat.log 2 (l+1)+1)^2 ∧ z < m :=
  miss_square (Artin.rate_of_source h)

theorem short_side_of_source (h : Artin.Source) (K : ℕ) :
    ∃ N : ℕ, ∀ {a c L m z b : ℕ}, N ≤ m → 1 ≤ z →
    Uncovered L (2^m) (c+1+a) b (scale a c z) (center a c z-1) →
    K * min a c < m :=
  short_side (Artin.rate_of_source h) K

theorem no_variable_jump_of_source (h : Artin.Source) :
    ∃ N : ℕ, ∀ l ≥ N, ∀ z : ℕ, 1 ≤ z → ¬ Example l z :=
  no_variable_jump (Artin.rate_of_source h)

theorem full_of_rate (hr : Rate (13/7)) : Unbounded := by
  intro n
  obtain ⟨N,hN⟩ := no_variable_jump hr
  obtain ⟨p,hp,hn,ho⟩ := balanced_iff.mp
    (fun z hz => ⟨N,fun l hl => hN l hl z hz⟩) (n+2)
  exact ⟨p,hp,by omega,(sweep_iff_order hp (by omega)).mpr ho⟩

theorem returns_of_source (h : Artin.Source) {Y : ℕ → ℕ}
    (hy : OrbitChain.Spacing.ReturnWindow.Cofinal Y) :
    OrbitChain.Spacing.ReturnWindow.FullGrowth Y :=
  OrbitChain.Spacing.ReturnWindow.sufficient (full_of_rate (Artin.rate_of_source h)) hy

#print axioms projected_square_of_source
#print axioms miss_square_of_source
#print axioms short_side_of_source
#print axioms no_variable_jump_of_source
#print axioms full_of_rate
#print axioms returns_of_source

end OrbitChain.Contact.SingleJump
