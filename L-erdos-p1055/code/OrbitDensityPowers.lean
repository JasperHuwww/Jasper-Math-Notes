import OrbitDensityIntervals

/- Integer powers for the product of a miss, with the density
   requirement separated from the finite extraction. -/
namespace OrbitChain.Spacing.Density.Powers
open OrbitChain.Spacing.ReturnCost.Flank.Plans

variable {q : ℚ} {D u v a b P A w m s d W : ℕ}


/-- The factor 4 in the choice of a absorbs rounding s/(2a). -/
theorem amplify {C B : ℕ} (ht : u < v) (ha : 4^u*C*B < a) (hs : 2*a ≤ s)
    (hw : w^v ≤ B*s^u) :
    let d := s/(2*a)
    1 ≤ d ∧ s ≤ 4*a*d ∧ (d+d)*a ≤ s ∧
    w+1 ≤ (w/a+1)*a ∧ C*(w/a)^v < d^u := by
  intro d
  have ha' : 1 ≤ a := by omega
  have hd : 1 ≤ d := (Nat.le_div_iff_mul_le (by omega : 0 < 2*a)).mpr (by omega)
  have hlo : (d+d)*a ≤ s := by
    rw [← two_mul,Nat.mul_right_comm]
    exact Nat.mul_div_le s _
  have hhi : s ≤ 4*a*d := by
    have hh : s < (d+1)*(2*a) := (Nat.div_lt_iff_lt_mul (by omega : 0 < 2*a)).mp
      (by unfold d;omega)
    apply hh.le.trans
    have := Nat.mul_le_mul_right (2*a) (show d+1 ≤ 2*d by omega)
    exact this.trans_eq (by ring)
  refine ⟨hd,hhi,hlo,(Nat.div_lt_iff_lt_mul ha').mp (by omega),?_⟩
  have ha'' : 4^u*C*B < a^(v-u) := ha.trans_le (Nat.le_self_pow (by omega : v-u ≠ 0) _)
  apply Nat.lt_of_mul_lt_mul_left (a := a^v)
  calc
    a^v * (C*(w/a)^v) = C*(a*(w/a))^v := by rw [mul_pow];ac_rfl
    _ ≤ C*w^v := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (Nat.mul_div_le w a) _)
    _ ≤ C*(B*s^u) := Nat.mul_le_mul_left _ hw
    _ ≤ C*(B*(4*a*d)^u) := Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _
      (Nat.pow_le_pow_left hhi _))
    _ = 4^u*C*B * (a^u*d^u) := by rw [mul_pow,mul_pow];ac_rfl
    _ < a^(v-u) * (a^u*d^u) := Nat.mul_lt_mul_of_pos_right ha'' (by positivity)
    _ = a^v*d^u := by rw [← Nat.mul_assoc,← pow_add,Nat.sub_add_cancel ht.le]


def scale (D u v : ℕ) := (3*(D+2))^u * 2^v

theorem ceiling_lt (hq : 1 ≤ q) (hu : q ≤ 2) (ht : (2+q)^u ≤ (2:ℚ)^v)
    (hd : 1 ≤ d) (hw : scale D u v * W^v < d^u) :
    ceiling q D W < (d:ℚ) := by
  by_cases h : W = 0
  · subst W
    simpa [ceiling,envelope,curve] using (show 0 < (d:ℚ) by exact_mod_cast hd)
  apply threshold (by linarith) (by omega : 0 < W) ht
  have hh : (3*((D:ℚ)+2))^u * 2^v * (W:ℚ)^v < (d:ℚ)^u := by
    unfold scale at hw
    exact_mod_cast hw
  rw [mul_assoc,← mul_pow] at hh
  have h1 : (1+q)*((D:ℚ)+2) ≤ 3*((D:ℚ)+2) :=
    mul_le_mul_of_nonneg_right (by linarith) (by positivity)
  have h2 : 0 ≤ (1+q)*((D:ℚ)+2) := mul_nonneg (by linarith) (by positivity)
  exact lt_of_le_of_lt (mul_le_mul_of_nonneg_right
    (pow_le_pow_left₀ h2 h1 u) (by positivity)) hh

