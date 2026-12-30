import OrbitMargin
import OrbitSection

/- A uniform two-neighbor obstruction for terminal doubling runs.
   With 2^i = 8y and w = 2u+1, the half differences at the two
   consecutive powers are u−4y and 8y−u−1. -/
namespace OrbitChain.Window
open Contact

variable {b v w L E u i y m t : ℕ}

def MissSlot (a v L : ℕ) := a < v ∨ v + L < a

theorem small_quotients
    (hy : 8*y+(L+2) < 2*u+1) (hz : 2*u+1+(L+2) < 16*y)
    (hi : 6 ≤ i) (hi' : i+4 ≤ E) (he : 128*E ≤ L)
    (hv : 2*L ≤ v+E) (hv' : v < 16*L)
    (ht : Odd t) (htl : t*u < v) (htu : v+L < (t+1)*u)
    (a : ∀ n : ℕ, Odd n → MissSlot (n*(u-4*y)) (v+i) L)
    (b : ∀ n : ℕ, Odd n → MissSlot (n*(8*y-u-1)) (v+(i+1)) L)
    (c : ∀ n : ℕ, Odd n → MissSlot (n*(u-2*y)) (v+(i-1)) L)
    (d : ∀ n : ℕ, Odd n → MissSlot (n*(u-y)) (v+(i-2)) L)
    (e : ∀ n : ℕ, Even n → MissSlot (n*(u+4*y)) (v+i) L)
    (f : ∀ n : ℕ, Even n → MissSlot (n*(u+2*y)) (v+(i-1)) L)
    (g : ∀ n : ℕ, Even n → MissSlot (n*(u+y)) (v+(i-2)) L) :
    29*L < 17*u+29*E := by
  have ht' : t < 11 := by
    by_contra! h
    have := Nat.mul_le_mul_right u h
    omega
  rw [Nat.odd_iff] at ht
  have heq : t = 1 ∨ t = 3 ∨ t = 5 ∨ t = 7 ∨ t = 9 := by omega
  rcases heq with rfl|rfl|rfl|rfl|rfl
  · have a5 := a 5 (by decide)
    have b5 := b 5 (by decide)
    unfold MissSlot at a5 b5
    omega
  · have e2 := e 2 (by decide)
    have b13 := b 13 (by decide)
    have a11 := a 11 (by decide)
    have b9 := b 9 (by decide)
    unfold MissSlot at e2 b13 a11 b9
    omega
  · have f4 := f 4 (by decide)
    have d7 := d 7 (by decide)
    unfold MissSlot at f4 d7
    omega
  · have d9 := d 9 (by decide)
    have a27 := a 27 (by decide)
    unfold MissSlot at d9 a27
    omega
  · have g8 := g 8 (by decide)
    have a27 := a 27 (by decide)
    have e6 := e 6 (by decide)
    have b31 := b 31 (by decide)
    have a29 := a 29 (by decide)
    have c15 := c 15 (by decide)
    unfold MissSlot at g8 a27 e6 b31 a29 c15
    omega

theorem power_tests (hb : b-1 = 2^v*w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hL : 35 ≤ L) (hb' : 16*L < b) (h5 : w%8 = 5)
    (hw : 2*L+5 ≤ w) (hw' : w ≤ 4*L+1)
    (hi : 3 ≤ i) (hi' : 2^i ≤ 8*L) :
    (∀ n : ℕ, Odd n → MissSlot (n*((w-2^i+(2^i-w))/2)) (v+i) L) ∧
    (∀ n : ℕ, Even n → MissSlot (n*((w+2^i)/2)) (v+i) L) := by
  have hx := Nat.two_pow_pos i
  let q := w-2^i+(2^i-w)
  have hd : 8 ∣ 2^i := Nat.pow_dvd_pow 2 hi
  have h8 := Nat.dvd_iff_mod_eq_zero.mp hd
  have he : w ≡ 2^i [MOD q] := by
    unfold q
    rcases le_total w (2^i) with h|h
    · rw [Nat.sub_eq_zero_of_le h,zero_add]
      exact (Nat.modEq_iff_dvd' h).mpr (dvd_refl _)
    · rw [Nat.sub_eq_zero_of_le h,add_zero]
      exact ((Nat.modEq_iff_dvd' h).mpr (dvd_refl _)).symm
  constructor
  · intro n hn
    change MissSlot (n*(q/2)) (v+i) L
    unfold MissSlot
    by_contra! h
    apply difference_hit hb hprime hL (by omega) (by unfold q; omega) (by unfold q; omega)
      (Nat.odd_iff.mpr (by unfold q; omega)) (by unfold Plus q; omega) he hn h.1 (by omega)
  · intro n hn
    unfold MissSlot
    by_contra! h
    have hp := plus_prime hb hprime (q := w+2^i) (by omega) (by omega)
      (by nlinarith) (Nat.odd_iff.mpr (by omega)) (i := i) rfl
    apply plus_hit hb hprime hp (by omega) (by omega) (i := i) rfl (Or.inr hn)
      (j := n*((w+2^i)/2)-(v+i)) (by omega) (by omega)

theorem bound_58 (hb : b-1 = 2^v*w) (ho : Odd w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hL : 35 ≤ L) (hm : 2*L ≤ m) (hm' : 2*m ≤ 16*L)
    (hE : 16 ≤ E) (hsize : 128*E ≤ L) (hpow : 64*L ≤ 2^E)
    (hlo : 2^m < b) (hhi : b < (2^m)^2) : 58*L < 17*w+58*E := by
  by_contra! hsmall
  obtain ⟨h5,ht,i,hi,h1,h2⟩ :=
    near_four hb ho hprime hL hm (hm'.trans (Nat.mul_le_mul_right L hE))
      (by omega : 64*E ≤ L) (by omega) hlo hhi (by omega)
  have hb' : 16*L < b := (show 16*L ≤ 2^E by omega).trans_lt
    ((Nat.pow_le_pow_right (by decide : 0 < 2) (show E ≤ m by omega)).trans_lt hlo)
  have hw := odd_part_lower (by omega : 37 < b) hL hb ho hprime
  have hv : 2*L ≤ v+E := by
    refine hm.trans ?_
    apply (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
    rw [pow_add]
    exact (show 2^m ≤ 2^v*w by omega).trans (Nat.mul_le_mul_left _ (by omega))
  have hv' : v < 16*L := by
    apply lt_of_lt_of_le _ hm'
    have hh := Nat.le_mul_of_pos_right (2^v) (show 0 < w by omega)
    rw [← pow_mul,Nat.mul_comm m] at hhi
    exact (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp (by omega)
  rw [pow_succ] at h2
  have hi6 : 6 ≤ i := by
    by_contra! h
    have := Nat.pow_le_pow_right (by decide : 0 < 2) (show i ≤ 5 by omega)
    omega
  have hiE : i+4 ≤ E := by
    apply (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
    rw [pow_add]
    omega
  obtain ⟨u,hu⟩ := ho
  have hr := remainder_wide hb hprime (by omega) (by omega) (by omega) hu
    (Nat.odd_iff.mpr (by omega)) hL
  let t := v/u
  rw [show w/2 = u by omega] at ht
  change Odd t at ht
  have hvu : v=t*u+v%u := by rw [Nat.mul_comm t]; exact (Nat.div_add_mod v u).symm
  have htu : v+L < (t+1)*u := by rw [Nat.add_mul,one_mul]; omega
  let y := 2^(i-3)
  have h3 : 2^(i-2) = 2*y := by
    rw [show i-2=i-3+1 by omega,pow_succ,Nat.mul_comm]
  have h4 : 2^(i-1) = 4*y := by rw [show i-1=i-2+1 by omega,pow_succ,h3]; omega
  have h8 : 2^i = 8*y := by
    have hx : 2^i = 2^(i-1)*2 := by rw [← pow_succ,Nat.sub_add_cancel (by omega)]
    omega
  have hh (k : ℕ) (hk : 3 ≤ k) (hk' : 2^k ≤ 8*L) :=
    power_tests hb hprime hL hb' h5 hw (by omega) hk hk'
  obtain ⟨a,e⟩ := hh i hi (by omega)
  have b1 := (hh (i+1) (by omega) (by rw [pow_succ]; omega)).1
  obtain ⟨c,f⟩ := hh (i-1) (by omega) (by omega)
  obtain ⟨d,g⟩ := hh (i-2) (by omega) (by omega)
  rw [show (w-2^i+(2^i-w))/2=u-4*y by omega] at a
  rw [pow_succ,show (w-2^i*2+(2^i*2-w))/2=8*y-u-1 by omega] at b1
  rw [show (w-2^(i-1)+(2^(i-1)-w))/2=u-2*y by omega] at c
  rw [show (w-2^(i-2)+(2^(i-2)-w))/2=u-y by omega] at d
  rw [show (w+2^i)/2=u+4*y by omega] at e
  rw [show (w+2^(i-1))/2=u+2*y by omega] at f
  rw [show (w+2^(i-2))/2=u+y by omega] at g
  have h := small_quotients (by omega) (by omega) hi6 hiE hsize hv hv' ht
    (by omega) htu a b1 c d e f g
  omega

def slack (n : ℕ) := Nat.log 2 n + 7

theorem slack_ok (hL : 4096 ≤ L) :
    16 ≤ slack L ∧ 128*slack L ≤ L ∧ 64*L ≤ 2^(slack L) := by
  have hn : 12 ≤ Nat.log 2 L :=
    (Nat.le_log_iff_pow_le (by decide : 1 < 2) (by omega : L ≠ 0)).mpr hL
  have aux (n : ℕ) (h : 12 ≤ n) : 128*(n+7) ≤ 2^n := by
    induction n, h using Nat.le_induction with
    | base => decide
    | succ k hk ih => rw [pow_succ]; omega
  unfold slack
  refine ⟨by omega,(aux _ hn).trans (Nat.pow_log_le_self _ (by omega)),?_⟩
  have h := Nat.lt_pow_succ_log_self (by decide : 1 < 2) L
  rw [pow_succ] at h
  rw [pow_add]
  omega

open OrbitChain.Period

/-- An interior vertex is determined by the terminal b and the remaining ratios. -/
theorem cover_58 {s D A : ℕ} (hi : i ≤ s)
    (hpow : 2^s ≤ D) (hsize : 2^s*D < 2^m) (hA : A < D)
    (hb : b.Prime) (hbM : 2^m < b)
    (hbound : D*b < (2^m)^2+2^m) (htop : D*b-A < (2^m)^2) :
    let X := fun j : ℕ => (fun x => x - Nat.gcd D x)^[j] A
    let R := (Finset.Iic s).image X
    let a := fun j : ℕ => Nat.gcd D (X (j+1)) / Nat.gcd D (X j)
    let L := run a i
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    4096 ≤ L → m ≤ 8*L →
    productAt a i (s-i) * b - offsetAt a i (s-i) - 1 = 2^v*w →
    Odd w → 17*w+58*slack L ≤ 58*L → Covered D (2^m) b R := by
  intro X R a L hend hcard hnest hL hcost hbw ho hsmall
  by_contra miss
  obtain ⟨U,c,he,_,hb',hu,ha,_⟩ :=
    chain_of_miss_ratios (by omega) hsize hA hb hbM hbound htop hend hcard hnest miss
  change c = a at he
  rw [he] at ha
  have hs : 2*s < m := by
    apply (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
    rw [two_mul,pow_add]
    exact lt_of_le_of_lt (Nat.mul_le_mul_left _ hpow) hsize
  have hli : L ≤ i := run_le a i
  have hM : 7 ≤ 2^m := by have := Nat.lt_two_pow_self (n := m); omega
  have hp (j : ℕ) (hj : j ≤ i) : 7 < U j ∧ (U j).Prime :=
    ⟨hM.trans_lt (hu j (hj.trans hi)).1,(hu j (hj.trans hi)).2.2⟩
  have hprime (j : ℕ) (hj : j ≤ L) : (1 + 2^j*(U i - 1)).Prime := by
    rw [← run_value hp (fun t ht => ha t (ht.trans_le hi)) j hj]
    exact (hp _ (Nat.sub_le _ _)).2
  have hsec := section_eq (fun j hj => (ha j hj).2.2)
    (i := i) (t := s-i) (by omega)
  rw [Nat.add_sub_of_le hi, hb'] at hsec
  rw [← hsec,Nat.add_sub_cancel] at hbw
  obtain ⟨hE,hEl,hEp⟩ := slack_ok hL
  exact (bound_58 hbw ho hprime (by omega) (by omega : 2*L ≤ m) (by omega)
    hE hEl hEp (hu i hi).1 (hu i hi).2.1).not_ge hsmall

theorem pure_58 {s D A K : ℕ} (hK : K ≤ 2) (hm : m ≤ 4*K*s)
    (hs : 4096 ≤ s) (hpow : 2^s ≤ D) (hsize : 2^s*D < 2^m) (hA : A < D)
    (hb : b.Prime) (hbM : 2^m < b)
    (hbound : D*b < (2^m)^2+2^m) (htop : D*b-A < (2^m)^2)
    (hbw : b-1 = 2^v*w) (ho : Odd w) (hsmall : 17*w+58*slack s ≤ 58*s) :
    let X := fun i : ℕ => (fun x => x - Nat.gcd D x)^[i] A
    let R := (Finset.Iic s).image X
    let a := fun i : ℕ => Nat.gcd D (X (i+1)) / Nat.gcd D (X i)
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    (∀ i < s, a i = 2) → Covered D (2^m) b R := by
  intro X R a hend hcard hnest hall
  have hr (i : ℕ) (hi : i ≤ s) : run a i = i := by
    induction i with
    | zero => rfl
    | succ i ih => rw [run,ite_eq_left (hall i hi),ih (by omega)]
  have he := cover_58 (v := v) (w := w) (le_refl s) hpow hsize hA hb hbM hbound htop
    hend hcard hnest
  change 4096 ≤ run a s → m ≤ 8*run a s →
    productAt a s (s-s)*b-offsetAt a s (s-s)-1 = 2^v*w →
    Odd w → 17*w+58*slack (run a s) ≤ 58*run a s → Covered D (2^m) b R at he
  rw [hr s le_rfl] at he
  refine he hs (hm.trans (Nat.mul_le_mul_right s (by omega))) ?_ ho hsmall
  simpa [productAt,offsetAt] using hbw

#print axioms small_quotients
#print axioms power_tests
#print axioms bound_58
#print axioms slack_ok
#print axioms cover_58
#print axioms pure_58
end OrbitChain.Window
