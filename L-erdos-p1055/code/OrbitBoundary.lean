import OrbitGrowth

/- Boundary estimates in the absence of 28 consecutive doublings.
   The packed table has 143 entries of seven bits each. -/
namespace OrbitChain.Balance
open OrbitChain.Contact OrbitChain.Excursion

def weight (x : ℕ) : ℕ :=
  (10218633089263732904297650459256295609444278377270473053230534211211412122527417074586965085919460918141309706424201713288098067615766515480777740054834043085125513257357453189983806036138089521195339970203744887351912927662862835092285989364271153986929790461122156941533332961417401819291745521104384 / 128^x) % 128

def unit143 (x : ℕ) : Prop := x%11 ≠ 0 ∧ x%13 ≠ 0

instance (x : ℕ) : Decidable (unit143 x) := by unfold unit143; infer_instance

set_option maxHeartbeats 6000000 in
theorem weight_ok : ∀ i : Fin 143,
    let x := i.val
    let y := (2*x+142)%143
    let z := (32*x+142)%143
    weight x ≤ 108 ∧
    (unit143 x → x ≠ 1 → unit143 y → 4 + weight y ≤ weight x) ∧
    (unit143 x → unit143 z → 4 + weight z ≤ 37 + (if x=1 then 0 else weight x)) := by
  decide +kernel

variable {u w : ℕ → ℕ} {s i j e a r h b : ℕ} {l : ℕ → ℕ}

def value (x t : ℕ) := if x=1 then 4*t else weight x

theorem unit_of_prime {p : ℕ} (hp : 13 < p ∧ p.Prime) : unit143 (p%143) := by
  have hn (q : ℕ) (h : 2 ≤ q) (hl : q ≤ 13) : p%q ≠ 0 := by
    intro he
    rcases hp.2.eq_one_or_self_of_dvd q (Nat.dvd_iff_mod_eq_zero.mpr he) with h|h <;> omega
  have := hn 11 (by decide) (by decide)
  have := hn 13 (by decide) (by decide)
  unfold unit143
  omega

theorem value_step (hu : ∀ i ≤ s, 13 < u i ∧ (u i).Prime)
    (hr : ∀ i ≤ s, run w i ≤ 27) (hi : i < s)
    (he : u i + 1 = w i * u (i+1)) (hw : w i = 2 ∨ w i = 32) :
    4 + value (u i%143) (run w i) ≤
      (if w i=32 then 37 else 0) + value (u (i+1)%143) (run w (i+1)) := by
  let x := u (i+1)%143
  have hx : unit143 x := unit_of_prime (hu _ hi)
  have hy := unit_of_prime (hu i hi.le)
  obtain ⟨_,h2,h32⟩ := weight_ok ⟨x,Nat.mod_lt _ (by decide)⟩
  change 4 + value (u i%143) (run w i) ≤ _ + value x _
  rw [run]
  rcases hw with hh | hh
  · rw [hh] at he ⊢
    have hm : (2*x+142)%143 = u i%143 := by unfold x; omega
    by_cases hn : x = 1
    · have h : u i%143=1 := by rw [← hm,hn]
      simp [value,h,hn,Nat.mul_add,Nat.add_comm]
    · have h : u i%143 ≠ 1 := by unfold x at hn; omega
      rw [hm] at h2
      simpa [value,h,hn] using h2 hx hn hy
  · rw [hh] at he ⊢
    have hm : (32*x+142)%143 = u i%143 := by unfold x; omega
    rw [hm] at h32
    have hh' := h32 hx hy
    have hi' : value (u i%143) (run w i) ≤ weight (u i%143) := by
      unfold value
      split
      · rename_i h
        rw [h,show weight 1 = 108 by decide]
        have := hr i hi.le
        omega
      · exact le_rfl
    simp only [ite_eq_right (by decide : (32:ℕ)≠2)]
    exact le_trans (Nat.add_le_add_left hi' 4) (by simpa [value] using hh')

def count32 (w : ℕ → ℕ) (i n : ℕ) :=
  ∑ t ∈ Finset.range n, if w (i+t) = 32 then 1 else 0

