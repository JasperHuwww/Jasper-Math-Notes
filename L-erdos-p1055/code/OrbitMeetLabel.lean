import OrbitMeetLookup
namespace OrbitChain.Spacing.ReturnCost.Meet

variable {Q A B x y j a b C : ℕ} {t u : Tab}

/-- On the reverse ball use a rounded reciprocal of the reverse cost.
    Off that ball simply retain the forward distance. -/
def label (A B : ℕ) (t u : Tab) (x : ℕ) : ℕ :=
  if get u B x < B then (A*B-1)/get u B x + 1 else get t A x

theorem ceil_iff (hb : 0 < b) (hc : 0 < C) :
    (C-1)/b+1 ≤ a ↔ C ≤ a*b := by
  rw [Nat.succ_le_iff,Nat.div_lt_iff_lt_mul hb]
  omega

theorem back_full (h : Valid Q A B t u) (hr : get u B x < B) :
    A*B ≤ label A B t u x * get u B x := by
  have ha := h.1
  have hb := h.2.1
  apply (ceil_iff (pos u (by omega) x) (Nat.mul_pos (by omega) (by omega))).mp
  rw [label,ite_eq_left hr]

theorem low (h : Valid Q A B t u) (x : ℕ) : get t A x ≤ label A B t u x := by
  by_cases hr : get u B x < B
  · have hb := h.2.1
    have hh := (back_full h hr).trans (Nat.mul_le_mul_left _ hr.le)
    exact (cap t A x).trans (Nat.le_of_mul_le_mul_right hh (by omega))
  rw [label,ite_eq_right hr]

theorem end_label (h : Valid Q A B t u) : label A B t u 1 = A*B := by
  have ha := h.1
  have hb := h.2.1
  have hh := h.2.2.2.2.2.2.1
  rw [label,hh,ite_eq_left hb,Nat.div_one,Nat.sub_add_cancel (Nat.mul_pos (by omega) (by omega))]

theorem via (h : Valid Q A B t u)
    (hx : 0 < x) (hx' : x < Q) (hxg : Nat.gcd x Q = 1)
    (hj : 1 ≤ j) (he : y = edge Q x j) (hy : Nat.gcd y Q = 1)
    (ha' : get t A x ≤ a) (hs : x=1 ∧ 2≤j ∨ label A B t u x ≤ a) :
    label A B t u y ≤ j*a := by
  have hv := h
  obtain ⟨ha,hb,hq,ht,hu,h1,h2,hf,hr,_⟩ := h
  have hQ : 1 < Q := by have := Nat.le_mul_of_pos_right A (show 0 < B by omega);omega
  by_cases hby : get u B y < B
  · rw [label,ite_eq_left hby,ceil_iff (pos u (by omega) y) (Nat.mul_pos (by omega) (by omega))]
    by_cases hmx : get t A x < A ∧ ¬(x=1 ∧ y=1 ∧ j=1)
    · exact (mid hv hx hx' hj he hmx.2 hmx.1 hby).trans
        (Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ ha'))
    rcases hs with hs|hs
    · have he' : get t A x = 1 := hs.1.symm ▸ h1
      omega
    by_cases hbx : get u B x < B
    · have h0 := bw hu hb hr hQ hx hx' hxg hj he
      apply le_trans (back_full hv hbx)
      exact (Nat.mul_le_mul hs h0).trans (le_of_eq (by ring))
    have hga : A ≤ a := by
      by_contra! hlt
      have hh := not_not.mp (mt (fun hne => And.intro (ha'.trans_lt hlt) hne) hmx)
      have := hh.1
      subst x
      omega
    have h0 := bw hu hb hr hQ hx hx' hxg hj he
    exact (Nat.mul_le_mul hga (show B ≤ j*get u B y by omega)).trans (le_of_eq (by ring))
  rw [label,ite_eq_right hby]
  exact (fw ht ha hf hj he hy).trans (Nat.mul_le_mul_left _ ha')

theorem departure (h : Valid Q A B t u) (hj : 2 ≤ j) (he : y = edge Q 1 j)
    (hy : Nat.gcd y Q = 1) : label A B t u y ≤ j := by
  have hq := h.2.2.1
  have hQ := h.1.trans_le ((Nat.le_mul_of_pos_right A (show 0 < B from Nat.zero_lt_of_lt h.2.1)).trans hq)
  have := via h (by decide : 0 < 1) hQ (by simp) (by omega : 1 ≤ j) he hy
    h.2.2.2.2.2.1.le (Or.inl ⟨rfl,hj⟩)
  simpa using this

theorem move (h : Valid Q A B t u) (hx : 0 < x) (hx' : x < Q)
    (hxg : Nat.gcd x Q = 1) (hj : 1 ≤ j) (he : y = edge Q x j) (hy : Nat.gcd y Q = 1) :
    label A B t u y ≤ j * label A B t u x :=
  via h hx hx' hxg hj he hy (low h x) (Or.inr le_rfl)

#print axioms ceil_iff
#print axioms back_full
#print axioms low
#print axioms end_label
#print axioms via
#print axioms departure
#print axioms move

end OrbitChain.Spacing.ReturnCost.Meet
