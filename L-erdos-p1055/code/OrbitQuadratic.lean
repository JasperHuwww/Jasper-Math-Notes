import OrbitWindow

/- A second positive shift in the large-quotient case. -/
namespace OrbitChain.Window
open Contact

variable {b v w L E u t k r T : ℕ}

theorem scale (ht : 128 < t) :
    ∃ j : ℕ, 2 ≤ j ∧ 8*(2^j)^2 ≤ t-1 ∧ t-1 < 32*(2^j)^2 := by
  have hex : ∃ j : ℕ, t-1 < 32*(2^j)^2 := by
    refine ⟨t, ?_⟩
    have := Nat.lt_two_pow_self (n := t)
    have := Nat.le_mul_of_pos_left (2^t) (Nat.two_pow_pos t)
    rw [sq]; omega
  let j := Nat.find hex
  have hh : t-1 < 32*(2^j)^2 := Nat.find_spec hex
  have hj : 2 ≤ j := by
    by_contra! h
    have : j = 0 ∨ j = 1 := by omega
    rcases this with h|h <;> rw [h] at hh <;> omega
  have hlo := Nat.find_min hex (show j-1 < j by omega)
  refine ⟨j,hj,?_,hh⟩
  rw [show 2^j = 2^(j-1)*2 by rw [← pow_succ,Nat.sub_add_cancel (by omega)]]
  nlinarith

theorem jump_bounds {x D : ℕ} (hD : 4 ≤ D) (h1 : 8*D^2 ≤ t-1)
    (h2 : t-1 < 32*D^2) (h3 : L ≤ (t-1)*x) (h4 : (t-1)*x < L+4*E)
    (hl : 512*D*E ≤ L) (hx : 0 < x) :
    D*x ≤ L ∧ 8*D*E ≤ (D-2)*(D*x) ∧ 4*((D-2)*(D*x)) ≤ L := by
  have ha := Nat.mul_le_mul_right x h1
  have hb := Nat.mul_lt_mul_of_pos_right h2 hx
  have hh := Nat.mul_le_mul_right E hD
  have hD1 := Nat.mul_le_mul_right (D*x) (show 2 ≤ D by omega)
  have he : (D-2)*(D*x) = D^2*x-2*(D*x) := by
    rw [Nat.sub_mul, ← Nat.mul_assoc, sq]
  have hc : 4*(D*x) ≤ D^2*x := by
    rw [sq,Nat.mul_assoc]
    exact Nat.mul_le_mul_right _ hD
  have he1 : 8*(D^2*x) ≤ (t-1)*x := by rw [← Nat.mul_assoc]; exact ha
  have he2 : (t-1)*x < 32*(D^2*x) := by rw [← Nat.mul_assoc]; exact hb
  rw [Nat.mul_assoc 512] at hl
  rw [Nat.mul_assoc 8]
  omega