theorem strip {n : ℕ} (hu : ∀ i ≤ s, 13 < u i ∧ (u i).Prime)
    (hr : ∀ i ≤ s, run w i ≤ 27) (hi : i+n ≤ s)
    (hw : ∀ t < n, u (i+t) + 1 = w (i+t) * u (i+t+1) ∧ (w (i+t)=2 ∨ w (i+t)=32)) :
    4*n ≤ 37*count32 w i n + 108 := by
  have ht : 4*n + value (u i%143) (run w i) ≤
      37*count32 w i n + value (u (i+n)%143) (run w (i+n)) := by
    induction n with
    | zero => simp [count32]
    | succ n ih =>
      have h := ih (by omega) (fun t ht => hw t (by omega))
      obtain ⟨he,hc⟩ := hw n (by omega)
      have := value_step hu hr (i := i+n) (by omega) he hc
      rw [show count32 w i (n+1) = count32 w i n + (if w (i+n)=32 then 1 else 0)
          from Finset.sum_range_succ _ _,← Nat.add_assoc i n 1]
      split_ifs at * <;> omega
  have hm : weight (u (i+n)%143) ≤ 108 := (weight_ok ⟨u (i+n)%143,Nat.mod_lt _ (by decide)⟩).1
  have := hr (i+n) hi
  unfold value at ht
  split_ifs at ht <;> omega

/-- The left and right strips have lengths 56 and 56+q in some order.
    If the binary portion is too short to trim, e is at most 114. -/
def Boundary (l : ℕ → ℕ) (h a r e b : ℕ) : Prop :=
  e ≤ 114 ∨ ∃ q v z : ℕ, q ≤ 27 ∧ e ≤ 115+q ∧
    4*56 ≤ 37*v+108 ∧ 4*(56+q) ≤ 37*z+108 ∧
    3*a+4*r+e+5*h+gaps l h+4*(v+z) ≤ b


theorem discounted (acc : Account l h a r e s b) (ends : Boundary l h a r e b) :
    ∃ x : ℕ, 161*e ≤ 321*x+19491 ∧ 3*a+4*r+e+5*h+gaps l h+4*x ≤ b := by
  rcases ends with hh'|⟨q,v,z,hq,hl,hv,hz,hb''⟩
  · have := acc.cost
    exact ⟨0,by omega,by omega⟩
  · refine ⟨v+z,?_,hb''⟩
    have : 4 ≤ v := by omega
    by_cases h : q = 27
    · have : 7 ≤ z := by omega
      omega
    by_cases h' : q ≤ 17
    · have : 4 ≤ z := by omega
      omega
    have : 6 ≤ z := by omega
    omega

theorem refined (test : Check l h 161 63) (acc : Account l h a r e s b)
    (ends : Boundary l h a r e b) :
    965*s ≤ 321*b+119186 ∧ (b < 3*s → s ≤ 59272) := by
  have hh := compression (by decide) test
  obtain ⟨x,hx,hb⟩ := discounted acc ends
  obtain ⟨ha,he,hs,hb'⟩ := acc
  constructor
  · omega
  · intro hm
    have : h + 2*r + 1 + 2*x ≤ e + gaps l h := by omega
    omega

theorem density_refined {x d : ℕ} (test : Check l h 161 63)
    (acc : Account l h a r e s b) (hx : 161*e ≤ 321*x+19491)
    (hd : d+x ≤ e + gaps l h) : 321*d ≤ 160*s+29794 := by
  have hh := compression (by decide) test
  obtain ⟨ha,he,hs,hb⟩ := acc
  omega

def Tested (w : ℕ → ℕ) (s : ℕ) : Prop :=
  (∃ (l : ℕ → ℕ) (h a r e b : ℕ), Check l h 161 63 ∧ Account l h a r e s b ∧
    Boundary l h a r e b ∧ 2^b ≤ ∏ i ∈ Finset.range s, w i) ∨
    ∃ i ≤ s, i ≤ run w i + 23 ∧ s ≤ i+23

theorem find_run {m : ℕ} (ht : Tested w s) (hs : 59273 ≤ s)
    (hm : m ≤ 4*s) (hb : 2^s * (∏ i ∈ Finset.range s, w i) < 2^m) :
    ∃ i ≤ s, i ≤ run w i + 23 ∧ s ≤ i+23 := by
  rcases ht with ⟨l,h,a,r,e,b,t,acc,ends,hprod⟩|hh
  · have hh := (Nat.mul_le_mul_left _ hprod).trans_lt hb
    rw [← pow_add] at hh
    have := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp hh
    have := (refined t acc ends).2 (by omega)
    omega
  · exact hh

