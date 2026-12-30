import OrbitPlans
import OrbitCenters

/- A test on every subinterval of an arbitrary prime path.
   The parameter H in Mixed can be chosen separately for each K. -/
namespace OrbitChain.Spacing.ReturnCost.Flank.Plans

variable {m d K H s i t W : ℕ} {u : ℕ → ℕ}

def Profile (d s : ℕ) (u : ℕ → ℕ) : Prop :=
  ∀ i t a W : ℕ, i+t ≤ s → a ≤ t → Plan d a W →
    2^(t+W)*(u (i+t)-1) ≤ u i-1

theorem interval_up (hm : 2 ≤ m) (h : Path (2^m) s u) (hi : i+t ≤ s) :
    ∃ e, Up (u (i+t)) (u i) t e := by
  let v : ℕ → ℕ := fun j => u (i+j)
  have hv : Global.Descent v t := by
    refine ⟨fun j hj => (h.1 (i+j) (by omega)).2.2,?_⟩
    intro j hj
    have hij : i+j < s := by omega
    simpa only [v,Nat.add_assoc] using
      And.intro (h.2 _ hij) (Centers.twice (by omega : 1 ≤ m) h hij)
  have hx (j : ℕ) (hj : j ≤ t) : 5 ≤ v j := by
    have hh := (h.1 (i+j) (by omega)).1
    have : 4 ≤ 2^m := Nat.pow_le_pow_right (by decide : 0 < 2) hm
    unfold v
    omega
  exact to_up hv hx

theorem profile (hm : 2 ≤ m) (hd : 2*d < m) (h : Path (2^m) s u)
    (hc : ∀ v, ¬ Balance.Pure m d v) : Profile d s u := by
  intro i t a W hi ha hP
  obtain ⟨e,he⟩ := interval_up hm h hi
  have hw : 2^W ≤ e := by
    by_contra! hsmall
    obtain ⟨v,hv⟩ := extract hP he ha hsmall (h.1 _ hi).1
      (h.1 i (by omega)).2.1 hd
    exact hc v hv
  have hg := (basic he).2.2.2.2.2.2.2
  rw [pow_add,Nat.mul_right_comm]
  exact (Nat.mul_le_mul_left _ hw).trans hg

theorem profile_at (h : Profile d s u) (hi : i+t ≤ s) {w : ℕ} (hw : w ≤ 647) :
    2^(t+(w+1)*(t/(d+loss w)))*(u (i+t)-1) ≤ u i-1 := by
  let q := t/(d+loss w)
  let a := (d+loss w)*q
  have ha : a ≤ t := Nat.mul_div_le t _
  have P := repeat_plan d q hw
  exact h i t a _ hi ha P

def Mixed : Prop :=
  ∀ K : ℕ, 1 ≤ K → ∃ H ≥ 4, ∃ N : ℕ, ∀ m ≥ N, ∀ s : ℕ, ∀ u : ℕ → ℕ,
    Path (2^m) s u → Profile (m/H) s u → K*s < m

theorem orbit_cover_iff_profile : OrbitCover ↔ Escape ∧ Mixed := by
  constructor
  · intro h
    refine ⟨escape_iff.mpr (fun _ hk C => Balance.necessary h hk C),?_⟩
    intro K hk
    obtain ⟨N,hN⟩ := orbit_cover_iff_sublinear.mp h K hk
    exact ⟨4,le_rfl,N,fun m hm s u hu _ => hN m hm s u hu⟩
  · rintro ⟨he,hx⟩
    apply orbit_cover_iff_sublinear.mpr
    intro K hk
    obtain ⟨H,hH,N,hN⟩ := hx K hk
    obtain ⟨M,hM⟩ := (Balance.noPure_iff_growth hH).mpr (escape_iff.mp he H hH H)
    refine ⟨max 2 (max M N),?_⟩
    intro m hm s u hu
    apply hN m (by omega) s u hu
    have hd : 2*(m/H) < m := by
      have hh := (Nat.mul_le_mul_right (m/H) hH).trans (Nat.mul_div_le m H)
      omega
    apply profile (by omega) hd hu
    intro v
    apply hM m (by omega) (m/H) v
    have hlt : m < (m/H+1)*H := (Nat.div_lt_iff_lt_mul (by omega : 0 < H)).mp (by omega)
    nlinarith

#print axioms interval_up
#print axioms profile
#print axioms profile_at
#print axioms orbit_cover_iff_profile

end OrbitChain.Spacing.ReturnCost.Flank.Plans
