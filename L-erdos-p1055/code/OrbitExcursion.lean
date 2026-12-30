import OrbitPhases

/- Cost bounds from a finite check on strictly positive prefixes.
   The numerical prefix check itself is external to this module. -/
namespace OrbitChain.Excursion

variable {n h b s m H : ℕ}

/-- The last minimum, with strict inequalities also when there are ties. -/
theorem last_low (P : ℕ → ℤ) (n : ℕ) :
    ∃ i ≤ n, P i ≤ P 0 ∧ ∀ j, i < j → j ≤ n → P i < P j := by
  induction n with
  | zero => exact ⟨0,le_rfl,le_rfl,by omega⟩
  | succ n ih =>
    obtain ⟨i,hi,h0,hj⟩ := ih
    rcases le_or_gt (P (n+1)) (P i) with h|h
    · exact ⟨n+1,le_rfl,h.trans h0,by omega⟩
    refine ⟨i,by omega,h0,?_⟩
    intro j h1 h2
    rcases eq_or_lt_of_le h2 with rfl|hlt
    · exact h
    · exact hj j h1 (by omega)

/-- On any suffix where each nonempty prefix has positive score,
    the total score has a uniform upper bound. -/
def PrefixBound (P : ℕ → ℤ) (n H : ℕ) : Prop :=
  ∀ i ≤ n, (∀ j, i < j → j ≤ n → P i < P j) → P n ≤ P i + H

theorem total {P : ℕ → ℤ} (hcheck : PrefixBound P n H) : P n ≤ P 0 + H := by
  obtain ⟨i,hi,h0,hj⟩ := last_low P n
  have := hcheck i hi hj
  omega

def gaps (l : ℕ → ℕ) (h : ℕ) : ℕ := ∑ i ∈ Finset.range h, l i

def score (l : ℕ → ℕ) (h : ℕ) : ℤ := 4 * (gaps l h : ℤ) - 5 * (h : ℤ)

theorem score_step (l : ℕ → ℕ) (i : ℕ) :
    score l (i+1) = score l i + 4*(l i : ℤ) - 5 := by
  unfold score gaps
  rw [Finset.sum_range_succ]
  omega

theorem gap_bound {l : ℕ → ℕ} (hcheck : PrefixBound (score l) h H) :
    4 * gaps l h ≤ 5*h + H := by
  have hx := total hcheck
  have hz : score l 0 = 0 := by simp [score,gaps]
  rw [hz] at hx
  unfold score at hx
  omega

/-- h blocks each start with 32 and contain l i twos.
    Up to 142 other letters cost at least one bit.
    Each of the remaining letters costs at least three. -/
theorem cost {l : ℕ → ℕ} {a e : ℕ}
    (hcheck : PrefixBound (score l) h H) (he : e ≤ 142)
    (hlen : s = a + e + h + gaps l h)
    (hcost : 3*a + e + 5*h + gaps l h ≤ b) :
    25*s ≤ 9*b + 4*H + 2272 := by
  have := gap_bound hcheck
  omega

theorem threshold {l : ℕ → ℕ} {a e : ℕ}
    (hcheck : PrefixBound (score l) h H) (he : e ≤ 142)
    (hlen : s = a + e + h + gaps l h)
    (hcost : 3*a + e + 5*h + gaps l h ≤ b)
    (hsize : 2^s*2^b < (2:ℕ)^m) : 34*s < 9*m + 4*H + 2272 := by
  have h := cost hcheck he hlen hcost
  rw [← pow_add] at hsize
  have := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp hsize
  omega

theorem density {l : ℕ → ℕ} {a e d : ℕ}
    (hcheck : PrefixBound (score l) h H) (he : e ≤ 142)
    (hlen : s = a + e + h + gaps l h)
    (hd : d ≤ e + gaps l h) :
    9*d + 5*a ≤ 5*s + H + 568 := by
  have := gap_bound hcheck
  omega

/-- All short sections have the same accounting regardless of their length.
    For a section containing a long run, use the bound for letters outside
    that run. This union of alternatives is an input to the bookkeeping. -/
def Section (s b d g : ℕ) : Prop :=
  (g = 0 ∧ 25*s ≤ 9*b + 3076 ∧ 9*d ≤ 5*s + 769) ∨
  (s ≤ g + 534 ∧ d ≤ s ∧ s ≤ b)

theorem section_loss {d g : ℕ} (h : Section s b d g) :
    25*s ≤ 9*b + 16*g + 8544 ∧ 9*d ≤ 5*s + 4*g + 2136 := by
  unfold Section at h
  omega

theorem piecewise {n : ℕ} {len bits two run : ℕ → ℕ}
    (hp : ∀ i < n, Section (len i) (bits i) (two i) (run i)) :
    25 * (∑ i ∈ Finset.range n, len i) ≤ 9 * (∑ i ∈ Finset.range n, bits i) +
      16 * (∑ i ∈ Finset.range n, run i) + 8544*n ∧
    9 * (∑ i ∈ Finset.range n, two i) ≤ 5 * (∑ i ∈ Finset.range n, len i) +
      4 * (∑ i ∈ Finset.range n, run i) + 2136*n := by
  induction n with
  | zero => simp
  | succ n ih =>
    have := section_loss (hp n (by omega))
    have h := ih (fun i hi => hp i (by omega))
    simp only [Finset.sum_range_succ]
    omega

#print axioms density
#print axioms section_loss
#print axioms piecewise
#print axioms last_low
#print axioms total
#print axioms score_step
#print axioms gap_bound
#print axioms cost
#print axioms threshold
end OrbitChain.Excursion
