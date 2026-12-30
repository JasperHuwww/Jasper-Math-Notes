import OrbitChoice

/- Force the exponent close to a multiple of the half odd part,
   then apply a dyadic shift from OrbitChoice. -/
namespace OrbitChain.Window
open Contact

variable {b v w L p q i m E u r t a x k T : ℕ}

theorem difference_hit (hb : b-1 = 2^v*w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hL : 35 ≤ L) (hb' : 8*L < b) (hq : 0 < q) (hs : q ≤ 7*(L+2))
    (ho : Odd q) (hn : ¬Plus q) (he : w ≡ 2^i [MOD q]) (ha : Odd a)
    (hlo : v+i ≤ a*(q/2)) (hhi : a*(q/2) ≤ v+L+i) : False := by
  obtain ⟨hp,hl⟩ := difference_prime hb hprime hL hb' hq hs ho hn he
  let j := a*(q/2)-(v+i)
  have hj : j ≤ L := by unfold j; omega
  have heq : v+j+i = a*(q/2) := by unfold j; omega
  apply avoid hb hp.one_lt (by omega) hprime hj
  rw [(ZMod.natCast_eq_natCast_iff _ _ _).mpr he, Nat.cast_pow, Nat.cast_ofNat,
    ← pow_add, heq, Nat.mul_comm a, pow_mul, (signs hp (by omega)).2 hn,
    ha.neg_one_pow, add_neg_cancel]

theorem choice_contra (hb : b-1 = 2^v*w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hL : 35 ≤ L) (hb' : 32*L < b) (hw : w = 2*u+1) (h5 : w%8 = 5)
    (hu : 2*u ≤ 3*x+3*E) (hu' : 3*x ≤ 2*u+3*E)
    (hex : x = 2^k) (hxl : L ≤ x) (hxu : x ≤ L+E)
    (hpow : 32*L ≤ 2^E) (he : 0 < E) (hcost : 1024*t*E ≤ L)
    (ht : 3 ≤ t) (ho : Odd t) (hv : v = t*u+r) (hr : r ≤ E) : False := by
  obtain ⟨a,j,hc⟩ := choices ht ho
  have hdt := hc.1
  have hh := Nat.le_mul_of_pos_right (1024*t) he
  have hh' := Nat.le_mul_of_pos_left E (by omega : 0 < t)
  have hE : 1024*E ≤ L := by nlinarith only [hh',hcost]
  have hj : j ≤ k := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp (by omega)
  let y := 2^(k+3-j)
  have hy : 2^j*y = 8*x := by
    unfold y
    rw [← pow_add,show j+(k+3-j)=k+3 by omega,pow_add,hex,Nat.mul_comm]
    rfl
  have hy' := Nat.le_mul_of_pos_left y (Nat.two_pow_pos j)
  let i := k+3-j+1
  have hi : 3 ≤ i := by unfold i; omega
  have hiy : 2^i = y*2 := pow_succ _ _
  have hiE : i ≤ E := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp (by omega)
  rcases effective_slot hc (Nat.two_pow_pos j) hy hu hu' (hcost.trans hxl) hxu hv hr with
    ⟨ha,hlo,hhi⟩|⟨ha,hyx,hlo,hhi⟩
  · let p := w+2^i
    have hp : p = 2*(u+y)+1 := by unfold p; omega
    have hp2 : 2 < p := by omega
    have hpb : p < b := by omega
    have hps : p ≤ (L+2)^2 := by nlinarith only [hL,show p ≤ 21*L by omega]
    have hpr := plus_prime hb hprime hp2 hpb hps (Nat.odd_iff.mpr (by omega)) (i := i) rfl
    apply plus_hit hb hprime hpr hp2 hpb (i := i) rfl (Or.inr ha)
      (j := a*(u+y)-(v+i)) (by omega)
    rw [show p/2 = u+y by omega]
    omega
  · let q := w-2^i
    have hq : q+2^i = w := by unfold q; omega
    have h8 : 8 ∣ 2^i := Nat.pow_dvd_pow 2 hi
    have heq : w ≡ 2^i [MOD q] :=
      ((Nat.modEq_iff_dvd' (show 2^i ≤ w by omega)).mpr (dvd_refl _)).symm
    have hm : a*(q/2)+a*y = a*u := by rw [← Nat.mul_add,show q/2+y=u by omega]
    apply difference_hit hb hprime hL (by omega) (by omega) (by omega)
      (Nat.odd_iff.mpr (by omega)) (by unfold Plus;omega) heq ha <;> omega

theorem pin_remainder (hb : b-1 = 2^v*w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hL : 35 ≤ L) (hb' : 32*L < b) (hw : w = 2*u+1) (h5 : w%8 = 5)
    (hu : 2*u ≤ 3*x+3*E) (hu' : 3*x ≤ 2*u+3*E)
    (hex : x = 2^k) (hxl : L ≤ x) (hxu : x ≤ L+E)
    (hpow : 32*L ≤ 2^E) (he : 0 < E) (hcost : 1024*t*E ≤ L)
    (ho : Odd t) (hv : v = t*u+r) (hr : 2*r ≤ L+E) : r ≤ E := by
  by_contra! h
  have ht := Nat.odd_iff.mp ho
  have ha : Odd (3*t+2) := Nat.odd_iff.mpr (by omega)
  have ht1 := Nat.le_mul_of_pos_right t he
  have ht2 := Nat.le_mul_of_pos_left E (by omega : 0 < t)
  rw [Nat.mul_assoc] at hcost
  have h1 : 2^(k+1) = 2*x := by rw [pow_succ,← hex,Nat.mul_comm]
  have h2 : 2^(k+2) = 4*x := by rw [pow_succ,h1]; omega
  have hk : k+2 ≤ E := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp (by omega)
  have hk' : 3 ≤ k := by
    by_contra! h'
    have := Nat.pow_le_pow_right (by decide : 0 < 2) (show k ≤ 2 by omega)
    omega
  have h8 : 8 ∣ x := hex.symm ▸ (Nat.pow_dvd_pow 2 hk')
  rcases le_total (2*u) (3*x) with hd|hd
  · let q := w-2^(k+1)
    have hq : q+2*x = w := by unfold q; omega
    have heq : w ≡ 2^(k+1) [MOD q] :=
      ((Nat.modEq_iff_dvd' (show 2^(k+1) ≤ w by omega)).mpr (dvd_refl _)).symm
    have hm : (3*t+2)*(q/2)+(t+1)*(3*x) = t*u+x+(t+1)*(2*u) := by
      have hh : q/2+x=u := by omega
      nlinarith only [hh,congrArg (fun z => t*z) hh]
    have hlow := Nat.mul_le_mul_left (t+1) hu'
    rw [Nat.mul_add (t+1),Nat.add_mul t 1 (3*E),one_mul,
      show t*(3*E)=3*(t*E) by ring] at hlow
    have hhigh := Nat.mul_le_mul_left (t+1) hd
    apply difference_hit hb hprime hL (by omega) (by omega) (by omega)
      (Nat.odd_iff.mpr (by omega)) (by unfold Plus;omega) heq ha <;> omega
  · let q := 2^(k+2)-w
    have hq : q+w = 4*x := by unfold q; omega
    have heq : w ≡ 2^(k+2) [MOD q] :=
      (Nat.modEq_iff_dvd' (show w ≤ 2^(k+2) by omega)).mpr (dvd_refl _)
    have hm : (3*t+2)*(q/2)+(2*t+1)*(2*u)+(3*t+2) = t*u+x+(2*t+1)*(3*x) := by
      have hh : q/2+u+1=2*x := by omega
      nlinarith only [hh,congrArg (fun z => t*z) hh]
    have hlow := Nat.mul_le_mul_left (2*t+1) hu
    rw [Nat.mul_add (2*t+1),Nat.add_mul (2*t) 1 (3*E),one_mul,
      show 2*t*(3*E)=6*(t*E) by ring] at hlow
    have hhigh := Nat.mul_le_mul_left (2*t+1) hd
    apply difference_hit hb hprime hL (by omega) (by omega) (by omega)
      (Nat.odd_iff.mpr (by omega)) (by unfold Plus;omega) heq ha <;> omega

#print axioms choice_contra
#print axioms pin_remainder

theorem above_three (hb : b-1 = 2^v*w) (ho : Odd w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hL : 35 ≤ L) (hm : 2*L ≤ m) (hm' : 2*m ≤ T*L)
    (hTE : T ≤ E) (hcost : 1024*T*E ≤ L) (hpow : 32*L ≤ 2^E)
    (hlo : 2^m < b) (hhi : b < (2^m)^2) : 3*L+E < w := by
  by_contra! hsmall
  have he : 0 < E := by by_contra! h; rw [show E=0 by omega,pow_zero] at hpow; omega
  have ht0 : 0 < T := by by_contra! h; rw [show T=0 by omega,zero_mul] at hm'; omega
  have htE := Nat.le_mul_of_pos_left E ht0
  have hE : 1024*E ≤ L := by nlinarith only [htE,hcost]
  have hb' : 32*L < b := hpow.trans_lt
    ((Nat.pow_le_pow_right (by decide : 0 < 2) (show E ≤ m by omega)).trans_lt hlo)
  obtain ⟨h5,ht,i,hi,h1,h2⟩ :=
    near_four hb ho hprime hL hm (hm'.trans (Nat.mul_le_mul_right L hTE)) (by omega : 64*E ≤ L) (by omega) hlo hhi (by omega)
  let k := i-1
  let x := 2^k
  have hix : 2^i = x*2 := by unfold x k; rw [← pow_succ,Nat.sub_add_cancel (by omega)]
  rw [pow_succ] at h2
  obtain ⟨u,hw⟩ := ho
  have hv1 : v < 2*m := by
    have hh := Nat.le_mul_of_pos_right (2^v) (show 0 < w by omega)
    rw [← pow_mul,Nat.mul_comm m] at hhi
    exact (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp (by omega)
  have hv2 : m ≤ v+E := by
    apply (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
    rw [pow_add]
    exact (show 2^m ≤ 2^v*w by omega).trans (Nat.mul_le_mul_left _ (by omega))
  let t := v/u
  let r := v%u
  rw [show w/2 = u by omega] at ht
  change Odd t at ht
  have hv : v=t*u+r := by rw [Nat.mul_comm t]; exact (Nat.div_add_mod v u).symm
  have ht' : t ≤ T := by
    apply Nat.le_of_mul_le_mul_right _ (show 0 < u by omega)
    exact (show t*u ≤ T*L by omega).trans (Nat.mul_le_mul_left _ (by omega))
  have hcost' : 1024*t*E ≤ L :=
    (Nat.mul_le_mul_right E (Nat.mul_le_mul_left 1024 ht')).trans hcost
  have hr := (remainder_wide hb hprime (by omega) (by omega) (by omega) hw
    (Nat.odd_iff.mpr (by omega)) hL).2
  change r+L < u at hr
  have hxl : L ≤ x := by omega
  have hxu : x ≤ L+E := by omega
  have hu : 2*u ≤ 3*x+3*E := by omega
  have hu' : 3*x ≤ 2*u+3*E := by omega
  have hr' := pin_remainder hb hprime hL hb' hw h5 hu hu' (k := k) rfl hxl hxu
    hpow he hcost' ht hv (by omega)
  have ht3 : 3 ≤ t := by
    have := Nat.odd_iff.mp ht
    have htpos : 0 < t := ht.pos
    by_contra! h
    rw [show t=1 by omega,one_mul] at hv
    omega
  exact choice_contra hb hprime hL hb' hw h5 hu hu' (k := k) rfl hxl hxu
    hpow he hcost' ht3 ht hv hr'

theorem margin (hb : b-1 = 2^v*w) (ho : Odd w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hT : 4 ≤ T) (hL : 8192*T^2 ≤ L) (hm : 2*L ≤ m) (hm' : 2*m ≤ T*L)
    (hlo : 2^m < b) (hhi : b < (2^m)^2) :
    (3072*T+1)*L < 1024*T*w := by
  let E := L/(1024*T)
  have h32 : 8*T ≤ E := by
    apply (Nat.le_div_iff_mul_le (by omega : 0 < 1024*T)).mpr
    nlinarith only [hL]
  have hcost : 1024*T*E ≤ L := Nat.mul_div_le _ _
  have hcost' : L < 1024*T*(E+1) := Nat.lt_mul_div_succ L (by omega : 0 < 1024*T)
  have hpow : 32*L ≤ 2^E := by
    apply le_trans _ (pow_large (show 32 ≤ E by omega))
    nlinarith only [hcost',Nat.mul_le_mul_right (E+1) h32,show 32 ≤ E by omega]
  have hw := above_three hb ho hprime (by nlinarith only [hL,hT]) hm hm' (by omega : T ≤ E) hcost hpow hlo hhi
  have h := Nat.mul_le_mul_left (1024*T) (show 3*L+E+1 ≤ w by omega)
  nlinarith only [hcost',h]

#print axioms above_three
#print axioms margin

/-- The original covering congruence for a long enough terminal run. -/
theorem cover_margin {m s D A : ℕ}
    (hpow : 2^s ≤ D) (hsize : 2^s*D < 2^m) (hA : A < D)
    (hb : b.Prime) (hbM : 2^m < b)
    (hbound : D*b < (2^m)^2+2^m) (htop : D*b-A < (2^m)^2)
    (hbw : b-1 = 2^v*w) (ho : Odd w) :
    let X := fun i : ℕ => (fun x => x - Nat.gcd D x)^[i] A
    let R := (Finset.Iic s).image X
    let c := fun i : ℕ => Nat.gcd D (X (i+1)) / Nat.gcd D (X i)
    let d := run c s
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    4 ≤ T → 8192*T^2 ≤ d → 2*m ≤ T*d → 1024*T*w ≤ (3072*T+1)*d →
    Covered D (2^m) b R := by
  intro X R c d hend hcard hnest hT hL hcost hsmall
  by_contra miss
  obtain ⟨u,a,he,_,hb',hu,ha,_⟩ :=
    chain_of_miss_ratios (by omega) hsize hA hb hbM hbound htop hend hcard hnest miss
  change a = c at he
  rw [he] at ha
  have hs : 2*s < m := by
    apply (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
    rw [two_mul,pow_add]
    exact lt_of_le_of_lt (Nat.mul_le_mul_left _ hpow) hsize
  have hdm : 2*d ≤ m := (Nat.mul_le_mul_left 2 (run_le c s)).trans hs.le
  have hM : 7 ≤ 2^m := by
    have hd : 35 ≤ d := by nlinarith only [hL,hT]
    have hh := Nat.lt_two_pow_self (n := m)
    omega
  have hp (i : ℕ) (hi : i ≤ s) : 7 < u i ∧ (u i).Prime :=
    ⟨hM.trans_lt (hu i hi).1,(hu i hi).2.2⟩
  have hprime (j : ℕ) (hj : j ≤ d) : (1 + 2^j * (b-1)).Prime := by
    rw [← hb', ← run_value hp ha j hj]
    exact (hu _ (Nat.sub_le _ _)).2.2
  have htop' : b < (2^m)^2 := hb' ▸ (hu s le_rfl).2.1
  exact (margin hbw ho hprime hT hL hdm hcost hbM htop').not_ge hsmall

/-- For every fixed K the length threshold is quadratic in K. -/
theorem pure_margin {K m s D A : ℕ} (hK : 1 ≤ K)
    (hs : 524288*K^2 ≤ s) (hm : m ≤ 4*K*s)
    (hpow : 2^s ≤ D) (hsize : 2^s*D < 2^m) (hA : A < D)
    (hb : b.Prime) (hbM : 2^m < b)
    (hbound : D*b < (2^m)^2+2^m) (htop : D*b-A < (2^m)^2)
    (hbw : b-1 = 2^v*w) (ho : Odd w) (hsmall : 8192*K*w ≤ (24576*K+1)*s) :
    let X := fun i : ℕ => (fun x => x - Nat.gcd D x)^[i] A
    let R := (Finset.Iic s).image X
    let c := fun i : ℕ => Nat.gcd D (X (i+1)) / Nat.gcd D (X i)
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    (∀ i < s, c i = 2) → Covered D (2^m) b R := by
  intro X R c hend hcard hnest hall
  have hr (i : ℕ) (hi : i ≤ s) : run c i = i := by
    induction i with
    | zero => rfl
    | succ i ih => rw [run,ite_eq_left (hall i hi),ih (by omega)]
  apply cover_margin (T := 8*K) hpow hsize hA hb hbM hbound htop hbw ho hend hcard hnest
  · omega
  · change 8192*(8*K)^2 ≤ run c s
    rw [hr s le_rfl]
    nlinarith only [hs]
  · change 2*m ≤ 8*K*run c s
    rw [hr s le_rfl]
    nlinarith only [hm]
  · change 1024*(8*K)*w ≤ (3072*(8*K)+1)*run c s
    rw [hr s le_rfl]
    nlinarith only [hsmall]

#print axioms cover_margin
#print axioms pure_margin
end OrbitChain.Window
