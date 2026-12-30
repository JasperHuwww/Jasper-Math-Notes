import OrbitSigns

/- Forcing an Euler exponent into the actual interval [v,v+L]. -/
namespace OrbitChain.Window
open Contact

variable {b v w L E u t k r : ℕ}

theorem dyadic {a X : ℕ} (hap : 0 < a) (ha : a ≤ E)
    (hl : 16*E ≤ X) (hu : 2*X ≤ 2^E) :
    ∃ k : ℕ, 4 ≤ k ∧ k+1 ≤ E ∧ X ≤ a*2^k ∧ a*2^k < 2*X := by
  have hex : ∃ k : ℕ, X ≤ a*2^k :=
    ⟨E, (show X ≤ 2^E by omega).trans (Nat.le_mul_of_pos_left _ hap)⟩
  let k := Nat.find hex
  have hk : X ≤ a*2^k := Nat.find_spec hex
  have h4 : 4 ≤ k := by
    by_contra! h
    have := Nat.mul_le_mul_left a (Nat.pow_le_pow_right (by decide : 0 < 2) (show k ≤ 3 by omega))
    omega
  have h2 : a*2^k < 2*X := by
    have hh := Nat.find_min hex (show k-1 < k from by omega)
    rw [show 2^k = 2^(k-1)*2 by rw [← pow_succ, Nat.sub_add_cancel (by omega)], ← Nat.mul_assoc]
    omega
  have he := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
    (lt_of_le_of_lt (Nat.le_mul_of_pos_left (2^k) hap) (h2.trans_le hu))
  exact ⟨k,h4,he,hk,h2⟩

/-- If the positive shifts miss their interval at a jump of the power of
    two, a negative shift lands strictly inside the other interval. -/
