import OrbitJumpMiss
import OrbitDensityRate

/- Uniform single-jump exclusion from the cardinality of the available
   full-order primes. No upper bound on the starting residue is needed. -/
namespace OrbitChain.Contact.SingleJump
open OrbitChain.Spacing.Density

variable {l a c z Y n : ℕ}

theorem order_divides (h : Simultaneous Y (2^z) a) {p : ℕ}
    (hp : p.Prime) (hle : p ≤ Y) (hs : Sweep p) : p-1 ∣ z := by
  by_cases ht : 2 < p
  · have hd := (dyadic _ _ _).mp h p hp ht hle hs
    have hh : 2^z ≡ 1 [MOD p] := ((Nat.modEq_iff_dvd' (Nat.two_pow_pos z)).mpr hd).symm
    have ht' : (2:ZMod p)^z = 1 := by
      simpa using (ZMod.natCast_eq_natCast_iff _ _ _).mpr hh
    have := orderOf_dvd_iff_pow_eq_one.mpr ht'
    rwa [(sweep_iff_order hp ht).mp hs] at this
  rw [show p=2 by have := hp.two_le;omega]
  exact one_dvd _

theorem divisor_count {S : Finset ℕ} (hz : 1 ≤ z)
    (h : ∀ p ∈ S, 2 ≤ p ∧ p-1 ∣ z) : S.card^2 ≤ 4*z := by
  let t := S.card/2
  have hh : S ⊆ ((Finset.Icc 1 t).image fun i => i+1) ∪
      ((Finset.Icc 1 (z/(t+1))).image fun j => z/j+1) := by
    intro p hp
    obtain ⟨hl,hd⟩ := h p hp
    by_cases hpt : p-1 ≤ t
    · exact Finset.mem_union.mpr (Or.inl (Finset.mem_image.mpr
        ⟨p-1,Finset.mem_Icc.mpr ⟨by omega,hpt⟩,by omega⟩))
    obtain ⟨b,hb⟩ := hd
    have hb' : 0 < b := Nat.pos_of_mul_pos_left (show 0 < (p-1)*b by omega)
    have hq : b ≤ z/(t+1) := (Nat.le_div_iff_mul_le (by omega : 0 < t+1)).mpr
      (by rw [Nat.mul_comm,hb];exact Nat.mul_le_mul_right _ (by omega))
    have he : z/b+1=p := by rw [hb,Nat.mul_div_cancel _ hb'];omega
    exact Finset.mem_union.mpr (Or.inr (Finset.mem_image.mpr ⟨b,
      Finset.mem_Icc.mpr ⟨hb',hq⟩,he⟩))
  have hs := (Finset.card_le_card hh).trans (Finset.card_union_le _ _)
  have hc := hs.trans (Nat.add_le_add Finset.card_image_le Finset.card_image_le)
  rw [Nat.card_Icc,Nat.card_Icc] at hc
  have hc' : S.card ≤ t+z/(t+1) := by simpa using hc
  have hl : (S.card-t)*(t+1) ≤ z := (Nat.le_div_iff_mul_le (by omega : 0 < t+1)).mp (Nat.sub_le_iff_le_add.mpr (by rw [Nat.add_comm];exact hc'))
  have h1 : S.card ≤ 2*(S.card-t) := by unfold t;omega
  have h2 : S.card ≤ 2*(t+1) := by unfold t;omega
  rw [sq]
  exact (Nat.mul_le_mul h1 h2).trans (by nlinarith only [hl])

theorem square_test {S : Finset ℕ} (hz : 1 ≤ z)
    (hs : ∀ p ∈ S, p.Prime ∧ p ≤ l+1 ∧ Sweep p)
    (hb : l ≤ 2*Nat.log 2 (∏ p ∈ S,p))
    (h : Window (l+1) (2^z) a c) (ha : l ≤ a) (hc : l ≤ c) :
    l^2 ≤ 16*z*(Nat.log 2 (l+1)+1)^2 := by
  have hh := (window_iff (by omega : l+1 ≤ a+2) (by omega : l+1 ≤ c+2)).mp h
  have ht := divisor_count (S:=S) hz (fun p hp => ⟨(hs p hp).1.two_le,
    order_divides hh (hs p hp).1 (hs p hp).2.1 (hs p hp).2.2⟩)
  let t := Nat.log 2 (l+1)+1
  have hp := Finset.prod_le_pow_card S (fun p => p) (2^t : ℕ)
    (fun p h => (hs p h).2.1.trans (Nat.lt_pow_succ_log_self (by decide) _).le)
  rw [← pow_mul] at hp
  have hl := Nat.log_mono_right (b:=2) hp
  rw [Nat.log_pow (by decide : 1 < 2)] at hl
  have hl' : l ≤ 2*(t*S.card) := by omega
  calc
    l^2 ≤ (2*(t*S.card))^2 := Nat.pow_le_pow_left hl' _
    _ = 4*S.card^2*t^2 := by ring
    _ ≤ _ := Nat.mul_le_mul_right _ (by nlinarith only [ht])


theorem projected_square (hr : Rate (13/7)) :
    ∃ N : ℕ, ∀ l ≥ N, ∀ a c Y z : ℕ, 1 ≤ z → l ≤ a → l ≤ c → l+1 ≤ Y →
    Projects Y a c z → l^2 ≤ 16*z*(Nat.log 2 (l+1)+1)^2 := by
  obtain ⟨N,hN⟩ := hr
  refine ⟨N,?_⟩
  intro l hl a c Y z hz ha hc hY h
  obtain ⟨S,hs,hb⟩ := hN l hl
  have hh : (l:ℚ) ≤ 2*(Nat.log 2 (∏ p ∈ S,p) : ℚ) := by
    linarith [Nat.cast_nonneg (α:=ℚ) (Nat.log 2 (∏ p ∈ S,p))]
  obtain ⟨t,ht⟩ := (projects_iff _ _ _ _).mp h
  exact square_test hz hs (by exact_mod_cast hh)
    ⟨t,fun p hp he => ht p hp (he.trans hY)⟩ ha hc

theorem numerical (hn : 20 ≤ n) : 96*(n+1)^2 < 2^n := by
  induction n, hn using Nat.le_induction with
  | base => decide
  | succ n hn ih =>
    rw [pow_succ 2]
    nlinarith [Nat.mul_le_mul hn hn]

theorem excludes (hl : 2^20 ≤ l) (hz : z ≤ 4*l+2)
    (hh : l^2 ≤ 16*z*(Nat.log 2 (l+1)+1)^2) : False := by
  let t := Nat.log 2 (l+1)
  have ht : 20 ≤ t := Nat.le_log_of_pow_le (by decide) (by omega)
  have hu : 2^t ≤ l+1 := Nat.pow_log_le_self 2 (show l+1 ≠ 0 by omega)
  have h1 : 96*(t+1)^2 ≤ l := by have := numerical ht;omega
  have h2 : 16*z < 96*l := by omega
  have h3 := Nat.mul_lt_mul_of_pos_right h2 (by positivity : 0 < (t+1)^2)
  have h4 : 96*l*(t+1)^2 ≤ l^2 := by
    rw [Nat.mul_comm 96, Nat.mul_assoc,sq l]
    exact Nat.mul_le_mul_left _ h1
  exact hh.not_gt (h3.trans_le h4)

theorem no_variable_jump (hr : Rate (13/7)) :
    ∃ N : ℕ, ∀ l ≥ N, ∀ z : ℕ, 1 ≤ z → ¬ Example l z := by
  obtain ⟨N,hN⟩ := projected_square hr
  refine ⟨max N (2^20),?_⟩
  rintro l hl z hz ⟨b,_,h⟩
  have ht := h.2.1
  rw [scale_eq,← pow_add,height] at ht
  have hu := (Nat.pow_lt_pow_iff_right (by decide : 1<2)).mp ht
  have hv : l+1 ≤ height l := by
    unfold height
    have := Nat.lt_two_pow_self (n:=4*(l+1+l))
    omega
  exact excludes (by omega : 2^20 ≤ l) (by omega : z ≤ 4*l+2)
    (hN l (by omega) l l _ z hz le_rfl le_rfl hv (projects_of_miss h))



/-- Simultaneous divisibility from any finite list of sweep primes. -/
def periodList : List ℕ → ℕ
  | [] => 1
  | p::ps => Nat.lcm (p-1) (periodList ps)

theorem forced_period (h : Simultaneous Y (2^z) a) {ps : List ℕ}
    (ht : (ps.all fun p => decide (p ≤ Y) && Spacing.test p) = true) :
    periodList ps ∣ z := by
  induction ps with
  | nil => exact one_dvd _
  | cons p ps ih =>
    simp only [List.all_cons,Bool.and_eq_true,decide_eq_true_eq] at ht
    obtain ⟨hp,hs⟩ := Spacing.test_sound ht.1.2
    exact Nat.lcm_dvd (order_divides h hp ht.1.1 hs) (ih ht.2)

theorem available (h : Window (height l) (2^z) l l)
    (hy : Y ≤ l+2) : Simultaneous Y (2^z) l := by
  have hh : l+2 ≤ height l := by
    unfold height
    have := Nat.lt_two_pow_self (n:=4*(l+1+l))
    omega
  obtain ⟨t,ht⟩ := h
  exact (window_iff hy hy).mp ⟨t,fun p hp hl => ht p hp (hl.trans (hy.trans hh))⟩

def largeSet : List ℕ := [59,83,101,107,139,149,163,173,179,197,227,269,293,317,347,373,389,419,443,467]
def largePeriod : ℕ := 19911503528654726525283395072001477900

set_option maxHeartbeats 6000000 in
theorem largeCheck :
    (largeSet.all fun p => decide (p ≤ 467) && Spacing.test p) = true ∧
    periodList largeSet = largePeriod := by decide +kernel

theorem finite_jump (hl : 17 ≤ l) (hu : 4*l+1 < largePeriod) (hz : 1 ≤ z) :
    ¬ Example l z := by
  rintro ⟨b,_,h⟩
  have ht := h.2.1
  rw [scale_eq,← pow_add,height] at ht
  have hn := (Nat.pow_lt_pow_iff_right (by decide : 1<2)).mp ht
  have hw := (projects_iff _ _ _ _).mp (projects_of_miss h)
  by_cases h₁ : l < 27
  · have hh := forced_period (available hw (by omega : 19 ≤ l+2))
      (ps := [11,13,19]) (by decide +kernel)
    rw [show periodList [11,13,19] = 180 by decide +kernel] at hh
    omega
  by_cases h₂ : l < 51
  · have hh := forced_period (available hw (by omega : 29 ≤ l+2))
      (ps := [11,19,29]) (by decide +kernel)
    rw [show periodList [11,19,29] = 1260 by decide +kernel] at hh
    omega
  by_cases h₃ : l < 465
  · have hh := forced_period (available hw (by omega : 53 ≤ l+2))
      (ps := [11,19,29,53]) (by decide +kernel)
    rw [show periodList [11,19,29,53] = 16380 by decide +kernel] at hh
    omega
  have hh := forced_period (available hw (by omega : 467 ≤ l+2)) largeCheck.1
  rw [largeCheck.2] at hh
  have := Nat.le_of_dvd hz hh
  omega


def obstruction (p l z : ℕ) : Prop :=
  ∀ t : ZMod p, ∃ i : Fin (l+1),
    1+2^i.val*t=0 ∨ 1+2^i.val*jump (2^z) l t=0

theorem bad_prime {p : ℕ} (hp : p.Prime) (hb : p ≤ height l)
    (ht : obstruction p l z) (h : Window (height l) (2^z) l l) : False := by
  obtain ⟨t,hw⟩ := h
  obtain ⟨i,hi⟩ := ht (t : ZMod p)
  rcases hi with h1|h1
  · exact (hw p hp hb).1 i (Nat.le_of_lt_succ i.isLt) h1
  · exact (hw p hp hb).2 i (Nat.le_of_lt_succ i.isLt) h1

set_option maxHeartbeats 6000000 in
theorem smallCheck : obstruction 13 9 20 ∧ obstruction 13 10 20 ∧ obstruction 13 10 40 ∧
    obstruction 19 15 60 ∧ obstruction 19 16 60 := by
  unfold obstruction
  decide +kernel

theorem no_jump_interval (hl : 9 ≤ l) (hu : 4*l+1 < largePeriod) (hz : 1 ≤ z) :
    ¬ Example l z := by
  by_cases hn : 17 ≤ l
  · exact finite_jump hn hu hz
  rintro ⟨b,_,h⟩
  have ht := h.2.1
  rw [scale_eq,← pow_add,height] at ht
  have hlim := (Nat.pow_lt_pow_iff_right (by decide : 1<2)).mp ht
  have hw := (projects_iff _ _ _ _).mp (projects_of_miss h)
  have he : 19 ≤ height l := by
    unfold height
    have := Nat.lt_two_pow_self (n:=4*(l+1+l))
    omega
  obtain ⟨ha,hb,hc,hd,hf⟩ := smallCheck
  by_cases h₁ : l < 11
  · have hh := forced_period (available hw (by omega : 11 ≤ l+2))
      (ps := [5,11]) (by decide +kernel)
    rw [show periodList [5,11] = 20 by decide +kernel] at hh
    rcases (show l=9 ∧ z=20 ∨ l=10 ∧ z=20 ∨ l=10 ∧ z=40 by omega)
      with ⟨rfl,rfl⟩|⟨rfl,rfl⟩|⟨rfl,rfl⟩
    · exact bad_prime (by decide : Nat.Prime 13) (le_trans (by decide) he) ha hw
    · exact bad_prime (by decide : Nat.Prime 13) (le_trans (by decide) he) hb hw
    · exact bad_prime (by decide : Nat.Prime 13) (le_trans (by decide) he) hc hw
  have hh := forced_period (available hw (by omega : 13 ≤ l+2))
    (ps := [11,13]) (by decide +kernel)
  rw [show periodList [11,13] = 60 by decide +kernel] at hh
  rcases (show l=15 ∧ z=60 ∨ l=16 ∧ z=60 by omega) with ⟨rfl,rfl⟩|⟨rfl,rfl⟩
  · exact bad_prime (by decide : Nat.Prime 19) he hd hw
  · exact bad_prime (by decide : Nat.Prime 19) he hf hw


/-- For sufficiently large p, at most a+c+2 starting residues fail.
    The half multiplier is a power of two. -/
theorem long_prime {p : ℕ} (hp : p.Prime) (hl : a+c+2 < p) (z : ℕ) :
    ∃ t : ℕ, (∀ i ≤ a, 1+2^i*(t : ZMod p) ≠ 0) ∧
        ∀ i ≤ c, 1+2^i*jump (2^z) a (t : ZMod p) ≠ 0 := by
  let _ : Fact p.Prime := ⟨hp⟩
  have ht := two hp (by omega)
  let root : ℕ → ZMod p := fun i => -((2:ZMod p)^i)⁻¹
  have he {x : ZMod p} {i : ℕ} (h : 1+2^i*x=0) : x = root i := by
    apply mul_left_cancel₀ (pow_ne_zero i ht)
    unfold root
    rw [mul_neg,mul_inv_cancel₀ (pow_ne_zero i ht)]
    linear_combination h
  let f : ZMod p → ZMod p := jump (2^z) a
  have hi : Function.Injective f := by
    intro x y h
    change jump (2^z) a x = jump (2^z) a y at h
    have hu : (((2:ℕ)^z:ℕ) : ZMod p) ≠ 0 := by
      push_cast
      exact pow_ne_zero z ht
    unfold jump at h
    have hh := mul_left_cancel₀ (mul_ne_zero ht hu) (sub_left_inj.mp h)
    exact mul_left_cancel₀ (pow_ne_zero _ ht) (add_left_cancel hh)
  let A := (Finset.range (a+1)).image root
  let C := (Finset.range (c+1)).image root
  let B := Finset.univ.filter (fun x => f x ∈ C)
  have hc : B.image f ⊆ C := by
    intro y hy
    obtain ⟨x,hx,rfl⟩ := Finset.mem_image.mp hy
    exact (Finset.mem_filter.mp hx).2
  have hn := (Finset.card_le_card hc).trans Finset.card_image_le
  rw [Finset.card_image_of_injective B hi,Finset.card_range] at hn
  have hA : A.card ≤ a+1 := Finset.card_image_le.trans_eq (Finset.card_range _)
  have ht' : ¬ Finset.univ ⊆ A ∪ B := by
    intro h
    have hh := (Finset.card_le_card h).trans (Finset.card_union_le _ _)
    rw [Finset.card_univ,ZMod.card] at hh
    omega
  obtain ⟨x,_,hx⟩ := Finset.not_subset.mp ht'
  refine ⟨x.val,?_,?_⟩
  · intro j hj h
    rw [ZMod.natCast_zmod_val] at h
    exact hx (Finset.mem_union.mpr (Or.inl (Finset.mem_image.mpr
      ⟨j,Finset.mem_range.mpr (by omega),(he h).symm⟩)))
  intro j hj h
  rw [ZMod.natCast_zmod_val] at h
  exact hx (Finset.mem_union.mpr (Or.inr (Finset.mem_filter.mpr
    ⟨Finset.mem_univ _,Finset.mem_image.mpr ⟨j,Finset.mem_range.mpr (by omega),(he h).symm⟩⟩)))

theorem eight_window (Y : ℕ) : Window Y (2^20) 8 8 := by
  let S := Nat.primesLE Y
  have hp (p : ℕ) (h : p ∈ S) : p.Prime := (Nat.mem_primesLE.mp h).2
  have hex (p : ℕ) (hm : p ∈ S) :
      ∃ t : ℕ, (∀ i ≤ 8, 1+2^i*(t : ZMod p) ≠ 0) ∧
        ∀ i ≤ 8, 1+2^i*jump (2^20) 8 (t : ZMod p) ≠ 0 := by
    by_cases h : 18 < p
    · exact long_prime (hp p hm) h _
    have hl := hp p hm
    have hprime : p=2 ∨ p=3 ∨ p=5 ∨ p=7 ∨ p=11 ∨ p=13 ∨ p=17 := by
      interval_cases p <;> first | omega | revert hl;decide
    have hu : ∀ i : Fin 9, 1+2^i.val*(504240:ZMod p) ≠ 0 ∧
        1+2^i.val*jump (2^20) 8 (504240:ZMod p) ≠ 0 := by
      rcases hprime with rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> decide +kernel
    refine ⟨504240,?_,?_⟩
    · intro i hi
      push_cast
      exact (hu ⟨i,by omega⟩).1
    intro i hi
    push_cast
    exact (hu ⟨i,by omega⟩).2
  classical
  let seed (p : ℕ) := if hm : p ∈ S then (hex p hm).choose else 0
  obtain ⟨t,ht⟩ := Nat.chineseRemainderOfFinset seed id S (fun p h => (hp p h).ne_zero)
    (fun p h q k hn => (Nat.coprime_primes (hp p h) (hp q k)).mpr hn)
  refine ⟨t,?_⟩
  intro p hpr hle
  have hm : p ∈ S := Nat.mem_primesLE.mpr ⟨hle,hpr⟩
  have hh : (t : ZMod p) = (seed p : ZMod p) :=
    (ZMod.natCast_eq_natCast_iff _ _ _).mpr (ht p hm)
  rw [hh]
  simpa only [seed,dite_eq_left hm] using (hex p hm).choose_spec

theorem eight_example : Example 8 20 := by
  have hh : 2 ≤ height 8 := by unfold height;decide
  obtain ⟨b,hp,hb,hu⟩ := Nat.exists_prime_lt_and_le_two_mul (height 8) (by omega)
  refine ⟨b,hu,miss_of_projects hp hb hu hh ?_ ((projects_iff _ _ _ _).mpr (eight_window _))⟩
  rw [scale_eq]
  unfold height
  decide


theorem miss_square (hr : Rate (13/7)) :
    ∃ N : ℕ, ∀ {a c l L m z b : ℕ}, N ≤ l → l ≤ a → l ≤ c → 1 ≤ z →
    Uncovered L (2^m) (c+1+a) b (scale a c z) (center a c z-1) →
    l^2 ≤ 16*z*(Nat.log 2 (l+1)+1)^2 ∧ z < m := by
  obtain ⟨N,hN⟩ := projected_square hr
  refine ⟨N,?_⟩
  intro a c l L m z b hl ha hc hz h
  have ht := h.2.1
  rw [scale_eq,← pow_add] at ht
  have hb := (Nat.pow_lt_pow_iff_right (by decide : 1<2)).mp ht
  have hu : l+1 ≤ 2^m := by have := Nat.lt_two_pow_self (n:=m);omega
  exact ⟨hN l hl a c _ z hz ha hc hu (projects_of_miss h),by omega⟩

/-- Finite endpoint obstructions use only local primes through l+2.
    Primes exceeding the old cutoff admit individual seeds by size. -/
theorem balanced_all_cutoffs {L M b : ℕ} (hl : 9 ≤ l) (hu : 4*l+1 < largePeriod)
    (hz : 1 ≤ z) (hM : M ≤ height l) :
    ¬ Uncovered L M (l+1+l) b (scale l l z) (center l l z-1) := by
  intro h
  have hb := h.2.1
  have hh : 2 ≤ height l := Nat.pow_le_pow_right (n:=2) (by decide)
    (show 1 ≤ 4*(l+1+l) by omega)
  obtain ⟨p,hp,hp',hp''⟩ := Nat.exists_prime_lt_and_le_two_mul (height l) (by omega)
  apply no_jump_interval hl hu hz
  refine ⟨p,hp'',miss_of_projects hp hp' hp'' hh (hb.trans_le hM) ?_⟩
  have hlim : l+l+2 < M := by
    have := Nat.lt_two_pow_self (n:=l+1+l)
    have h1 := (Nat.le_mul_of_pos_right (2^(l+1+l)) (by rw [scale_eq];positivity :
      0 < scale l l z)).trans_lt hb
    omega
  obtain ⟨t,ht⟩ := (projects_iff _ _ _ _).mp (projects_of_miss h)
  let S := Nat.primesLE (height l)
  have hs (q : ℕ) (hq : q ∈ S) : q.Prime := (Nat.mem_primesLE.mp hq).2
  have hex (q : ℕ) (hq : q ∈ S) :
      ∃ x : ℕ, (∀ i ≤ l, 1 + 2^i*(x : ZMod q) ≠ 0) ∧
        ∀ i ≤ l, 1 + 2^i*jump (2^z) l (x : ZMod q) ≠ 0 := by
    by_cases hqM : q ≤ M
    · exact ⟨t,ht q (hs q hq) hqM⟩
    exact long_prime (hs q hq) (by omega) _
  classical
  let seed (q : ℕ) := if hq : q ∈ S then (hex q hq).choose else 0
  obtain ⟨w,hw⟩ := Nat.chineseRemainderOfFinset seed id S (fun q hq => (hs q hq).ne_zero)
    (fun q hq r hr hn => (Nat.coprime_primes (hs q hq) (hs r hr)).mpr hn)
  apply (projects_iff _ _ _ _).mpr
  refine ⟨w,?_⟩
  intro q hq ql
  have hm : q ∈ S := Nat.mem_primesLE.mpr ⟨ql,hq⟩
  have he : (w : ZMod q) = (seed q : ZMod q) :=
    (ZMod.natCast_eq_natCast_iff _ _ _).mpr (hw q hm)
  rw [he]
  simpa only [seed,dite_eq_left hm] using (hex q hm).choose_spec


theorem cubic_numerical (hn : 20 ≤ n) : 16*(n+1)^3 < 2^n := by
  induction n, hn using Nat.le_induction with
  | base => decide
  | succ n hn ih =>
    rw [pow_succ 2]
    have h := Nat.pow_le_pow_left (show 5*(n+1+1) ≤ 6*(n+1) by omega) 3
    rw [mul_pow,mul_pow] at h
    omega

/-- The shorter side of a dyadic single jump is sublinear in the
    height parameter m of every genuine miss, uniformly in the cutoff. -/
theorem short_side (hr : Rate (13/7)) (K : ℕ) :
    ∃ N : ℕ, ∀ {a c L m z b : ℕ}, N ≤ m → 1 ≤ z →
    Uncovered L (2^m) (c+1+a) b (scale a c z) (center a c z-1) →
    K * min a c < m := by
  obtain ⟨N,hN⟩ := miss_square hr
  let R := max N (2^(K+20))
  refine ⟨K*R+1,?_⟩
  intro a c L m z b hm hz h
  by_contra! hbig
  let l := min a c
  change m ≤ K*l at hbig
  have hl : R < l := Nat.lt_of_mul_lt_mul_left (show K*R < K*l by omega)
  have hlo : N ≤ l := (le_max_left _ _).trans hl.le
  have hlp : 2^(K+20) ≤ l := (le_max_right _ _).trans hl.le
  obtain ⟨hs,hz'⟩ := hN hlo (min_le_left _ _) (min_le_right _ _) hz h
  let t := Nat.log 2 (l+1)
  have ht : K+20 ≤ t := Nat.le_log_of_pow_le (by decide) (by omega)
  have hu : 2^t ≤ l+1 := Nat.pow_log_le_self 2 (show l+1 ≠ 0 by omega)
  have h1 : 16*(t+1)^3 ≤ l := by
    have := cubic_numerical (show 20 ≤ t by omega)
    omega
  have h2 : 16*z < 16*((t+1)*l) := by
    have := Nat.mul_le_mul_right l (show K ≤ t+1 by omega)
    omega
  have h3 := Nat.mul_lt_mul_of_pos_right h2 (by positivity : 0 < (t+1)^2)
  have h4 : 16*((t+1)*l)*(t+1)^2 ≤ l^2 := by
    rw [show 16*((t+1)*l)*(t+1)^2=l*(16*(t+1)^3) by ring,sq l]
    exact Nat.mul_le_mul_left _ h1
  exact hs.not_gt (h3.trans_le h4)

#print axioms order_divides
#print axioms divisor_count
#print axioms square_test
#print axioms projected_square
#print axioms numerical
#print axioms excludes
#print axioms no_variable_jump
#print axioms forced_period
#print axioms available
#print axioms largeCheck
#print axioms finite_jump
#print axioms bad_prime
#print axioms smallCheck
#print axioms no_jump_interval
#print axioms long_prime
#print axioms eight_window
#print axioms eight_example
#print axioms miss_square
#print axioms balanced_all_cutoffs
#print axioms cubic_numerical
#print axioms short_side

end OrbitChain.Contact.SingleJump
