import OrbitDensityRate
import OrbitProfile

/- Discard the cost at the auxiliary starting vertex. For a real
   interval the longest run pays for the two outside boundaries. -/
namespace OrbitChain.Spacing.Density

open OrbitChain.Spacing.ReturnCost.Flank.Plans

variable {q : ℚ} {D H W i j k n z d s r m x y e : ℕ}
variable {L X : ℕ → ℕ} {E : ℕ → ℕ → ℕ}

theorem ceiling_add {a b c : ℕ} (hq : 0 ≤ q) (ha : a+b ≤ c) :
    ceiling q D a + ceiling q D b ≤ ceiling q D c := by
  unfold ceiling envelope
  rw [← mul_add,← mul_add]
  exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left (super hq ha)
    (by positivity)) (by linarith)

/-- Subtract one longest run, whether it is internal or at a boundary. -/
theorem one_longest (hs : Input q D H W) (h : Marked n L X E)
    (hi : i < j) (hj : j ≤ n) (hw : weight E i j ≤ W)
    (hmax : ∀ a, i ≤ a → a ≤ j → L a ≤ z) :
    score D L E i j + (L i : ℚ) + (L j : ℚ) ≤ ceiling q D (weight E i j) + z := by
  induction t : j-i using Nat.strong_induction_on generalizing i j z with
  | ind t ih =>
    by_cases hdom : ∀ k, i < k → k < j → L k ≤ min (L i) (L j)
    · have h1 := inside hs h hi hj hw hdom
      have h2 := terminal hs h hi hj hw h1
      have h3 : (L i : ℚ) + L j ≤ min (L i) (L j) + (z : ℚ) := by
        exact_mod_cast (show L i + L j ≤ min (L i) (L j) + z by
          have := hmax i le_rfl hi.le
          have := hmax j hi.le le_rfl
          omega)
      unfold ceiling
      linarith
    push Not at hdom
    obtain ⟨a,hia,haj,ha⟩ := hdom
    obtain ⟨k,hik,hkj,hk⟩ := pivot L (show i+1<j by omega)
    have hka := hk a hia haj
    have hc := (weights h hik hkj hj).1
    have h1 := ih (k-i) (by omega) hik (hkj.le.trans hj) (by omega)
      (z := max (L i) (L k)) (by
        intro a hi' hj'
        rcases hi'.eq_or_lt with rfl|hl
        · exact le_max_left _ _
        exact (hk a hl (by omega)).trans (le_max_right _ _)) rfl
    have h2 := ih (j-k) (by omega) hkj hj (by omega)
      (z := max (L j) (L k)) (by
        intro a hi' hj'
        rcases hj'.eq_or_lt with rfl|hr
        · exact le_max_left _ _
        exact (hk a (by omega) hr).trans (le_max_right _ _)) rfl
    have h3 : (max (L i) (L k) : ℕ) + (max (L j) (L k) : ℚ) ≤ (L k : ℚ) + z := by
      exact_mod_cast (show max (L i) (L k) + max (L j) (L k) ≤ L k + z by
        have := hmax i le_rfl hi.le
        have := hmax j hi.le le_rfl
        have := hmax k hik.le hkj.le
        omega)
    have h4 := score_split hs.scale h hik hkj hj
    have h5 := ceiling_add (D := D) hs.slope hc
    push_cast at h1 h2 h3
    linarith


