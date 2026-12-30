import OrbitDensityPowers

/- Capping every half multiplier before multiplication prevents a
   bounded number of large jumps from paying for the whole path. -/
namespace OrbitChain.Spacing.Density.Truncated
open OrbitChain.Spacing.ReturnCost.Flank.Plans

variable {q : ℚ} {u v D d r T x y z s e c i j a W w K B m : ℕ}

/-- e is the true excess product and c is the capped product. -/
inductive Capped (T : ℕ) : ℕ → ℕ → ℕ → ℕ → ℕ → Prop where
  | nil {x : ℕ} (hx : 3 < x) (hp : x.Prime) : Capped T x x 0 1 1
  | cons {x y z s d e c : ℕ} (hx : 3 < x) (hp : x.Prime) (hd : 1 ≤ d)
      (he : y = 2*d*x-1) (rest : Capped T y z s e c) :
      Capped T x z (s+1) (d*e) (min (2^T) d * c)

theorem truncate (T : ℕ) (h : Up x y s e) : ∃ c, Capped T x y s e c := by
  induction h with
  | nil ha hp => exact ⟨_,.nil ha hp⟩
  | cons ha hp hd he _ ih =>
    obtain ⟨_,hc⟩ := ih
    exact ⟨_,.cons ha hp hd he hc⟩

theorem Capped.info (h : Capped T x y s e c) : Up x y s e ∧ 1 ≤ c ∧ c ≤ e := by
  induction h with
  | nil ha hp => exact ⟨.nil ha hp,le_rfl,le_rfl⟩
  | cons ha hp hd he _ ih =>
    exact ⟨.cons ha hp hd he ih.1,Nat.mul_pos (lt_min (Nat.two_pow_pos _) hd) ih.2.1,
      Nat.mul_le_mul (min_le_right _ _) ih.2.2⟩

theorem Capped.small (h : Capped T x y s e c) (hc : c < 2^T) : c=e := by
  induction h with
  | nil => rfl
  | @cons x y z s d e c ha hp hd he rest ih =>
    have h1 := (Nat.le_mul_of_pos_right _ rest.info.2.1).trans_lt hc
    have h2 := (Nat.le_mul_of_pos_left _ (lt_min (Nat.two_pow_pos T) hd)).trans_lt hc
    rw [min_eq_right (by omega : d ≤ 2^T),ih h2]

theorem Capped.split (h : Capped T x y s e c) (hd : d ≤ s) :
    ∃ z f g i j, Capped T x z d f i ∧ Capped T z y (s-d) g j ∧ i*j=c := by
  induction d generalizing x y s e c with
  | zero =>
    have hh := basic h.info.1
    exact ⟨x,1,e,1,c,.nil hh.2.1 hh.2.2.1,h,one_mul _⟩
  | succ d ih =>
    cases h with
    | nil => omega
    | @cons a v y n k u c ha hp hk hv rest =>
      obtain ⟨z,f,g,i,j,hf,hg,hc⟩ := ih rest (by omega)
      exact ⟨z,k*f,g,_,j,.cons ha hp hk hv hf,by simpa using hg,by rw [Nat.mul_assoc,hc]⟩

theorem force (hq : 0 ≤ q) (hD : 2 ≤ D) (hs : Stock q D r)
    (hsize : ceiling q D W < (r : ℚ)) (h : Capped T x y s e c)
    (hw : W < T) (hc : c < 2^((W+1)*a)) (hlen : (d+r)*a ≤ s)
    (hx : 2^m < x) (hy : y < (2^m)^2) (hd : 2*d < m) :
    ∃ z, Balance.Pure m d z := by
  induction a generalizing x y s e c with
  | zero => simp only [Nat.mul_zero,pow_zero] at hc;exact (hc.not_ge h.info.2.1).elim
  | succ a ih =>
    rw [Nat.mul_succ] at hlen
    obtain ⟨z,f,g,i,j,hf,hg,hprod⟩ := h.split (show d+r ≤ s by omega)
    have h1 := (basic hf.info.1).2.2.2.2.2.1
    have h2 := (basic hg.info.1).2.2.2.2.2.1
    by_cases hlt : i < 2^(W+1)
    · have hsmall := hf.small (hlt.trans_le (Nat.pow_le_pow_right (by decide) hw))
      exact curve_segment hq hD hs hsize hf.info.1 (by omega) le_rfl hx (by omega) hd
    have hj : j < 2^((W+1)*a) := by
      by_contra! hge
      rw [← hprod,Nat.mul_succ,Nat.add_comm _ (W+1),pow_add] at hc
      exact hc.not_ge (Nat.mul_le_mul (by omega) hge)
    exact ih hg hj (by omega) (by omega) hy