theorem dyadic_gap (ht : 3 ≤ t) (ho : Odd t)
    (hL : 64*t*E ≤ L) (hk : 4 ≤ k) (hk' : k+1 ≤ E)
    (hlo : 2*L ≤ (t-1)*2^k) (hhi : (t-1)*2^k < 2*(L+4*E)) :
    ∃ i : ℕ, 2 ≤ i ∧ i+1 ≤ E ∧ 2^i ≤ L ∧
      L+2*E ≤ (t+2)*2^i ∧ (t+2)*2^i ≤ 2*L-2*E := by
  have hbig := Nat.mul_le_mul_right E (show 192 ≤ 64*t by omega)
  rcases Nat.eq_or_lt_of_le ht with h|h
  · subst t
    refine ⟨k-2, by omega, by omega, ?_⟩
    rw [show 2^k = 2^(k-2)*4 by
      rw [show (4:ℕ) = 2^2 by decide, ← pow_add,Nat.sub_add_cancel (by omega)]] at hlo hhi
    omega
  · have hh := Nat.odd_iff.mp ho
    have h5 : 5 ≤ t := by omega
    let x := 2^(k-1)
    have hpow : 2^k = x*2 := by unfold x; rw [← pow_succ,Nat.sub_add_cancel (by omega)]
    rw [hpow,← Nat.mul_assoc] at hlo hhi
    have hx : 64*E ≤ x := by
      by_contra! h'
      have hi := Nat.mul_lt_mul_of_pos_left h' (show 0 < t-1 by omega)
      have hn : (t-1)*(64*E) ≤ 64*t*E := by
        rw [show 64*t*E = t*(64*E) by ring]
        exact Nat.mul_le_mul_right _ (by omega)
      omega
    have h4 := Nat.mul_le_mul_right x (show 4 ≤ t-1 by omega)
    have he : (t+2)*x = (t-1)*x+3*x := by rw [← Nat.add_mul,show t-1+3 = t+2 by omega]
    refine ⟨k-1, by omega, by omega, ?_⟩
    change x ≤ L ∧ L+2*E ≤ (t+2)*x ∧ (t+2)*x ≤ 2*L-2*E
    omega

theorem necessary_jump (hb : b-1 = 2^v*w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hb' : 8*L < b) (hw : w = 2*u+1) (hu : L < u) (hu' : u ≤ L+E)
    (ht : 2 ≤ t) (ht' : t ≤ E) (hL : 128*E ≤ L) (hE : 8*L ≤ 2^E)
    (hr : r ≤ E) (hv : v = t*u+r) :
    ¬Plus w ∧ Odd t ∧ ∃ k, 4 ≤ k ∧ k+1 ≤ E ∧ 2*L ≤ (t-1)*2^k ∧ (t-1)*2^k < 2*(L+4*E) := by
  have hub : 2*u ≤ 3*L := by omega
  by_cases h : Plus w ∨ Even t
  · exfalso
    obtain ⟨k,hk,hk',hlo,hhi⟩ := dyadic (a := t) (X := 16*E) (by omega)
      ht' (by omega) (by omega)
    have h2 := Nat.le_mul_of_pos_left (2^k) (show 0 < t by omega)
    apply plus_slot hb hprime hu hub hb' hw (k := k) (by omega) (by omega) h
    · rw [Nat.mul_add]; omega
    · rw [Nat.mul_add]; omega
  push Not at h
  have ho := h.2
  have hh := Nat.odd_iff.mp ho
  have h3 : 3 ≤ t := by omega
  obtain ⟨k,hk,hk',hlo,hhi⟩ := dyadic (a := t-1) (X := L+4*E) (by omega)
    (E := E) (by omega) (by omega) (by omega)
  have h2 := Nat.mul_le_mul_right (2^k) (show 2 ≤ t-1 by omega)
  by_cases hmid : (t-1)*2^k < 2*L
  · exfalso
    have he : Even (t-1) := Nat.even_iff.mpr (by omega)
    have hu0 := Nat.le_mul_of_pos_left u (show 0 < t by omega)
    apply plus_slot hb hprime hu hub hb' hw (k := k) (by omega) (by omega) (Or.inr he)
    · rw [Nat.mul_add,Nat.sub_mul,one_mul]; omega
    · rw [Nat.mul_add,Nat.sub_mul,one_mul]; omega
  exact ⟨h.1,ho,k,hk,hk',by omega,hhi⟩

theorem exclude_window (hb : b-1 = 2^v*w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hb' : 8*L < b) (hw : w = 2*u+1) (hu : L < u) (hu' : u ≤ L+E)
    (ht : 2 ≤ t) (ht' : t ≤ E) (hL : 64*t*E ≤ L) (hE : 8*L ≤ 2^E)
    (hr : r ≤ E) (hv : v = t*u+r) : False := by
  have hbig := Nat.mul_le_mul_right E (show 128 ≤ 64*t by omega)
  have hub : 2*u ≤ 3*L := by omega
  obtain ⟨hn,ho,k,hk,hk',hmid,hhi⟩ :=
    necessary_jump hb hprime hb' hw hu hu' ht ht' (by omega) hE hr hv
  have hh := Nat.odd_iff.mp ho
  have h3 : 3 ≤ t := by omega
  obtain ⟨i,hi,hi',hpow,hlo',hhi'⟩ := dyadic_gap h3 ho hL hk hk' (by omega) hhi
  have ht2 : Odd (t+2) := Nat.odd_iff.mpr (by omega)
  apply minus_slot hb hprime hu hub hb' hw hi hpow hn ht2
  · rw [Nat.mul_sub,Nat.add_mul]; omega
  · rw [Nat.mul_sub,Nat.add_mul]; omega

theorem odd_successor_wide (hb : b-1 = 2^v*w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hb' : 8*L < b) (hw : w = 2*u+1) (hu' : u < 2*L) (hL : 35 ≤ L) :
    Odd (u+1) := by
  obtain ⟨k,h,ho,he⟩ := Nat.exists_eq_two_pow_mul_odd (show u+1 ≠ 0 by omega)
  by_cases hk : k = 0
  · rw [hk,pow_zero,one_mul] at he
    rwa [he]
  have h2 := Nat.mul_le_mul_right h (Nat.pow_le_pow_right (by decide : 0 < 2)
    (show 1 ≤ k by omega))
  rw [pow_one] at h2
  by_cases hh : h = 1
  · rw [hh,mul_one] at he
    have hu := Nat.lt_two_pow_self (n := k)
    have hlen := one_block_length (show 37 < b by omega) hL (v := v) (k := k+1)
      (by rw [pow_succ,← he,hb,show (u+1)*2-1 = w by omega]) hprime
    omega
  obtain ⟨p,hp,hd⟩ := Nat.exists_prime_and_dvd hh
  have hp2 := hp.two_le
  have hpne : p ≠ 2 := fun he => ho.not_two_dvd_nat (he ▸ hd)
  have hdiv : p ∣ w+2^0 := by
    rw [show w+2^0 = 2*(u+1) by omega,he]
    exact dvd_mul_of_dvd_right (dvd_mul_of_dvd_right hd _) _
  have hle := Nat.le_of_dvd (show 0 < h by have := Nat.odd_iff.mp ho; omega) hd
  exact (backward_rough hb hprime hp (by omega) (by omega) (by omega) 0 hdiv).elim

theorem odd_successor (hb : b-1 = 2^v*w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hb' : 8*L < b) (hw : w = 2*u+1) (hu' : 2*u ≤ 3*L) (hL : 35 ≤ L) :
    Odd (u+1) :=
  odd_successor_wide hb hprime hb' hw (by omega) hL

theorem narrow_window {T : ℕ} (hb : b-1 = 2^v*w) (ho : Odd w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hb' : 8*L < b) (hL : 35 ≤ L)
    (hsize : 128*E ≤ L)
    (hv : L+2*E ≤ v) (hv' : v ≤ T*L) :
    w ≤ 2*(L+E)+1 → ∃ u t r, w = 2*u+1 ∧ L < u ∧ u ≤ L+E ∧ 2 ≤ t ∧
      t ≤ T ∧ r ≤ E ∧ v = t*u+r := by
  intro hsmall
  have hw0 := odd_part_lower (by omega : 37 < b) hL hb ho hprime
  obtain ⟨u,hw⟩ := ho
  have hu : L < u := by omega
  have hub : 2*u ≤ 3*L := by omega
  have hu1 := odd_successor hb hprime hb' hw hub hL
  obtain ⟨hr,hr'⟩ := remainder hb hprime hu hub hb' hw hu1 hL
  let t := v/u
  have ht : v = t*u + v%u := by rw [Nat.mul_comm t]; exact (Nat.div_add_mod v u).symm
  have ht2 : 2 ≤ t := by
    by_contra! h
    have hh := Nat.mul_le_mul_right u (show t ≤ 1 by omega)
    rw [one_mul] at hh
    omega
  have htu : t ≤ T := by
    apply Nat.le_of_mul_le_mul_right _ (show 0 < u by omega)
    exact (show t*u ≤ T*L by omega).trans (Nat.mul_le_mul_left T hu.le)
  exact ⟨u,t,v%u,hw,hu,by omega,ht2,htu,by omega,ht⟩

theorem improvement {T : ℕ} (hb : b-1 = 2^v*w) (ho : Odd w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hb' : 8*L < b) (hL : 35 ≤ L) (hT : 2 ≤ T) (hT' : T ≤ E)
    (hsize : 64*T*E ≤ L) (hE : 8*L ≤ 2^E)
    (hv : L+2*E ≤ v) (hv' : v ≤ T*L) :
    2*(L+E)+1 < w := by
  by_contra! hsmall
  have hbig := Nat.mul_le_mul_right E (show 128 ≤ 64*T by omega)
  obtain ⟨u,t,r,hw,hu,hub,ht,htu,hr,htv⟩ :=
    narrow_window hb ho hprime hb' hL (by omega : 128*E ≤ L) hv hv' hsmall
  exact exclude_window hb hprime hb' hw hu hub ht (htu.trans hT')
    ((Nat.mul_le_mul_right E (Nat.mul_le_mul_left 64 htu)).trans hsize) hE hr htv

theorem pow_lower (h : 4 ≤ E) : E^2 ≤ 2^E := by
  induction E, h using Nat.le_induction with
  | base => decide
  | succ E h ih =>
    rw [pow_succ 2]
    nlinarith

theorem terminal_bound {T m : ℕ} (hb : b-1 = 2^v*w) (ho : Odd w)
    (hprime : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hT : 2 ≤ T) (hL : 65536*T^2 ≤ L)
    (hm : 2*L ≤ m) (hm' : 2*m ≤ T*L)
    (hlo : 2^m < b) (hhi : b < (2^m)^2) :
    (64*T+1)*L < 32*T*w := by
  let E := L/(64*T)
  have he : 1024*T ≤ E := by
    apply (Nat.le_div_iff_mul_le (by omega : 0 < 64*T)).mpr
    exact (show 1024*T*(64*T) = 65536*T^2 by ring).le.trans hL
  have he1 : 64*T*E ≤ L := Nat.mul_div_le _ _
  have he2 : L < 64*T*(E+1) := Nat.lt_mul_div_succ L (by omega : 0 < 64*T)
  have hbig := Nat.mul_le_mul_right E (show 128 ≤ 64*T by omega)
  have hpow : 8*L ≤ 2^E := by
    apply le_trans _ (pow_lower (by omega : 4 ≤ E))
    have hh := Nat.mul_le_mul_right E he
    nlinarith
  have hlo' : 8*L < b := hpow.trans_lt
    ((Nat.pow_le_pow_right (by decide : 0 < 2) (show E ≤ m by omega)).trans_lt hlo)
  have hv : v ≤ T*L := by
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
    exact (improvement hb ho hprime hlo' (by omega) hT (by omega : T ≤ E)
      he1 hpow (by omega) hv).not_ge hsmall
  have hh := Nat.mul_le_mul_left (32*T) (show 2*(L+E)+2 ≤ w by omega)
  nlinarith

/-- At fixed K, the odd part of b-1 must exceed (2+1/(256K))s
    on a pure doubling miss above the indicated threshold. -/
theorem pure_bound {K m s : ℕ} (hK : 1 ≤ K) (hs : 4194304*K^2 ≤ s)
    (hm : 2*s ≤ m) (hm' : m ≤ 4*K*s)
    (hlo : 2^m < b) (hhi : b < (2^m)^2)
    (hb : b-1 = 2^v*w) (ho : Odd w)
    (hprime : ∀ j ≤ s, (1+2^j*(b-1)).Prime) :
    (512*K+1)*s < 256*K*w := by
  have hL : 65536*(8*K)^2 ≤ s := (show 65536*(8*K)^2 = 4194304*K^2 by ring).le.trans hs
  have hcost : 2*m ≤ 8*K*s := by nlinarith
  have hh := terminal_bound hb ho hprime (by omega : 2 ≤ 8*K) hL hm hcost hlo hhi
  convert hh using 1 <;> ring

/-- The suffix length may be smaller than s. The condition on T uses m,
    not an assumption that all multipliers are 2. -/
theorem cover_window {T m s D A : ℕ} (hT : 2 ≤ T)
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
    65536*T^2 ≤ d → 2*m ≤ T*d → 32*T*w ≤ (64*T+1)*d →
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
    have h1 : 4 ≤ T^2 := by nlinarith
    omega
  have hp (i : ℕ) (hi : i ≤ s) : 7 < u i ∧ (u i).Prime :=
    ⟨hM.trans_lt (hu i hi).1,(hu i hi).2.2⟩
  have hprime (j : ℕ) (hj : j ≤ d) : (1 + 2^j * (b-1)).Prime := by
    rw [← hb', ← run_value hp ha j hj]
    exact (hu _ (Nat.sub_le _ _)).2.2
  have htop' : b < (2^m)^2 := hb' ▸ (hu s le_rfl).2.1
  exact (terminal_bound hbw ho hprime hT hL hdm hcost hbM htop').not_ge hsmall

#print axioms dyadic_gap
#print axioms exclude_window
#print axioms improvement
#print axioms terminal_bound
#print axioms pure_bound
#print axioms cover_window
end OrbitChain.Window