theorem totals_real (L : ℕ → ℕ) (hn : 0 < n) :
    totals L n = front 0 L 1 + inner (front 0 L) 1 (n+1) + front 0 L (n+1) := by
  have he : totals (front 0 L) (n+1) = totals L n + 0 := by
    unfold totals
    rw [Finset.sum_range_succ']
    rfl
  rw [size_split _ (show 0<n+1 by omega),split _ (show 0<1 by decide)
    (show 1<n+1 by omega)] at he
  have hz : Finset.Ioo 0 1 = (∅ : Finset ℕ) := by ext a;simp;omega
  have h0 : inner (front 0 L) 0 1 = 0 := by simp [inner,hz]
  have h : front 0 L 0 = 0 := rfl
  omega

theorem curve_segment (hq : 0 ≤ q) (hD : 2 ≤ D) (hs : Stock q D r)
    (hsize : ceiling q D W < (r : ℚ)) (h : Up x y s e)
    (he : e < 2^(W+1)) (hlen : d+r ≤ s)
    (hx : 2^m < x) (hy : y < (2^m)^2) (hd : 2*d < m) :
    ∃ v, Balance.Pure m d v := by
  obtain ⟨n,L,u,E,hr,h0,he',hu,hs',hk⟩ := pack_range h
  have hh : Nat.log 2 (E 0 n) ≤ W := by
    rw [he']
    have := Nat.log_lt_of_lt_pow (by have := (basic h).1;omega : e ≠ 0) he
    omega
  suffices hh' : ∃ k ≤ n, d ≤ L k by
    obtain ⟨k,hkn,hkm⟩ := hh'
    refine ⟨u k,hd,?_⟩
    intro j hj
    have hh := hk k hkn j (hj.trans hkm)
    exact ⟨hx.trans_le hh.1,hh.2.trans_lt hy,(hr.pure k hkn).2 j (hj.trans hkm)⟩
  by_cases hn : n=0
  · subst n
    simp [totals] at hs'
    exact ⟨0,le_rfl,by omega⟩
  by_contra! hsmall
  let a := (x+1)/2
  have ha : 2 ≤ a := by have := (basic h).2.1;unfold a;omega
  have hv : u 0 = 2*a-1 := by
    have := (basic h).2.1
    have := (basic h).2.2.1.eq_two_or_odd
    unfold a
    omega
  have hm := mark hr ha hv h0 0
  have ht := finite_input hq hD hs hsize
  have hw : weight (extend a E) 1 (n+1) ≤ W := hh
  have hb := one_longest ht hm (show 1<n+1 by omega) le_rfl hw (z := d) (by
    rintro (_|k) hl hu'
    · omega
    exact (hsmall k (by omega)).le)
  have hc : ceiling q D (weight (extend a E) 1 (n+1)) ≤ ceiling q D W :=
    mul_le_mul_of_nonneg_left (mono hq hw) (by linarith)
  have heq : s = n + (front 0 L 1 + inner (front 0 L) 1 (n+1) + front 0 L (n+1)) :=
    hs'.trans (congrArg (n+·) (totals_real L (by omega)))
  have hb' : (n : ℚ) ≤ (weight (extend a E) 1 (n+1) : ℚ) := by
    have ht' := marked_budget hm (show 1<n+1 by omega) le_rfl
    change n+1-1 ≤ weight (extend a E) 1 (n+1) at ht'
    exact_mod_cast (show n ≤ weight (extend a E) 1 (n+1) by omega)
  rw [heq] at hlen
  have hr' := Nat.cast_le (α := ℚ) |>.mpr hlen
  push_cast at hr'
  unfold score at hb
  linarith [Nat.cast_nonneg (α:=ℚ) D,Nat.cast_nonneg (α:=ℚ) n]


variable {a b P A w : ℕ}

theorem repeat_segment (hq : 0 ≤ q) (hD : 2 ≤ D) (hs : Stock q D r)
    (hsize : ceiling q D W < (r : ℚ)) (h : Up x y s e)
    (he : e < 2^((W+1)*a)) (hlen : (d+r)*a ≤ s)
    (hx : 2^m < x) (hy : y < (2^m)^2) (hd : 2*d < m) :
    ∃ v, Balance.Pure m d v := by
  induction a generalizing x y s e with
  | zero =>
    simp only [Nat.mul_zero,pow_zero] at he
    have := (basic h).1
    omega
  | succ a ih =>
    rw [Nat.mul_succ] at hlen
    obtain ⟨z,f,g,hf,hg,hprod⟩ := split_at h (show d+r ≤ s by omega)
    have h1 := (basic hf).2.2.2.2.2.1
    have h2 := (basic hg).2.2.2.2.2.1
    by_cases hlt : f < 2^(W+1)
    · exact curve_segment hq hD hs hsize hf hlt le_rfl hx (by omega) hd
    have hg' : g < 2^((W+1)*a) := by
      by_contra! hge
      rw [← hprod,Nat.mul_succ,Nat.add_comm _ (W+1),pow_add] at he
      exact he.not_ge (Nat.mul_le_mul (by omega) hge)
    exact ih hg hg' (by omega) (by omega) hy

/-- Recover the path without discarding its normalized product bound. -/
theorem real_path (hm : 2 ≤ m) (h : Uncovered (2^m) (2^m) s b P A) :
    2*s < m ∧ ∃ y e, Up b y s e ∧ 2^s*e ≤ P ∧ 2^m < b ∧ y < (2^m)^2 := by
  obtain ⟨hpow,hs,ha,hend,hcard,_,hnest,_,hp,hb,hb',htop,hmiss⟩ := h
  obtain ⟨u,a,hu0,hub,hu,hw,_⟩ := chain_of_miss_at (by omega) hs ha hp hb hb' htop
    hend hcard (fun x hx y hy hxy => (hnest _ hx _ hy hxy).1) hmiss
  have hd : Global.Descent u s := by
    refine ⟨fun i hi => (hu i hi).2.2,?_⟩
    intro i hi
    obtain ⟨_,h1,h2⟩ := hw i hi
    rw [h2]
    exact ⟨dvd_mul_left _ _,Nat.mul_le_mul_right _ h1⟩
  have h4 := Nat.pow_le_pow_right (by decide : 0 < 2) hm
  obtain ⟨e,he⟩ := to_up hd (fun i hi => by have := (hu i hi).1;omega)
  rw [hub] at he
  have hlim : 2^s*e ≤ P := by
    have hu' : u 0 ≤ P*b := hu0.le.trans ((Nat.div_le_self _ _).trans (Nat.sub_le _ _))
    have h1 := (basic he).2.2.2.2.2.2.2
    rw [Nat.mul_right_comm] at h1
    have h2 := Nat.le_mul_of_pos_left P (Nat.two_pow_pos s)
    by_contra! hlt
    have ht' := Nat.mul_le_mul_right (b-1) hlt
    rw [Nat.mul_sub,Nat.mul_one,Nat.succ_mul,Nat.mul_sub,Nat.mul_one] at ht'
    rw [Nat.mul_sub,Nat.mul_one] at h1
    omega
  have hs2 : 2*s < m := by
    apply (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
    rw [two_mul,pow_add]
    exact (Nat.mul_le_mul_left _ hpow).trans_lt hs
  exact ⟨hs2,u 0,e,he,hlim,hb,(hu 0 (Nat.zero_le _)).2.1⟩

theorem curve_miss (hm : 2 ≤ m) (hq : 0 ≤ q) (hD : 2 ≤ D) (hs : Stock q D r)
    (hsize : ceiling q D W < (r : ℚ)) (ha : 1 ≤ a) (hlen : (d+r)*a ≤ s)
    (hc : P < 2^(s+(W+1)*a)) (h : Uncovered (2^m) (2^m) s b P A) :
    ∃ v, Balance.Pure m d v := by
  obtain ⟨hms,y,e,he,hlim,hb,hy⟩ := real_path hm h
  have he' : e < 2^((W+1)*a) := by
    rw [pow_add] at hc
    exact Nat.lt_of_mul_lt_mul_left (hlim.trans_lt hc)
  have := (Nat.le_mul_of_pos_right (d+r) ha).trans hlen
  exact repeat_segment hq hD hs hsize he he' hlen hb hy (by omega)

theorem curve_exact (hm : 2 ≤ m) (hq : 0 ≤ q) (hD : 2 ≤ D) (hs : Stock q D r)
    (hsize : ceiling q D W < (r : ℚ)) (ha : 1 ≤ a) (hlen : (d+r)*a ≤ s)
    (hc : P < 2^(s+(W+1)*a)) (h : Uncovered (2^m) (2^m) s b P A) :
    ∃ v A', Uncovered (2^m) (2^m) d v (2^d) A' := by
  obtain ⟨v,hv⟩ := curve_miss hm hq hD hs hsize ha hlen hc h
  exact ⟨v,pure_exact hv⟩


/-- The factor 4 in the choice of a absorbs rounding s/(2a). -/
theorem amplify {C B : ℕ} (ha : 4^20*C*B < a) (hs : 2*a ≤ s)
    (hw : w^39 ≤ B*s^20) :
    let d := s/(2*a)
    1 ≤ d ∧ s ≤ 4*a*d ∧ (d+d)*a ≤ s ∧
    w+1 ≤ (w/a+1)*a ∧ C*(w/a)^39 < d^20 := by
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
  have ha'' : 4^20*C*B < a^19 := ha.trans_le (Nat.le_self_pow (by decide : 19 ≠ 0) _)
  apply Nat.lt_of_mul_lt_mul_left (a := a^39)
  calc
    a^39 * (C*(w/a)^39) = C*(a*(w/a))^39 := by rw [mul_pow];ac_rfl
    _ ≤ C*w^39 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (Nat.mul_div_le w a) _)
    _ ≤ C*(B*s^20) := Nat.mul_le_mul_left _ hw
    _ ≤ C*(B*(4*a*d)^20) := Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _
      (Nat.pow_le_pow_left hhi _))
    _ = 4^20*C*B * (a^20*d^20) := by rw [mul_pow,mul_pow];ac_rfl
    _ < a^19 * (a^20*d^20) := Nat.mul_lt_mul_of_pos_right ha'' (by positivity)
    _ = a^39*d^20 := by rw [← Nat.mul_assoc,← pow_add]

theorem power_ceiling (hd : 1 ≤ d) (hw : (12*(D+2))^20 * W^39 < d^20) :
    ceiling (13/7) D W < (d:ℚ) := by
  by_cases h : W = 0
  · subst W
    simpa [ceiling,envelope,curve] using (show 0 < (d:ℚ) by exact_mod_cast hd)
  exact beta (by omega) hw


/-- The extra bits, raised to 39, dominate every fixed multiple of s^20. -/
def PowerEscape : Prop :=
  ∀ K : ℕ, 1 ≤ K → ∀ B : ℕ, ∃ N : ℕ, ∀ m ≥ N, ∀ s b P A : ℕ, 2 ≤ s →
    m ≤ 4*K*s → Uncovered (2^m) (2^m) s b P A →
    B*s^20 < (Nat.log 2 P - s)^39

theorem simple_of_power (hp : PowerEscape) : Escape := by
  intro K hK c
  obtain ⟨N,hN⟩ := hp K hK (c^39)
  refine ⟨N,?_⟩
  intro m hm s b P A hs hms h
  by_contra! hsmall
  have ht := Nat.log_lt_of_lt_pow
    (by have := h.1;have := Nat.two_pow_pos s;omega : P ≠ 0) hsmall
  have hu := Nat.pow_le_pow_left (show Nat.log 2 P-s ≤ c by omega) 39
  exact (hN m hm s b P A hs hms h).not_ge
    (hu.trans (Nat.le_mul_of_pos_right _ (by positivity)))

theorem power_of_simple (hr : Rate (13/7)) (hg : Escape) : PowerEscape := by
  obtain ⟨D,hD,hstock⟩ := stock_of_rate (by norm_num) hr
  intro K hK B
  let C := (12*(D+2))^20
  let a := 4^20*C*B+1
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
  obtain ⟨hd,hhi,hlo,hbits,hh⟩ := amplify (C := C) (a := a) (by unfold a;omega) hsa hw
  have hp : P < 2^(s+(w/a+1)*a) := by
    exact (Nat.lt_pow_succ_log_self (by decide : 1 < 2) P).trans_le
      (Nat.pow_le_pow_right (by decide) (by unfold w;omega))
  obtain ⟨v,hv⟩ := curve_miss (by omega : 2 ≤ m) (by norm_num) hD (hstock d)
    (power_ceiling hd hh) ha hlo hp h
  have hmd : m ≤ k*d+0 := by
    unfold k
    rw [add_zero,Nat.mul_assoc (4*K)]
    exact hms.trans (Nat.mul_le_mul_left _ hhi)
  exact hN m (by omega) d v hmd hv

theorem power_iff (hr : Rate (13/7)) :
    PowerEscape ↔ ∀ k : ℕ, 4 ≤ k → ∀ C : ℕ, Balance.Growth k C :=
  (show PowerEscape ↔ Escape from ⟨simple_of_power,power_of_simple hr⟩).trans escape_iff

/-- This particular equivalence needs no density assumption. -/
theorem orbit_cover_iff_power : OrbitCover ↔ PowerEscape ∧ Mixed := by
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

#print axioms ceiling_add
#print axioms one_longest
#print axioms totals_real
#print axioms curve_segment
#print axioms repeat_segment
#print axioms real_path
#print axioms curve_miss
#print axioms curve_exact
#print axioms amplify
#print axioms power_ceiling
#print axioms simple_of_power
#print axioms power_of_simple
#print axioms power_iff
#print axioms orbit_cover_iff_power

end OrbitChain.Spacing.Density
