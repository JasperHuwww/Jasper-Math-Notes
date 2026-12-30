import OrbitContact

/- Propagation at 3. A step of ratio 2 cannot be followed by a multiple
   of 3 on descending paths, because the shared prime has residue 1. -/
namespace OrbitChain.Contact

def run (a : ℕ → ℕ) : ℕ → ℕ
  | 0 => 0
  | i+1 => if a i = 2 then run a i + 1 else 0

def breaks (a : ℕ → ℕ) (s : ℕ) : ℕ :=
  ∑ i ∈ Finset.range s, if a i = 2 ∨ 3 ∣ a i then 0 else 1

variable {u a : ℕ → ℕ} {s L : ℕ}

theorem run_le (a : ℕ → ℕ) (n : ℕ) : run a n ≤ n := by
  induction n with
  | zero => simp [run]
  | succ n ih => rw [run]; split <;> omega

theorem shared_three (hu : ∀ i ≤ s, 7 < u i ∧ (u i).Prime)
    (ha : ∀ i < s, 2 ∣ a i ∧ 2 ≤ a i ∧ u i + 1 = a i * u (i+1))
    (hr : 0 < run a s) : u s % 3 = 1 := by
  cases s with
  | zero => simp [run] at hr
  | succ n =>
    have h2 : a n = 2 := by by_contra hn; simp [run,hn] at hr
    have hm (i : ℕ) (hi : i ≤ n+1) : ¬ 3 ∣ u i := by
      obtain ⟨hl,hp⟩ := hu i hi
      exact fun he => (by have := (Nat.prime_dvd_prime_iff_eq Nat.prime_three hp).mp he; omega)
    have h := (ha n (by omega)).2.2
    rw [h2] at h
    have h0 := hm n (by omega)
    have h1 := hm (n+1) le_rfl
    omega

theorem cost_runs (hu : ∀ i ≤ s, 7 < u i ∧ (u i).Prime)
    (ha : ∀ i < s, 2 ∣ a i ∧ 2 ≤ a i ∧ u i + 1 = a i * u (i+1))
    (hl : ∀ i < s, run a i ≤ L) :
    charge a s ≤ (25*L+28)*breaks a s + 25 * run a s := by
  induction s with
  | zero => simp [charge,breaks,run]
  | succ n ih =>
    have hp (i : ℕ) (hi : i ≤ n) := hu i (by omega)
    have he (i : ℕ) (hi : i < n) := ha i (by omega)
    have prev := ih hp he (fun i hi => hl i (by omega))
    rw [show charge a (n+1) = charge a n + toll (a n) from Finset.sum_range_succ _ _,
        show breaks a (n+1) = breaks a n + (if a n = 2 ∨ 3 ∣ a n then 0 else 1)
          from Finset.sum_range_succ _ _, run]
    by_cases h2 : a n = 2
    · simp [h2,toll]; omega
    by_cases hd : 3 ∣ a n
    · have hzero : run a n = 0 := by
        by_contra! h
        have h1 := shared_three hp he (Nat.pos_of_ne_zero h)
        have hdiv : 3 ∣ u n + 1 := by
          rw [(ha n (by omega)).2.2]
          exact dvd_mul_of_dvd_left hd _
        omega
      have ht : toll (a n) = 0 := by unfold toll; split_ifs <;> omega
      simp [ht,h2,hd,hzero] at prev ⊢
      omega
    · have ht : toll (a n) ≤ 28 := by unfold toll; split_ifs <;> omega
      have hh := hl n (by omega)
      simp [h2,hd,Nat.mul_add]
      omega

theorem long_run (hu : ∀ i ≤ s, 7 < u i ∧ (u i).Prime)
    (ha : ∀ i < s, 2 ∣ a i ∧ 2 ≤ a i ∧ u i + 1 = a i * u (i+1))
    (hb : (∏ i ∈ Finset.range s, a i) ≤ 8^s)
    (hs : (25*L+28)*breaks a s + 25*L + 19 ≤ s) :
    ∃ i ≤ s, L < run a i := by
  by_contra! h
  have hc := cost_runs hu ha (L := L) (fun i hi => h i hi.le)
  have := path_budget hu ha hb
  have := h s le_rfl
  omega

