import OrbitContact

/- Two simultaneous potentials for arbitrary paths at the K=1 product budget.
   The second remembers whether the preceding multiplier was 2. -/
namespace OrbitChain.Frequency

def oneTable : ℕ := 49879140470674232326994449560845660216322424978020633341446931910698341024782182629744364872825817059691173002955281740559128705398099052934067099594908520992
def pairTable (b : Bool) : ℕ :=
  if b then 3539766042903383236373594571504568446827791264270099076366544892812267726371778581168842870694835868695992996267014607023851745344682721774302361037550126592
  else 10834242046989731967822979027017128983985466922372249374006626256055641278667961268671439603737058453971173837143561543558158894576908181730408307309713306976

def F (x : ℕ) := oneTable / 32^x % 32
def G (b : Bool) (x : ℕ) := pairTable b / 32^x % 32
def mark (a : ℕ) : ℕ := if a = 2 then 1 else 0
def adj (b : Bool) (a : ℕ) : ℕ := if b then mark a else 0
def loss (a : ℕ) : ℕ := if a = 2^(Nat.log 2 a) ∨ 16384 ≤ a then 0 else 1

set_option maxHeartbeats 2000000 in
theorem table_ranges : ∀ i : Fin 105, Nat.Coprime i.val 105 →
    1 ≤ F i.val ∧ F i.val ≤ 28 ∧ ∀ b : Bool, 1 ≤ G b i.val ∧ G b i.val ≤ 19 := by
  decide +kernel

def Valid (b : Bool) (x y a k e : ℕ) : Prop :=
  13 + F x ≤ 3*k + 10*mark a + 31*e + F y ∧
  7 + G b x ≤ 2*k + 8*adj b a + 20*e + G (decide (a=2)) y

instance (b : Bool) (x y a k e : ℕ) : Decidable (Valid b x y a k e) := by
  unfold Valid
  infer_instance

set_option maxHeartbeats 8000000 in
theorem table_bits : ∀ k : Fin 14, 1 ≤ k.val → ∀ y : Fin 105,
    0 < F y.val → 0 < F ((2^k.val*y.val+104)%105) → ∀ b : Bool,
    Valid b ((2^k.val*y.val+104)%105) y.val (2^k.val) k.val 0 := by
  decide +kernel

set_option maxHeartbeats 1000000 in
theorem table_six : ∀ y : Fin 105,
    0 < F y.val → 0 < F ((6*y.val+104)%105) → ∀ b : Bool,
    Valid b ((6*y.val+104)%105) y.val 6 2 1 := by
  decide +kernel

variable {x y a s M D A b : ℕ}

theorem bounds (hx : x.Prime) (hl : 7 < x) :
    1 ≤ F (x%105) ∧ F (x%105) ≤ 28 ∧ ∀ t : Bool, 1 ≤ G t (x%105) ∧ G t (x%105) ≤ 19 := by
  have hc : x.Coprime 105 := by
    apply hx.coprime_iff_not_dvd.mpr
    rw [show (105:ℕ) = 3 * (5*7) by decide, hx.dvd_mul, hx.dvd_mul]
    rintro (hd|hd|hd) <;> have := Nat.le_of_dvd (by decide) hd <;> omega
  apply table_ranges ⟨x%105, Nat.mod_lt _ (by decide)⟩
  change Nat.gcd (x%105) 105 = 1
  rw [← Nat.gcd_rec]
  exact hc.symm

