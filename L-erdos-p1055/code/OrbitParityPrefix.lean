import OrbitParityRules

namespace OrbitChain.Spacing.ReturnCost.Duration.Parity
variable {i j k n : ℕ} {L X : ℕ → ℕ} {E : ℕ → ℕ → ℕ}
variable {v y s e : ℕ}

/-- The extra four vertices allow two trimmed edges and the
    two additional positions of the descent reduction. -/
def cutoff (W : ℕ) := T (W+3)+4

theorem shortMarked {w : ℕ} (h : Up v y s e) (hv : 29 < v)
    (hw : Nat.log 2 ((v+1)/2*e) ≤ w) (hl : w ≤ 771) : s+1 ≤ T w := by
  obtain ⟨n,L,x,E,hr,h0,he',hx,hlen,hk⟩ := pack h
  have h2 := (basic h).2.2.1.eq_two_or_odd
  let a := (v+1)/2
  have ha : 2 ≤ a := by unfold a;omega
  have hx0 : x 0 = 2*a-1 := by unfold a;omega
  have hm := mark hr ha hx0 h0 s
  have hc : Nat.log 2 (extend a E 0 (n+1)) ≤ w := by
    simpa [extend,he',a] using hw
  have hb : 29 < front 1 x 1 := by change 29 < x 0;omega
  have hm' (i : ℕ) (_ : 0 ≤ i) (hi : i ≤ n+1) : front s L i ≤ s := by
    cases i with
    | zero => exact le_rfl
    | succ i => exact (hk i (by omega)).1
  have hh := except_one (narrow hm hb (hc.trans hl)) (Nat.zero_lt_succ n) le_rfl hm'
  change s + (n+1-0 + inner (front s L) 0 (n+1)) + front s L (n+1) ≤
    s + T (Nat.log 2 (extend a E 0 (n+1))) at hh
  have hsize : totals (front s L) (n+1) =
      s + inner (front s L) 0 (n+1) + front s L (n+1) :=
    size_split (front s L) (Nat.zero_lt_succ n)
  have he : totals (front s L) (n+1) = totals L n + s := by
    unfold totals
    rw [Finset.sum_range_succ']
    rfl
  rw [he] at hsize
  have := monoT hc hl
  omega

#print axioms shortMarked

end OrbitChain.Spacing.ReturnCost.Duration.Parity
