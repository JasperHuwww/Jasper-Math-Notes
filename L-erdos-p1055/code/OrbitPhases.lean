import OrbitFrequency

/- A one-way transition modulo 15 for powers of two.
   The structural part uses only the residue class of each letter. -/
namespace OrbitChain.Phases
open Frequency

def Letter (a : ℕ) : Prop := a = 1 ∨ a = 2 ∨ a = 4 ∨ a = 8
def State (x : ℕ) : Prop := x = 1 ∨ x = 7 ∨ x = 13
def Edge (x a y : ℕ) : Prop :=
  (x = 1 ∧ a = 2 ∧ y = 1) ∨ (x = 7 ∧ a = 8 ∧ y = 1) ∨
  (x = 13 ∧ a = 2 ∧ y = 7) ∨ (x = 13 ∧ a = 8 ∧ y = 13)

theorem power (k : ℕ) : Letter (2^k%15) := by
  induction k with
  | zero => exact Or.inl rfl
  | succ k ih =>
    rw [pow_succ, Nat.mul_mod]
    rcases ih with h|h|h|h <;> rw [h] <;> unfold Letter <;> decide

theorem state_table : ∀ x a y : Fin 15,
    Nat.Coprime x.val 15 → Nat.Coprime y.val 15 →
    (a.val = 1 ∨ a.val = 2 ∨ a.val = 4 ∨ a.val = 8) →
    (x.val+1)%15 = (a.val*y.val)%15 → (x.val = 1 ∨ x.val = 7 ∨ x.val = 13) := by
  decide +kernel

theorem edge_table : ∀ x a y : Fin 15, State x.val → State y.val → Letter a.val →
    (x.val+1)%15 = (a.val*y.val)%15 → Edge x.val a.val y.val := by
  unfold State Letter Edge
  decide +kernel

variable {x a y i j s M D A b : ℕ} {u w : ℕ → ℕ}

theorem unit (hx : 7 < x ∧ x.Prime) : Nat.Coprime (x%15) 15 := by
  have hc : x.Coprime 15 := by
    apply hx.2.coprime_iff_not_dvd.mpr
    rw [show (15:ℕ) = 3*5 by decide, hx.2.dvd_mul]
    rintro (hd|hd) <;> have := Nat.le_of_dvd (by decide) hd <;> omega
  change Nat.gcd (x%15) 15 = 1
  rw [← Nat.gcd_rec]
  exact hc.symm

theorem reduce (h : x+1=a*y) : (x%15+1)%15 = (a%15*(y%15))%15 := by
  rw [← Nat.mul_mod, ← h, Nat.mod_add_mod]

structure Path (s : ℕ) (u w : ℕ → ℕ) : Prop where
  primes : ∀ i ≤ s, 7 < u i ∧ (u i).Prime
  ratios : ∀ i < s, 2 ∣ w i ∧ 2 ≤ w i ∧ u i + 1 = w i * u (i+1)
  letters : ∀ i < s, Letter (w i%15)

variable (h : Path s u w)
include h

theorem state (hi : i < s) : State (u i%15) :=
  state_table ⟨_,Nat.mod_lt _ (by decide)⟩ ⟨_,Nat.mod_lt _ (by decide)⟩
    ⟨_,Nat.mod_lt _ (by decide)⟩ (unit (h.primes i hi.le)) (unit (h.primes (i+1) hi))
    (h.letters i hi) (reduce (h.ratios i hi).2.2)

theorem edge (hi : i+1 < s) : Edge (u i%15) (w i%15) (u (i+1)%15) :=
  edge_table ⟨_,Nat.mod_lt _ (by decide)⟩ ⟨_,Nat.mod_lt _ (by decide)⟩
    ⟨_,Nat.mod_lt _ (by decide)⟩ (state h (by omega)) (state h hi)
    (h.letters i (by omega)) (reduce (h.ratios i (by omega)).2.2)

theorem stable (hij : i ≤ j) (hj : j < s) (hi : u i%15=1) : u j%15=1 := by
  induction j, hij using Nat.le_induction with
  | base => exact hi
  | succ j _ ih =>
    have := ih (by omega)
    have he := edge h hj
    unfold Edge at he
    omega

theorem lock (hij : i+2 ≤ j) (hj : j < s) (hi : w i%15=2) : u j%15=1 := by
  apply stable h hij hj
  change u (i+1+1)%15 = 1
  have h0 := edge h (i := i) (by omega)
  have h1 := edge h (i := i+1) (by omega)
  unfold Edge at h0 h1
  omega

theorem two_phase (hij : i+2 ≤ j) (hj : j+1 < s) (hi : w i%15=2) : w j%15=2 := by
  have := lock h hij (by omega) hi
  have he := edge h hj
  unfold Edge at he
  omega