theorem step (t : Bool) (hx : x.Prime) (hy : y.Prime) (hl : 7 < x) (hk : 7 < y)
    (he : 2 ∣ a) (ha : 2 ≤ a) (h : x+1 = a*y) :
    Valid t (x%105) (y%105) a (Nat.log 2 a) (loss a) := by
  obtain ⟨hx0,hx1,hx2⟩ := bounds hx hl
  obtain ⟨hy0,_,hy2⟩ := bounds hy hk
  have h1 := (hx2 t).2
  have h2 := (hy2 (decide (a=2))).1
  have eq : x%105 = (a*(y%105)+104)%105 := by
    have hh := ((Nat.mod_modEq y 105).mul_left a).add_right 104
    rw [← h, Nat.add_assoc, show (1:ℕ)+104=105 by decide] at hh
    exact (show (a*(y%105)+104)%105 = (x+105)%105 from hh).trans (Nat.add_mod_right _ _) |>.symm
  by_cases hlarge : 14 ≤ Nat.log 2 a
  · unfold Valid; constructor <;> omega
  by_cases hpow : a = 2^Nat.log 2 a
  · rw [eq] at hx0 ⊢
    rw [show loss a = 0 by unfold loss; rw [ite_eq_left (Or.inl hpow)]]
    generalize hd : Nat.log 2 a = d at *
    subst a
    exact table_bits ⟨d,by omega⟩ (by
      change 1 ≤ d
      have := Nat.log_pos (by decide : 1 < 2) ha
      omega) ⟨y%105,Nat.mod_lt _ (by decide)⟩ hy0 hx0 t
  have hsmall : a < 16384 := by
    by_contra! h'
    have hh := Nat.log_mono_right (b := 2) (show 2^14 ≤ a from h')
    rw [Nat.log_pow (by decide)] at hh
    omega
  rw [show loss a = 1 by unfold loss; rw [ite_eq_right (by omega)]]
  by_cases h6 : a = 6
  · subst a
    rw [eq] at hx0 ⊢
    rw [show Nat.log 2 6 = 2 by decide]
    exact table_six ⟨y%105,Nat.mod_lt _ (by decide)⟩ hy0 hx0 t
  have ha8 : 8 ≤ a := by
    have hne2 : a ≠ 2 := by rintro rfl; exact hpow (by decide)
    have hne4 : a ≠ 4 := by rintro rfl; exact hpow (by decide)
    omega
  have hh := Nat.log_mono_right (b := 2) (show 2^3 ≤ a from ha8)
  rw [Nat.log_pow (by decide)] at hh
  unfold Valid
  constructor <;> omega

#print axioms step

def prev (w : ℕ → ℕ) : ℕ → Bool
  | 0 => false
  | i+1 => decide (w i = 2)

def doubles (w : ℕ → ℕ) (s : ℕ) := ∑ i ∈ Finset.range s, mark (w i)
def pairs (w : ℕ → ℕ) (s : ℕ) := ∑ i ∈ Finset.range s, adj (prev w i) (w i)
def losses (w : ℕ → ℕ) (s : ℕ) := ∑ i ∈ Finset.range s, loss (w i)
def bits (w : ℕ → ℕ) (s : ℕ) := ∑ i ∈ Finset.range s, Nat.log 2 (w i)

variable {u w : ℕ → ℕ}

theorem telescope (hu : ∀ i ≤ s, 7 < u i ∧ (u i).Prime)
    (ha : ∀ i < s, 2 ∣ w i ∧ 2 ≤ w i ∧ u i + 1 = w i * u (i+1)) :
    13*s + F (u 0%105) ≤ 3*bits w s + 10*doubles w s + 31*losses w s + F (u s%105) ∧
    7*s + G false (u 0%105) ≤ 2*bits w s + 8*pairs w s + 20*losses w s +
      G (prev w s) (u s%105) := by
  induction s with
  | zero => simp [prev,bits,doubles,pairs,losses]
  | succ s ih =>
    obtain ⟨hl,hh⟩ := ih (fun i hi => hu i (by omega)) (fun i hi => ha i (by omega))
    obtain ⟨hp0,hp1⟩ := hu s (by omega)
    obtain ⟨hq0,hq1⟩ := hu (s+1) le_rfl
    obtain ⟨he,h2,eq⟩ := ha s (by omega)
    have h := step (prev w s) hp1 hq1 hp0 hq0 he h2 eq
    unfold Valid at h
    rw [show bits w (s+1) = bits w s + Nat.log 2 (w s) from Finset.sum_range_succ _ _,
      show doubles w (s+1) = doubles w s + mark (w s) from Finset.sum_range_succ _ _,
      show pairs w (s+1) = pairs w s + adj (prev w s) (w s) from Finset.sum_range_succ _ _,
      show losses w (s+1) = losses w s + loss (w s) from Finset.sum_range_succ _ _,
      prev]
    omega

theorem frequency (hu : ∀ i ≤ s, 7 < u i ∧ (u i).Prime)
    (ha : ∀ i < s, 2 ∣ w i ∧ 2 ≤ w i ∧ u i + 1 = w i * u (i+1))
    (hcost : ∏ i ∈ Finset.range s, w i < 8^s) :
    4*s ≤ 10*doubles w s + 31*losses w s + 24 ∧
    s ≤ 8*pairs w s + 20*losses w s + 16 := by
  have hb : bits w s < 3*s := by
    apply (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
    unfold bits
    rw [← Finset.prod_pow_eq_pow_sum, pow_mul]
    apply lt_of_le_of_lt _ hcost
    exact Finset.prod_le_prod fun i hi => Nat.pow_log_le_self _ (by
      have := (ha i (Finset.mem_range.mp hi)).2.1
      omega)
  have h := telescope hu ha
  obtain ⟨hl0,hp0⟩ := hu 0 (Nat.zero_le _)
  obtain ⟨hl1,hp1⟩ := hu s le_rfl
  have b0 := bounds hp0 hl0
  have b1 := bounds hp1 hl1
  have h0 := (b0.2.2 false).1
  have h1 := (b1.2.2 (prev w s)).2
  omega

theorem cover_frequency (hm : 7 ≤ M) (hlim : M ≤ 16^s)
    (hsize : 2^s*D < M) (hA : A < D) (hb : b.Prime) (hbM : M < b)
    (hbound : D*b < M^2+M) (htop : D*b-A < M^2) :
    let X := fun i : ℕ => (fun x => x - Nat.gcd D x)^[i] A
    let R := (Finset.Iic s).image X
    let w := fun i : ℕ => Nat.gcd D (X (i+1)) / Nat.gcd D (X i)
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    (10*doubles w s + 31*losses w s + 24 < 4*s ∨ 8*pairs w s + 20*losses w s + 16 < s) →
    Covered D M b R := by
  intro X R w hend hcard hnest ht
  by_contra miss
  obtain ⟨u,w',he,_,_,hu,ha,hprod⟩ :=
    chain_of_miss_ratios (by omega) hsize hA hb hbM hbound htop hend hcard hnest miss
  change w' = w at he
  rw [he] at ha hprod
  have hcost : ∏ i ∈ Finset.range s, w i < 8^s := by
    apply Nat.lt_of_mul_lt_mul_left (show 2^s*(∏ i ∈ Finset.range s, w i) < 2^s*8^s from ?_)
    rw [← mul_pow, show (2:ℕ)*8 = 16 by decide]
    exact hprod.trans_le hlim
  have := frequency (u := u) (fun i hi => ⟨hm.trans_lt (hu i hi).1,(hu i hi).2.2⟩) ha hcost
  omega

#print axioms frequency
#print axioms cover_frequency
end OrbitChain.Frequency