theorem quadratic_jump (hb : b-1 = 2^v*w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hb' : 8*L < b) (hw : w = 2*u+1) (hu : L < u) (hu' : u ≤ L+E)
    (ht : 128 < t) (ho : Odd t) (ht' : t ≤ T^2)
    (hL : 512*T*E ≤ L) (hE : 8*L ≤ 2^E)
    (hr : r ≤ E) (hv : v = t*u+r)
    (hk : 4 ≤ k) (hlo : 2*L ≤ (t-1)*2^k) (hhi : (t-1)*2^k < 2*(L+4*E)) : False := by
  obtain ⟨j,hj,h1,h2⟩ := scale ht
  let D := 2^j
  let x := 2^(k-1)
  have hd : 4 ≤ D := Nat.pow_le_pow_right (by decide : 0 < 2) hj
  have hfirst : 8*D^2 ≤ t := le_trans h1 (Nat.sub_le _ _)
  have hdT : D ≤ T := by nlinarith only [hfirst,ht']
  have hdt : D ≤ t := by nlinarith only [hfirst,hd]
  have hl := (Nat.mul_le_mul_right E (Nat.mul_le_mul_left 512 hdT)).trans hL
  have hpow : 2^k = x*2 := by unfold x; rw [← pow_succ,Nat.sub_add_cancel (by omega)]
  rw [hpow, ← Nat.mul_assoc] at hlo hhi
  have ha : L ≤ (t-1)*x := by omega
  have hb1 : (t-1)*x < L+4*E := by omega
  obtain ⟨hx,hy,hz⟩ := jump_bounds hd h1 h2 ha hb1 hl (Nat.two_pow_pos (k-1))
  rw [Nat.mul_assoc 8] at hy
  let n := j+(k-1)
  have hn : 2^n = D*x := pow_add 2 j (k-1)
  have hpos := Nat.two_pow_pos n
  have hnE : n < E := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp (by omega)
  have he : Even (t+1-D) := by
    have hh := Nat.odd_iff.mp ho
    have hd2 : 2 ∣ D := Nat.pow_dvd_pow 2 (show 1 ≤ j by omega)
    rw [Nat.even_iff]; omega
  have hu0 := Nat.mul_le_mul_right E hd
  rw [Nat.mul_assoc 512] at hl
  have heq : (t+1-D)*(u+D*x) + D*u + (D-2)*(D*x) =
      t*u+u + D*((t-1)*x) := by
    have h5 : t+1 = (t+1-D)+D := by omega
    have h6 : t = t-1+1 := by omega
    have h7 : D = D-2+2 := by omega
    nlinarith only [congrArg (fun z => z*(u+D*x)) h5,
      congrArg (fun z => D*(z*x)) h6, congrArg (fun z => z*(D*x)) h7]
  have hw1 := Nat.mul_le_mul_left D hu.le
  have hw2 := Nat.mul_le_mul_left D hu'
  have hw3 := Nat.mul_le_mul_left D ha
  have hw4 := Nat.mul_le_mul_left D hb1.le
  rw [Nat.mul_add] at hw2 hw4
  rw [show D*(4*E) = 4*(D*E) by ring] at hw4
  apply plus_slot hb hprime hu (by omega) hb' hw (k := n) (by unfold n;omega)
    (by omega) (Or.inr he)
  · rw [hn]; omega
  · rw [hn]; omega

theorem scale_improvement (hb : b-1 = 2^v*w) (ho : Odd w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hb' : 8*L < b) (hL : 35 ≤ L) (hT : 16 ≤ T) (hT' : T^2 ≤ E)
    (hsize : 512*T*E ≤ L) (hE : 8*L ≤ 2^E)
    (hv : L+2*E ≤ v) (hv' : v ≤ T^2*L) :
    2*(L+E)+1 < w := by
  by_contra! hsmall
  have hbig := Nat.mul_le_mul_right E (show 8192 ≤ 512*T by omega)
  obtain ⟨u,t,r,hw,hu,hub,ht,htu,hr,htv⟩ :=
    narrow_window hb ho hprime hb' hL (by omega : 128*E ≤ L) hv hv' hsmall
  by_cases h : t ≤ 128
  · have hh := Nat.mul_le_mul_right E (show 64*t ≤ 8192 by omega)
    exact exclude_window hb hprime hb' hw hu hub ht (htu.trans hT') (by omega) hE hr htv
  obtain ⟨_,hot,k,hk,_,hlo,hhi⟩ :=
    necessary_jump hb hprime hb' hw hu hub ht (htu.trans hT') (by omega) hE hr htv
  exact quadratic_jump hb hprime hb' hw hu hub (by omega) hot htu hsize hE hr htv hk hlo hhi

theorem pow_large (h : 32 ≤ E) : 8192*E^2 ≤ 2^E := by
  induction E, h using Nat.le_induction with
  | base => decide
  | succ E h ih =>
    rw [pow_succ 2]
    nlinarith

theorem scale_bound {m : ℕ} (hb : b-1 = 2^v*w) (ho : Odd w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hT : 16 ≤ T) (hL : 512*T^3 ≤ L)
    (hm : 2*L ≤ m) (hm' : 2*m ≤ T^2*L)
    (hlo : 2^m < b) (hhi : b < (2^m)^2) :
    (512*T+1)*L < 256*T*w := by
  let E := L/(512*T)
  have he : T^2 ≤ E := by
    apply (Nat.le_div_iff_mul_le (by omega : 0 < 512*T)).mpr
    exact (show T^2*(512*T) = 512*T^3 by ring).le.trans hL
  have he1 : 512*T*E ≤ L := Nat.mul_div_le _ _
  have he2 : L < 512*T*(E+1) := Nat.lt_mul_div_succ L (by omega : 0 < 512*T)
  have he3 : T ≤ E := by nlinarith only [hT,he]
  have he4 : 32 ≤ E := by nlinarith only [hT,he]
  have hbig := Nat.mul_le_mul_right E (show 8192 ≤ 512*T by omega)
  have hpow : 8*L ≤ 2^E := by
    apply le_trans _ (pow_large he4)
    have hh := Nat.mul_le_mul_right (E+1) he3
    nlinarith only [he4,he2,hh]
  have hlo' : 8*L < b := hpow.trans_lt
    ((Nat.pow_le_pow_right (by decide : 0 < 2) (show E ≤ m by omega)).trans_lt hlo)
  have hv : v ≤ T^2*L := by
    have hpos : 0 < w := by have := Nat.odd_iff.mp ho; omega
    have hh := Nat.le_mul_of_pos_right (2^v) hpos
    rw [← pow_mul,Nat.mul_comm m] at hhi
    have := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
      (show 2^v < 2^(2*m) by omega)
    omega
  have hl : 2*(L+E)+1 < w := by
    by_contra! hsmall
    have hw : w ≤ 2^E := by omega
    have hex : m ≤ v+E := by
      apply (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
      rw [pow_add]
      exact (show 2^m ≤ 2^v*w by omega).trans (Nat.mul_le_mul_left _ hw)
    exact (scale_improvement hb ho hprime hlo' (by omega) hT he he1 hpow
      (by omega) hv).not_ge hsmall
  have hh := Nat.mul_le_mul_left (256*T) (show 2*(L+E)+2 ≤ w by omega)
  nlinarith only [hh,he2]

/-- A moving-divisor test with a square bound on the ratio 2m/d. -/
theorem cover_quadratic {T m s D A : ℕ} (hT : 16 ≤ T)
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
    512*T^3 ≤ d → 2*m ≤ T^2*d → 256*T*w ≤ (512*T+1)*d →
    Covered D (2^m) b R := by
  intro X R c d hend hcard hnest hL hcost hsmall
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
    have hh := Nat.lt_two_pow_self (n := m)
    have h1 : 1 ≤ T^3 := Nat.pow_pos (by omega : 0 < T)
    omega
  have hp (i : ℕ) (hi : i ≤ s) : 7 < u i ∧ (u i).Prime :=
    ⟨hM.trans_lt (hu i hi).1,(hu i hi).2.2⟩
  have hprime (j : ℕ) (hj : j ≤ d) : (1 + 2^j * (b-1)).Prime := by
    rw [← hb', ← run_value hp ha j hj]
    exact (hu _ (Nat.sub_le _ _)).2.2
  have htop' : b < (2^m)^2 := hb' ▸ (hu s le_rfl).2.1
  exact (scale_bound hbw ho hprime hT hL hdm hcost hbM htop').not_ge hsmall

/-- In a pure word choose T = max(16,ceil(sqrt(8K))). -/
theorem pure_quadratic {K m s D A : ℕ} (hT : 16 ≤ T) (hTK : 8*K ≤ T^2)
    (hs : 512*T^3 ≤ s) (hm : m ≤ 4*K*s)
    (hpow : 2^s ≤ D) (hsize : 2^s*D < 2^m) (hA : A < D)
    (hb : b.Prime) (hbM : 2^m < b)
    (hbound : D*b < (2^m)^2+2^m) (htop : D*b-A < (2^m)^2)
    (hbw : b-1 = 2^v*w) (ho : Odd w) (hsmall : 256*T*w ≤ (512*T+1)*s) :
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
  apply cover_quadratic hT hpow hsize hA hb hbM hbound htop hbw ho hend hcard hnest
  · change 512*T^3 ≤ run c s
    rw [hr s le_rfl]
    exact hs
  · change 2*m ≤ T^2*run c s
    rw [hr s le_rfl]
    exact le_trans (show 2*m ≤ 8*K*s by nlinarith only [hm]) (Nat.mul_le_mul_right _ hTK)
  · change 256*T*w ≤ (512*T+1)*run c s
    rw [hr s le_rfl]
    exact hsmall

#print axioms quadratic_jump
#print axioms scale_bound
#print axioms cover_quadratic
#print axioms pure_quadratic
end OrbitChain.Window
