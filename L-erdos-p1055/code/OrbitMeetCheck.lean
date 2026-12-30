import OrbitMeetLabel
namespace OrbitChain.Spacing.ReturnCost.Meet

variable {Q A B x y j : ℕ} {t u : Tab}

def pot (Q A B : ℕ) (t u : Tab) (x : ℕ) : ℕ :=
  if Nat.gcd x Q = 1 then label A B t u x else 0

theorem bounds (h : Valid Q A B t u) (x : ℕ) :
    pot Q A B t u x ≤ A*B ∧ (Nat.gcd x Q = 1 → 0 < pot Q A B t u x) := by
  have ha := h.1
  have hb := h.2.1
  unfold pot
  split
  · refine ⟨?_,fun _ => (pos t (by omega) x).trans_le (low h x)⟩
    unfold label
    split
    · exact (ceil_iff (pos u (by omega) x) (Nat.mul_pos (by omega) (by omega))).mpr
        (Nat.le_mul_of_pos_right _ (pos u (by omega) x))
    exact (cap t A x).trans (Nat.le_mul_of_pos_right _ (by omega))
  · exact ⟨Nat.zero_le _,by intro h0;contradiction⟩

theorem as_check (h : Valid Q A B t u) : check Q (A*B) (pot Q A B t u) = true := by
  have ha := h.1
  have hb := h.2.1
  have hQ := h.1.trans_le ((Nat.le_mul_of_pos_right A (show 0 < B by omega)).trans h.2.2.1)
  have he : pot Q A B t u 1 = A*B := by simp [pot,end_label h]
  refine Bool.and_eq_true_iff.mpr ⟨Bool.and_eq_true_iff.mpr
    ⟨decide_eq_true ⟨hQ,Nat.mul_pos (by omega) (by omega),he⟩,?_⟩,?_⟩
  · apply List.all_eq_true.mpr
    intro k _
    apply decide_eq_true
    intro hk
    unfold pot
    split
    · exact departure h hk rfl (by assumption)
    exact Nat.zero_le _
  apply List.all_eq_true.mpr
  intro i hi
  refine Bool.and_eq_true_iff.mpr ⟨decide_eq_true (bounds h i),?_⟩
  apply List.all_eq_true.mpr
  intro k hk
  apply decide_eq_true
  intro hk'
  have hg : Nat.gcd i Q = 1 := by
    by_contra hh
    simp [pot,hh] at hk
    omega
  have hi' : 0 < i := by
    by_contra! hz
    have := Nat.eq_zero_of_le_zero hz
    subst i
    simp at hg
    omega
  unfold pot
  rw [ite_eq_left hg]
  split
  · exact move h hi' (List.mem_range.mp hi) hg hk' rfl (by assumption)
  exact Nat.zero_le _

#print axioms bounds
#print axioms as_check

end OrbitChain.Spacing.ReturnCost.Meet