theorem span (h : Up x y s e) (hx : 2^m < x) (hy : y < (2^m)^2) : s < m := by
  have hh := basic h
  have ht := (Nat.mul_le_mul_left (2^s) (show 2^m ≤ x-1 by omega)).trans
    ((Nat.le_mul_of_pos_right _ hh.1).trans hh.2.2.2.2.2.2.2)
  have he : 2^s*2^m < 2^m * 2^m := by rw [← sq];omega
  exact (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp (Nat.lt_of_mul_lt_mul_right he)

def Robust (u v : ℕ) : Prop :=
  ∀ K : ℕ, 1 ≤ K → ∀ B : ℕ, ∃ N : ℕ, ∀ m ≥ N, ∀ s T x y e c : ℕ, 2 ≤ s →
    m ≤ 4*K*s → s^u ≤ T^v → 2^m < x → y < (2^m)^2 → Capped T x y s e c →
    B*s^u < (Nat.log 2 c)^v

theorem small_chunk (hv : 0 < v) (ha : B < a) (hs : 0 < s) (hT : s^u ≤ T^v)
    (hw : w^v ≤ B*s^u) : w/a < T := by
  by_contra! h
  have h1 := (Nat.mul_le_mul_left a h).trans (Nat.mul_div_le w a)
  have h2 := Nat.pow_le_pow_left h1 v
  rw [mul_pow] at h2
  have h3 := Nat.le_self_pow hv.ne' a
  exact (Nat.mul_lt_mul_of_pos_right (ha.trans_le h3) (Nat.pow_pos hs (n:=u))).not_ge
    ((Nat.mul_le_mul_left _ hT).trans (h2.trans hw))

theorem of_escape (hq : 1 ≤ q) (hu : q ≤ 2) (ht : u < v)
    (hpw : (2+q)^u ≤ (2:ℚ)^v) (hr : Rate q) (hg : Escape) : Robust u v := by
  obtain ⟨D,hD,hstock⟩ := stock_of_rate hq hr
  intro K hK B
  let C := Powers.scale D u v
  let a := 4^u*C*B+B+1
  let k := 4*K*(4*a)
  have ha : 1 ≤ a := by unfold a;omega
  have hk : 4 ≤ k := by unfold k;nlinarith
  obtain ⟨N,hN⟩ := (Balance.noPure_iff_growth hk).mpr (escape_iff.mp hg k hk 0)
  refine ⟨max 2 (max N (4*K*(2*a))),?_⟩
  intro m hm s T x y e c hs hms hT hx hy h
  by_contra! hw
  have hsa : 2*a ≤ s := Nat.le_of_mul_le_mul_left
    (show 4*K*(2*a) ≤ 4*K*s by omega) (by omega)
  let w := Nat.log 2 c
  let d := s/(2*a)
  obtain ⟨hd,hhi,hlo,hbits,hh⟩ := Powers.amplify (C := C) (a := a) ht (by unfold a;omega) hsa hw
  have hc : c < 2^((w/a+1)*a) := (Nat.lt_pow_succ_log_self (by decide : 1 < 2) c).trans_le
      (Nat.pow_le_pow_right (by decide) hbits)
  have hl : w/a < T := small_chunk (by omega) (by unfold a;omega) (by omega) hT hw
  have hds := (Nat.le_mul_of_pos_right (d+d) ha).trans hlo
  have hh' : 2*d < m := by have := span h.info.1 hx hy;omega
  obtain ⟨z,hz⟩ := force (by linarith : 0 ≤ q) hD (hstock d)
    (Powers.ceiling_lt hq hu hpw hd hh) h hl hc hlo hx hy hh'
  have hmd : m ≤ k*d+0 := by
    unfold k
    rw [add_zero,Nat.mul_assoc (4*K)]
    exact hms.trans (Nat.mul_le_mul_left _ hhi)
  exact hN m (by omega) d z hmd hz

theorem to_gain (hv : 0 < v) (h : Robust u v) : Powers.Gain u v := by
  intro K hk B
  obtain ⟨N,hN⟩ := h K hk B
  refine ⟨max N 2,?_⟩
  intro m hm s b P A hs hms hu
  obtain ⟨_,y,e,he,hlim,hb,hy⟩ := real_path (by omega : 2 ≤ m) hu
  obtain ⟨c,hc⟩ := truncate (s^u) he
  have hh := hN m (by omega) s _ _ _ _ _ hs hms (Nat.le_self_pow hv.ne' _) hb hy hc
  apply hh.trans_le
  apply Nat.pow_le_pow_left
  have hp := Nat.pow_log_le_self 2 (show c ≠ 0 by have := hc.info;omega)
  have hq := (Nat.mul_le_mul_left (2^s) (hp.trans hc.info.2.2)).trans hlim
  rw [← pow_add] at hq
  have := Nat.le_log_of_pow_le (by decide : 1 < 2) hq
  omega

theorem robust_iff (hq : 1 ≤ q) (hu : q ≤ 2) (ht : u < v)
    (hpw : (2+q)^u ≤ (2:ℚ)^v) (hr : Rate q) :
    Robust u v ↔ ∀ k : ℕ, 4 ≤ k → ∀ C : ℕ, Balance.Growth k C :=
  (show Robust u v ↔ Escape from ⟨fun h => Powers.simple_of_power
      (to_gain (by omega) h),of_escape hq hu ht hpw hr⟩).trans escape_iff


/-- The path still includes every edge. Only the measurement of the
    product omits j chosen factors. -/
inductive Omit : ℕ → ℕ → ℕ → ℕ → ℕ → Prop where
  | nil {x : ℕ} (hx : 3 < x) (hp : x.Prime) : Omit x x 0 0 1
  | keep {x y z s d j f : ℕ} (hx : 3 < x) (hp : x.Prime) (hd : 1 ≤ d)
      (he : y = 2*d*x-1) (rest : Omit y z s j f) : Omit x z (s+1) j (d*f)
  | skip {x y z s d j f : ℕ} (hx : 3 < x) (hp : x.Prime) (hd : 1 ≤ d)
      (he : y = 2*d*x-1) (rest : Omit y z s j f) : Omit x z (s+1) (j+1) f

theorem measure (T : ℕ) (h : Omit x y s j c) :
    ∃ e b, Capped T x y s e b ∧ b ≤ 2^(T*j)*c := by
  induction h with
  | nil ha hp => exact ⟨_,_,.nil ha hp,by simp⟩
  | @keep x y z s d j f hx hp hd he _ ih =>
    obtain ⟨e,b,hb,hl⟩ := ih
    refine ⟨_,_,.cons hx hp hd he hb,?_⟩
    exact (Nat.mul_le_mul (min_le_right _ _) hl).trans_eq (by ac_rfl)
  | @skip x y z s d j f hx hp hd he _ ih =>
    obtain ⟨e,b,hb,hl⟩ := ih
    refine ⟨_,_,.cons hx hp hd he hb,?_⟩
    rw [Nat.mul_succ,pow_add]
    exact (Nat.mul_le_mul (min_le_left _ _) hl).trans_eq (by ac_rfl)

theorem integer_root (hv : 0 < v) (hs : 1 ≤ s) :
    ∃ T : ℕ, s^u ≤ T^v ∧ T^v ≤ 2^v*s^u := by
  have hh : ∃ T : ℕ, s^u ≤ T^v := ⟨s^u,Nat.le_self_pow hv.ne' _⟩
  let T := Nat.find hh
  have hT : s^u ≤ T^v := Nat.find_spec hh
  refine ⟨T,hT,?_⟩
  by_cases h : T ≤ 1
  · have := Nat.pow_le_pow_left h v
    rw [one_pow] at this
    exact this.trans (Nat.mul_pos (Nat.two_pow_pos _) (Nat.pow_pos hs))
  have hl : (T-1)^v < s^u := lt_of_not_ge (Nat.find_min hh (show T-1 < T by omega))
  have he := Nat.pow_le_pow_left (show T ≤ 2*(T-1) by omega) v
  rw [mul_pow] at he
  exact he.trans (Nat.mul_le_mul_left _ hl.le)

def Stable (u v : ℕ) : Prop :=
  ∀ K : ℕ, 1 ≤ K → ∀ B J : ℕ, ∃ N : ℕ, ∀ m ≥ N, ∀ s j x y f : ℕ, 2 ≤ s →
    m ≤ 4*K*s → j ≤ J → 2^m < x → y < (2^m)^2 → Omit x y s j f →
    B*s^u < (Nat.log 2 f)^v

theorem stable_of_robust (hv : 0 < v) (h : Robust u v) : Stable u v := by
  intro K hk B J
  obtain ⟨N,hN⟩ := h K hk ((B+1+J)^v*2^v)
  refine ⟨N,?_⟩
  intro m hm s j x y f hs hms hj hx hy h
  obtain ⟨T,hT,hT'⟩ := integer_root (u := u) hv (by omega : 1 ≤ s)
  obtain ⟨e,b,hb,hb'⟩ := measure T h
  have h1 := hN m hm s T x y e b hs hms hT hx hy hb
  by_contra! hsmall
  have h2 : Nat.log 2 f < (B+1)*T := by
    have := small_chunk hv (by omega : B < B+1) (by omega : 0 < s) hT hsmall
    rw [Nat.mul_comm]
    exact (Nat.div_lt_iff_lt_mul (by omega : 0 < B+1)).mp this
  have h3 := Nat.lt_pow_succ_log_self (by decide : 1 < 2) f
  have h4 := hb'.trans_lt (Nat.mul_lt_mul_of_pos_left h3 (Nat.two_pow_pos _))
  rw [← pow_add] at h4
  have h5 := Nat.log_lt_of_lt_pow (by have := hb.info;omega : b ≠ 0) h4
  have h6 : Nat.log 2 b ≤ (B+1+J)*T := by
    rw [Nat.add_mul,Nat.mul_comm J]
    have := Nat.mul_le_mul_left T hj
    omega
  apply h1.not_ge
  have h7 := Nat.pow_le_pow_left h6 v
  rw [mul_pow] at h7
  rw [Nat.mul_assoc]
  exact h7.trans (Nat.mul_le_mul_left _ hT')

theorem stable_to_gain (h : Stable u v) : Powers.Gain u v := by
  intro K hk B
  obtain ⟨N,hN⟩ := h K hk B 0
  refine ⟨max N 2,?_⟩
  intro m hm s b P A hs hms hu
  obtain ⟨_,y,e,he,hlim,hb,hy⟩ := real_path (by omega : 2 ≤ m) hu
  have keep {x y e s : ℕ} (h : Up x y s e) : Omit x y s 0 e := by
    induction h with
    | nil ha hp => exact .nil ha hp
    | cons ha hp hd he _ ih => exact .keep ha hp hd he ih
  have hh := hN m (by omega) s 0 _ _ _ hs hms le_rfl hb hy (keep he)
  apply hh.trans_le
  apply Nat.pow_le_pow_left
  have hp := Nat.pow_log_le_self 2 (show e ≠ 0 by have := (basic he).1;omega)
  have hq := (Nat.mul_le_mul_left (2^s) hp).trans hlim
  rw [← pow_add] at hq
  have := Nat.le_log_of_pow_le (by decide : 1 < 2) hq
  omega

theorem stable_iff (hq : 1 ≤ q) (hu : q ≤ 2) (ht : u < v)
    (hpw : (2+q)^u ≤ (2:ℚ)^v) (hr : Rate q) :
    Stable u v ↔ ∀ k : ℕ, 4 ≤ k → ∀ C : ℕ, Balance.Growth k C :=
  ⟨fun h => escape_iff.mp (Powers.simple_of_power (stable_to_gain h)),
   fun h => stable_of_robust (by omega) ((robust_iff hq hu ht hpw hr).mpr h)⟩


theorem to_path (h : Up x y s e) (hx : 2^m < x) (hy : y < (2^m)^2) :
    ∃ f, Path (2^m) s f ∧ f s = x := by
  induction h with
  | nil ha hp =>
    exact ⟨fun _ => _,⟨fun _ _ => ⟨hx,hy,hp⟩,fun _ h => False.elim (by omega)⟩,rfl⟩
  | @cons x y z s d e ha hp hd he rest ih =>
    have hxy : x < y := by
      have hh := Nat.mul_le_mul_right x (show 2 ≤ 2*d by omega)
      omega
    obtain ⟨f,hf,hfy⟩ := ih (by omega) hy
    refine ⟨fun i => if i ≤ s then f i else x,⟨?_,?_⟩,by simp⟩
    · intro i hi
      dsimp only
      split
      · exact hf.1 i (by omega)
      have := (basic rest).2.2.2.2.2.1
      exact ⟨hx,by omega,hp⟩
    intro i hi
    dsimp only
    rw [ite_eq_left (by omega : i ≤ s)]
    by_cases hlt : i < s
    · rw [ite_eq_left (by omega : i+1 ≤ s)]
      exact hf.2 i hlt
    rw [ite_eq_right (by omega : ¬ i+1 ≤ s),show i=s by omega,hfy]
    have := Nat.mul_le_mul_right x (show 2 ≤ 2*d by omega)
    rw [he,Nat.sub_add_cancel (by omega)]
    exact dvd_mul_left _ _

theorem robust_of_cover (h : OrbitCover) (u v : ℕ) : Robust u v := by
  intro K hk B
  obtain ⟨N,hN⟩ := orbit_cover_iff_sublinear.mp h (4*K) (by omega)
  refine ⟨N,?_⟩
  intro m hm s T x y e c _ hms _ hx hy hc
  obtain ⟨f,hf,_⟩ := to_path hc.info.1 hx hy
  exact (hms.not_gt (hN m hm s f hf)).elim

theorem orbit_cover_iff_stable (hv : 0 < v) (u : ℕ) : OrbitCover ↔ Stable u v ∧ Mixed := by
  refine ⟨fun h => ⟨stable_of_robust hv (robust_of_cover h u v),
    (orbit_cover_iff_profile.mp h).2⟩,?_⟩
  rintro ⟨hs,hm⟩
  exact (Powers.orbit_cover_iff_power u v).mpr ⟨stable_to_gain hs,hm⟩

#print axioms truncate
#print axioms Capped.info
#print axioms Capped.small
#print axioms Capped.split
#print axioms force
#print axioms span
#print axioms small_chunk
#print axioms of_escape
#print axioms to_gain
#print axioms robust_iff
#print axioms measure
#print axioms integer_root
#print axioms stable_of_robust
#print axioms stable_to_gain
#print axioms stable_iff
#print axioms to_path
#print axioms robust_of_cover
#print axioms orbit_cover_iff_stable

end OrbitChain.Spacing.Density.Truncated