theorem before_run (w : ℕ → ℕ) (i : ℕ) (hi : 0 < i - run w i) :
    w (i-run w i-1) ≠ 2 := by
  induction i with
  | zero => omega
  | succ i ih =>
    rw [run] at *
    split at hi
    · rename_i h
      rw [ite_eq_left h,Nat.succ_sub_succ_eq_sub]
      exact ih (by omega)
    · rename_i h
      rw [ite_eq_right h]
      simpa using h

theorem pay (p : Phases.Path s u w) (hi : i < s) {d : ℕ} (hd : d ≤ w i) :
    d*(u (i+1)-1) ≤ u i-1 := by
  obtain ⟨_,hl,he⟩ := p.ratios i hi
  apply (Nat.mul_le_mul_right _ hd).trans
  rw [Nat.mul_sub,Nat.mul_one,← he]
  omega

theorem prefix_cost (p : Phases.Path s u w) (hi : i ≤ s) :
    2^i*(u i-1) ≤ u 0-1 := by
  induction i with
  | zero => simp
  | succ i ih =>
    rw [pow_succ,Nat.mul_assoc]
    exact (Nat.mul_le_mul_left _ (pay p hi (p.ratios i hi).2.1)).trans (ih (by omega))

theorem extra (p : Phases.Path s u w) (hw : ∀ i < s, Allowed (w i))
    (hi : i+3 < s) (hne : w (i+2) ≠ 2) :
    128*(u (i+3)-1) ≤ u i-1 := by
  have h1 := classes p hw (i := i) (by omega)
  have h2 := classes p hw (i := i+2) hi
  have hv : 2*(u (i+2)-1) ≤ u (i+1)-1 := pay p (i := i+1) (by omega) (p.ratios _ (by omega)).2.1
  by_cases hh : w (i+2) = 32
  · have : 32*(u (i+3)-1) ≤ u (i+2)-1 := pay p (i := i+2) (by omega) hh.ge
    have := pay p (i := i) (by omega) (p.ratios _ (by omega)).2.1
    omega
  · have := Phases.two_phase p (i := i) (j := i+2) le_rfl hi
    have : 8*(u (i+3)-1) ≤ u (i+2)-1 := pay p (i := i+2) (by omega) (show 8 ≤ w (i+2) by omega)
    have := pay p (i := i) (by omega) (show 8 ≤ w i by omega)
    omega

theorem left_cost (p : Phases.Path s u w) (hw : ∀ i < s, Allowed (w i))
    (hi : i ≤ s) (hr : 0 < run w i) :
    2^(i + (if 3 ≤ i-run w i then 4 else 0)) * (u i-1) ≤ u 0-1 := by
  split
  · rename_i h
    let j := i-run w i-3
    have hj : j+3 = i-run w i := by unfold j; omega
    have hn : w (j+2) ≠ 2 := by
      rw [show j+2=i-run w i-1 by omega]
      exact before_run _ _ (by omega)
    have h1 := extra p hw (i := j) (by omega) hn
    rw [hj,run_value (s := i) (fun k hk => p.primes k (hk.trans hi))
        (fun k hk => p.ratios k (hk.trans_le hi)) (run w i) le_rfl,
        Nat.add_sub_cancel_left] at h1
    rw [show i+4=j+(7+run w i) by omega,pow_add,pow_add _ 7,
        Nat.mul_assoc,Nat.mul_assoc]
    exact (Nat.mul_le_mul_left _ h1).trans (prefix_cost p (by omega))
  · simpa using prefix_cost p hi

theorem ladder_bound {m : ℕ} (p : Phases.Path s u w) (hw : ∀ i < s, Allowed (w i))
    (hi : i ≤ s) (hr : 0 < run w i) (hl : i ≤ run w i+23) (hz : s ≤ i+23)
    (ht : u 0 < (2^m)^2) (hk : m ≤ 4*s) :
    u i - 1 < 2^(7*run w i+341) := by
  let d := i + (if 3 ≤ i-run w i then 4 else 0)
  have he : m*2 ≤ d+(7*run w i+341) := by
    unfold d
    split <;> omega
  have hh := Nat.pow_le_pow_right (by decide : 0 < 2) he
  rw [pow_mul,pow_add _ d] at hh
  have hc : 2^d * (u i-1) ≤ u 0-1 := left_cost p hw hi hr
  by_contra! h
  have := Nat.mul_le_mul_left (2^d) h
  omega

