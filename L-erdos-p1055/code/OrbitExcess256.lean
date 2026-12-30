import OrbitExcess
import OrbitFiniteCost

/- Transfer the improved spacing certificate to the unrestricted node. -/
namespace OrbitChain.Spacing.FiniteCost

variable {K : ℕ}

/-- The node restricted to at most 255 extra binary logarithm units in D. -/
def BoundedCover : Prop :=
  ∀ K : ℕ, 1 ≤ K → ∃ N : ℕ, ∀ m ≥ N, ∀ s b D A : ℕ, 2 ≤ s →
    m ≤ 4*K*s → D < 2^(s+256) → ¬ Uncovered (2^m) (2^m) s b D A

theorem bounded_of_growth (hk : 1 ≤ K)
    (hg : Balance.Growth (4*K) (4*K*60408+1)) :
    ∃ N : ℕ, ∀ m ≥ N, ∀ s b D A : ℕ, 2 ≤ s → m ≤ 4*K*s → D < 2^(s+256) →
      ¬ Uncovered (2^m) (2^m) s b D A := by
  obtain ⟨N,hN⟩ := hg
  refine ⟨4*K*(N+60408)+2,?_⟩
  intro m hm s b D A _ hms hD h
  obtain ⟨l,n,_,hl,hp,hn⟩ := miss_ladder (by omega) hD h
  have hh := hms.trans (Nat.mul_le_mul_left (4*K) hl)
  have hl' : N ≤ l := by
    by_contra! hlt
    have := Nat.mul_le_mul_left (4*K) (by omega : l+60408 ≤ N+60408)
    omega
  have h1 := Nat.mul_le_mul_left (2^l) (hN l hl' n hp)
  rw [← pow_add] at h1
  have ht := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp (h1.trans_lt hn)
  have he := congrArg (· * l) (show 2*(4*K)-1+1=2*(4*K) by omega)
  nlinarith

theorem bounded_iff_pure : BoundedCover ↔
    ∀ k : ℕ, 4 ≤ k → ∀ C : ℕ, Balance.Growth k C := by
  constructor
  · intro h
    apply Spacing.bounded_iff_pure.mp
    intro K hk
    obtain ⟨N,hN⟩ := h K hk
    refine ⟨N,?_⟩
    intro m hm s b D A hs hms hD
    exact hN m hm s b D A hs hms
      (hD.trans_le (Nat.pow_le_pow_right (by decide) (by omega)))
  · intro hg K hk
    exact bounded_of_growth hk (hg _ (by omega) _)

def LargeExcess : Prop :=
  ∀ K : ℕ, 1 ≤ K → ∃ N : ℕ, ∀ m ≥ N, ∀ s b D A : ℕ, 2 ≤ s →
    m ≤ 4*K*s → 2*s+256 < m → 2^s ∣ D → Nat.gcd D A = 1 → 2^(s+256) ≤ D →
      ¬ Uncovered (2^m) (2^m) s b D A

set_option maxRecDepth 4096 in
theorem cover_iff_two : OrbitCover ↔
    (∀ k : ℕ, 4 ≤ k → ∀ C : ℕ, Balance.Growth k C) ∧ LargeExcess := by
  rw [← bounded_iff_pure,orbit_cover_iff_exclusion]
  constructor
  · intro h
    constructor
    · intro K hk
      obtain ⟨N,hN⟩ := h K hk
      exact ⟨N,fun m hm s b D A hs hms _ hh =>
        hN m hm s b hs hms ((miss_iff_chain).mp ⟨D,A,hh⟩)⟩
    · intro K hk
      obtain ⟨N,hN⟩ := h K hk
      exact ⟨N,fun m hm s b D A hs hms _ _ _ _ hh =>
        hN m hm s b hs hms ((miss_iff_chain).mp ⟨D,A,hh⟩)⟩
  · rintro ⟨h1,h2⟩ K hk
    obtain ⟨N,hN⟩ := h1 K hk
    obtain ⟨M,hM⟩ := h2 K hk
    refine ⟨max N M,?_⟩
    intro m hm s b hs hms h
    obtain ⟨D,A,hdiv,hcop,hh⟩ := reduced h
    rcases lt_or_ge D (2^(s+256)) with hd|hd
    · exact hN m (by omega) s b D A hs hms hd hh
    · have hsize := (Nat.mul_le_mul_left (2^s) hd).trans_lt hh.2.1
      rw [← pow_add] at hsize
      have := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp hsize
      exact hM m (by omega) s b D A hs hms (by omega) hdiv hcop hd hh

#print axioms bounded_of_growth
#print axioms bounded_iff_pure
#print axioms cover_iff_two

end OrbitChain.Spacing.FiniteCost