def Gain (u v : ℕ) : Prop :=
  ∀ K : ℕ, 1 ≤ K → ∀ B : ℕ, ∃ N : ℕ, ∀ m ≥ N, ∀ s b P A : ℕ, 2 ≤ s →
    m ≤ 4*K*s → Uncovered (2^m) (2^m) s b P A →
    B*s^u < (Nat.log 2 P - s)^v

theorem simple_of_power (hp : Gain u v) : Escape := by
  intro K hK c
  obtain ⟨N,hN⟩ := hp K hK (c^v)
  refine ⟨N,?_⟩
  intro m hm s b P A hs hms h
  by_contra! hsmall
  have ht := Nat.log_lt_of_lt_pow
    (by have := h.1;have := Nat.two_pow_pos s;omega : P ≠ 0) hsmall
  have hu := Nat.pow_le_pow_left (show Nat.log 2 P-s ≤ c by omega) v
  exact (hN m hm s b P A hs hms h).not_ge
    (hu.trans (Nat.le_mul_of_pos_right _ (by positivity)))

theorem power_of_simple (hq : 1 ≤ q) (hu : q ≤ 2) (ht : u < v)
    (hpw : (2+q)^u ≤ (2:ℚ)^v) (hr : Rate q) (hg : Escape) : Gain u v := by
  obtain ⟨D,hD,hstock⟩ := stock_of_rate hq hr
  intro K hK B
  let C := scale D u v
  let a := 4^u*C*B+1
  let k := 4*K*(4*a)
  have ha : 1 ≤ a := by unfold a;omega
  have hk : 4 ≤ k := by unfold k;nlinarith
  obtain ⟨N,hN⟩ := (Balance.noPure_iff_growth hk).mpr (escape_iff.mp hg k hk 0)
  refine ⟨max 2 (max N (4*K*(2*a))),?_⟩
  intro m hm s b P A hs hms h
  by_contra! hw
  have hsa : 2*a ≤ s := Nat.le_of_mul_le_mul_left
    (show 4*K*(2*a) ≤ 4*K*s by omega) (by omega)
  let w := Nat.log 2 P-s
  let d := s/(2*a)
  obtain ⟨hd,hhi,hlo,hbits,hh⟩ := amplify (C := C) (a := a) ht (by unfold a;omega) hsa hw
  have hp : P < 2^(s+(w/a+1)*a) := by
    exact (Nat.lt_pow_succ_log_self (by decide : 1 < 2) P).trans_le
      (Nat.pow_le_pow_right (by decide) (by unfold w;omega))
  obtain ⟨v,hv⟩ := curve_miss (by omega : 2 ≤ m) (by linarith : 0 ≤ q) hD (hstock d)
    (ceiling_lt hq hu hpw hd hh) ha hlo hp h
  have hmd : m ≤ k*d+0 := by
    unfold k
    rw [add_zero,Nat.mul_assoc (4*K)]
    exact hms.trans (Nat.mul_le_mul_left _ hhi)
  exact hN m (by omega) d v hmd hv

theorem power_iff (hq : 1 ≤ q) (hu : q ≤ 2) (ht : u < v)
    (hpw : (2+q)^u ≤ (2:ℚ)^v) (hr : Rate q) :
    Gain u v ↔ ∀ k : ℕ, 4 ≤ k → ∀ C : ℕ, Balance.Growth k C :=
  (show Gain u v ↔ Escape from ⟨simple_of_power,power_of_simple hq hu ht hpw hr⟩).trans escape_iff

/-- This particular equivalence needs no density assumption. -/
theorem orbit_cover_iff_power (u v : ℕ) : OrbitCover ↔ Gain u v ∧ Mixed := by
  constructor
  · intro h
    refine ⟨?_,(orbit_cover_iff_profile.mp h).2⟩
    intro K hK B
    obtain ⟨N,hN⟩ := orbit_cover_iff_exclusion.mp h K hK
    refine ⟨N,?_⟩
    intro m hm s b P A hs hms hu
    exact (hN m hm s b hs hms (miss_iff_chain.mp ⟨P,A,hu⟩)).elim
  · rintro ⟨hp,hm⟩
    exact orbit_cover_iff_profile.mpr ⟨simple_of_power hp,hm⟩

#print axioms amplify
#print axioms ceiling_lt
#print axioms simple_of_power
#print axioms power_of_simple
#print axioms power_iff
#print axioms orbit_cover_iff_power

end OrbitChain.Spacing.Density.Powers