theorem end_run (hu : ∀ i ≤ s, 7 < u i ∧ (u i).Prime)
    (ha : ∀ i < s, 2 ∣ a i ∧ 2 ≤ a i ∧ u i + 1 = a i * u (i+1))
    (hb : (∏ i ∈ Finset.range s, a i) ≤ 8^s)
    (h : ∀ i < s, a i = 2 ∨ 3 ∣ a i) :
    s < 25 * run a s + 19 := by
  have hz : breaks a s = 0 := Finset.sum_eq_zero fun i hi =>
    ite_eq_left (h i (Finset.mem_range.mp hi))
  have hc := cost_runs hu ha (L := s) (fun i hi => (run_le a i).trans hi.le)
  rw [hz,mul_zero] at hc
  have := path_budget hu ha hb
  omega

theorem run_value (hu : ∀ i ≤ s, 7 < u i ∧ (u i).Prime)
    (ha : ∀ i < s, 2 ∣ a i ∧ 2 ≤ a i ∧ u i + 1 = a i * u (i+1))
    (j : ℕ) (hj : j ≤ run a s) :
    u (s-j) = 1 + 2^j * (u s - 1) := by
  induction s generalizing j with
  | zero =>
    have : j = 0 := by simpa [run] using hj
    rw [this, pow_zero,one_mul,Nat.sub_zero]
    have := (hu 0 le_rfl).1
    omega
  | succ n ih =>
    cases j with
    | zero =>
      rw [pow_zero,one_mul,Nat.sub_zero]
      have := (hu (n+1) le_rfl).1
      omega
    | succ j =>
      have h2 : a n = 2 := by by_contra hn; simp [run,hn] at hj
      rw [run,ite_eq_left h2] at hj
      have hh := ih (fun i hi => hu i (by omega)) (fun i hi => ha i (by omega))
        j (Nat.le_of_succ_le_succ hj)
      have he := (ha n (by omega)).2.2
      rw [h2] at he
      have ht : u n - 1 = 2 * (u (n+1) - 1) := by omega
      rw [Nat.succ_sub_succ_eq_sub,hh,ht,pow_succ,Nat.mul_assoc]

theorem uncovered_run {M D A b : ℕ} (hm : 7 ≤ M) (hlim : M ≤ 16^s)
    (hsize : 2^s*D < M) (hA : A < D) (hb : b.Prime) (hbM : M < b)
    (hbound : D*b < M^2+M) (htop : D*b-A < M^2) :
    let X := fun i : ℕ => (fun x => x - Nat.gcd D x)^[i] A
    let R := (Finset.Iic s).image X
    let c := fun i : ℕ => Nat.gcd D (X (i+1)) / Nat.gcd D (X i)
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    (∀ i < s, c i = 2 ∨ 3 ∣ c i) →
    ¬ Covered D M b R →
    s < 25 * run c s + 19 ∧
      (∀ j ≤ run c s, (1 + 2^j * (b-1)).Prime) ∧ (19 ≤ s → b % 3 = 1) := by
  intro X R c hend hcard hnest halph miss
  obtain ⟨v,a',he,_,hb',hv,ha,hprod⟩ :=
    chain_of_miss_ratios (by omega) hsize hA hb hbM hbound htop hend hcard hnest miss
  change a' = c at he
  rw [he] at ha hprod
  have hp (i : ℕ) (hi : i ≤ s) : 7 < v i ∧ (v i).Prime :=
    ⟨hm.trans_lt (hv i hi).1,(hv i hi).2.2⟩
  have hh : (∏ i ∈ Finset.range s, c i) ≤ 8^s := by
    apply Nat.le_of_mul_le_mul_left _ (Nat.two_pow_pos s)
    rw [← mul_pow, show (2:ℕ)*8 = 16 by decide]
    exact hprod.le.trans hlim
  have hr := end_run hp ha hh halph
  refine ⟨hr, ?_, ?_⟩
  · intro j hj
    rw [← hb', ← run_value hp ha j hj]
    exact (hv _ (Nat.sub_le _ _)).2.2
  · intro hs
    rw [← hb']
    exact shared_three hp ha (by omega)

#print axioms long_run
#print axioms uncovered_run
end OrbitChain.Contact