omit h in
theorem count_tail (hj : j ≤ s) (hno : ∀ i < j, w i ≠ 2) : doubles w s ≤ s-j := by
  induction s, hj using Nat.le_induction with
  | base =>
    have : doubles w j = 0 := Finset.sum_eq_zero fun i hi => by
      exact ite_eq_right (hno i (Finset.mem_range.mp hi))
    omega
  | succ s _ ih =>
    rw [show doubles w (s+1) = doubles w s + mark (w s) from Finset.sum_range_succ _ _]
    unfold mark
    split <;> omega

theorem suffix (hj : j < s) (hcount : s+1 < doubles w s + j) : u j%15=1 := by
  by_contra ht
  have hn : ∀ i < j-1, w i ≠ 2 := by
    intro i hi he
    exact ht (lock h (i := i) (by omega) hj (by rw [he]))
  have := count_tail (by omega : j-1 ≤ s) hn
  omega

theorem suffix_budget (hc : ∏ i ∈ Finset.range s, w i < 8^s) (hj : j < s)
    (hlen : 10*(s-j+1) + 31*losses w s + 24 < 4*s) :
    u j%15 = 1 ∧ (j+1 < s → w j%15 = 2) := by
  have h0 := (frequency h.primes h.ratios hc).1
  have h1 := suffix h hj (by omega)
  refine ⟨h1, fun hj' => ?_⟩
  have he := edge h hj'
  unfold Edge at he
  omega

theorem terminal (hc : ∏ i ∈ Finset.range s, w i < 8^s)
    (hlen : 44 + 31*losses w s < 4*s) :
    w (s-1)*u s%15=2 ∧ Letter (u s%15) := by
  have ht := (suffix_budget h hc (j := s-1) (by omega) (by omega)).1
  have hh := (h.ratios (s-1) (by omega)).2.2
  rw [Nat.sub_add_cancel (by omega : 1 ≤ s)] at hh
  have hl := h.letters (s-1) (by omega)
  have he : w (s-1)*u s%15 = 2 := by rw [← hh, Nat.add_mod, ht]
  refine ⟨he,?_⟩
  rw [Nat.mul_mod] at he
  unfold Letter at *
  rcases hl with hq|hq|hq|hq <;> rw [hq] at he <;> omega

omit h in
theorem cover_phases (hm : 7 ≤ M) (hlim : M ≤ 16^s)
    (hsize : 2^s*D < M) (hA : A < D) (hb : b.Prime) (hbM : M < b)
    (hbound : D*b < M^2+M) (htop : D*b-A < M^2) :
    let X := fun i : ℕ => (fun x => x - Nat.gcd D x)^[i] A
    let R := (Finset.Iic s).image X
    let w := fun i : ℕ => Nat.gcd D (X (i+1)) / Nat.gcd D (X i)
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    (∀ i < s, Letter (w i%15)) →
    ((∃ i j, i+2 ≤ j ∧ j+1 < s ∧ w i%15=2 ∧ w j%15≠2) ∨
     (∃ j, j+1 < s ∧ 10*(s-j+1) + 31*losses w s + 24 < 4*s ∧ w j%15≠2) ∨
     (44 + 31*losses w s < 4*s ∧ (w (s-1)*b%15≠2 ∨ ¬ Letter (b%15)))) →
    Covered D M b R := by
  intro X R w hend hcard hnest hl ht
  by_contra miss
  obtain ⟨u,w',he,_,hus,hu,ha,hprod⟩ :=
    chain_of_miss_ratios (by omega) hsize hA hb hbM hbound htop hend hcard hnest miss
  change w' = w at he
  rw [he] at ha hprod
  have hp : Path s u w :=
    ⟨fun i hi => ⟨hm.trans_lt (hu i hi).1,(hu i hi).2.2⟩,ha,hl⟩
  have hcost : ∏ i ∈ Finset.range s, w i < 8^s := by
    apply Nat.lt_of_mul_lt_mul_left (show 2^s*(∏ i ∈ Finset.range s, w i) < 2^s*8^s from ?_)
    rw [← mul_pow, show (2:ℕ)*8 = 16 by decide]
    exact hprod.trans_le hlim
  rcases ht with ⟨i,j,hij,hj,hi,hn⟩|⟨j,hj,hb,hn⟩|⟨hlen,hn⟩
  · exact hn (two_phase hp hij hj hi)
  · exact hn ((suffix_budget hp hcost (j := j) (by omega) hb).2 hj)
  · rw [← hus] at hn
    obtain ⟨h1,h2⟩ := terminal hp hcost hlen
    exact hn.elim (fun h => h h1) (fun h => h h2)

#print axioms two_phase
#print axioms suffix_budget
#print axioms terminal
#print axioms cover_phases
end OrbitChain.Phases