/-- Only the finite word test remains as a hypothesis on the ratios.
    The conclusion includes a necessary growth violation. -/
theorem obstruction {m : ℕ} (hm : 7 ≤ 2^m) (hs : 59273 ≤ s)
    (hs' : 2*s < m) (hk : m ≤ 4*s)
    (hu : ∀ i ≤ s, 2^m < u i ∧ u i < (2^m)^2 ∧ (u i).Prime)
    (hw : ∀ i < s, 2 ∣ w i ∧ 2 ≤ w i ∧ u i+1 = w i*u (i+1))
    (hprod : 2^s * (∏ i ∈ Finset.range s, w i) < 2^m)
    (hal : ∀ i < s, Allowed (w i)) (ht : Tested w s) :
    ∃ i ≤ s, let L := run w i
             i ≤ L+23 ∧ s ≤ i+23 ∧ s ≤ L+46 ∧ m ≤ 4*L+184 ∧
             Pure m L (u i) ∧ Miss (2^m) L (u i) ∧
             Ladder (u i-1) L ∧ u i - 1 < 2^(7*L+341) := by
  obtain ⟨i,hi,hl,hz⟩ := find_run ht hs hk hprod
  have p : Phases.Path s u w := by
    refine ⟨fun i hi => ⟨hm.trans_lt (hu i hi).1,(hu i hi).2.2⟩,hw,?_⟩
    intro t ht
    have := hal t ht
    unfold Allowed at this
    unfold Phases.Letter
    omega
  have hp := extract hm hs' hu hw hi (le_refl _)
  exact ⟨i,hi,hl,hz,by omega,by omega,hp,pure_miss hp,fun j hj => (hp.2 j hj).2.2,
    ladder_bound p hal hi (by omega) hl hz (hu 0 (Nat.zero_le _)).2.1 hk⟩

theorem cover341 {m D A y : ℕ} (hm : 7 ≤ 2^m) (hs : 59273 ≤ s)
    (hk : m ≤ 4*s) (hd : 2^s ≤ D) (hsize : 2^s*D < 2^m) (hA : A < D)
    (hy : y.Prime) (hy' : 2^m < y)
    (hb : D*y < (2^m)^2+2^m) (htop : D*y-A < (2^m)^2)
    (hg : ∀ L n : ℕ, s ≤ L+46 → L ≤ s → Ladder n L → 2^(7*L+341) ≤ n) :
    let X := fun j : ℕ => (fun x => x - Nat.gcd D x)^[j] A
    let V := (Finset.Iic s).image X
    let w := fun j : ℕ => Nat.gcd D (X (j+1)) / Nat.gcd D (X j)
    X s = 0 → V.card = s+1 →
    (∀ x ∈ V, ∀ z ∈ V, x < z → 2*Nat.gcd D z ∣ Nat.gcd D x) →
    (∀ i < s, Allowed (w i)) → Tested w s → Covered D (2^m) y V := by
  intro X V w hend hcard hnest hal ht
  by_contra miss
  obtain ⟨u,w',he,_,_,hu,hw,hprod⟩ :=
    chain_of_miss_ratios (by omega) hsize hA hy hy' hb htop hend hcard hnest miss
  change w' = w at he
  rw [he] at hw hprod
  have hs' : 2*s < m := by
    apply (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
    rw [two_mul,pow_add]
    exact lt_of_le_of_lt (Nat.mul_le_mul_left _ hd) hsize
  obtain ⟨i,hi,_,_,hL,_,_,_,hl,hsmall⟩ := obstruction hm hs hs' hk hu hw hprod hal ht
  exact hsmall.not_ge (hg _ _ hL ((run_le w i).trans hi) hl)

#print axioms weight_ok
#print axioms unit_of_prime
#print axioms value_step
#print axioms strip
#print axioms discounted
#print axioms refined
#print axioms density_refined
#print axioms find_run
#print axioms before_run
#print axioms pay
#print axioms prefix_cost
#print axioms extra
#print axioms left_cost
#print axioms ladder_bound
#print axioms obstruction
#print axioms cover341
end OrbitChain.Balance
