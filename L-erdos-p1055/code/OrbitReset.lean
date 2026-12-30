import OrbitRuns

/- A reset at any divisor of a non-doubling edge limits the run above it.
   The product test uses arbitrary integer costs and dyadic compensation. -/
namespace OrbitChain.Contact

variable {u a : ℕ → ℕ} {M s i : ℕ}

theorem run_coprime (hm : 7 ≤ M)
    (hu : ∀ i ≤ s, M < u i ∧ (u i).Prime)
    (ha : ∀ i < s, 2 ∣ a i ∧ 2 ≤ a i ∧ u i + 1 = a i * u (i+1))
    (hi : i < s) (hsmall : a i ≤ M) (d : ℕ) (hd : d ≤ run a i) :
    Nat.Coprime (a i) (2^(d+1)-1) := by
  have he := run_value (u := u) (a := a) (s := i)
    (fun k hk => ⟨hm.trans_lt (hu k (by omega)).1, (hu k (by omega)).2⟩)
    (fun k hk => ha k (by omega)) d hd
  let g := Nat.gcd (a i) (2^(d+1)-1)
  have hg : g ∣ a i := Nat.gcd_dvd_left _ _
  have hm' : g ∣ 2^(d+1)-1 := Nat.gcd_dvd_right _ _
  have hsum : u (i-d) + (2^(d+1)-1) = 2^d * (a i * u (i+1)) := by
    rw [he, ← (ha i hi).2.2, pow_succ]
    have hpos := (hu i hi.le).1
    have := Nat.two_pow_pos d
    rw [show u i + 1 = u i - 1 + 2 by omega, Nat.mul_add]
    omega
  have hv : g ∣ u (i-d) := by
    apply (Nat.dvd_add_iff_left hm').mpr
    rw [hsum]
    exact dvd_mul_of_dvd_right (dvd_mul_of_dvd_left hg _) _
  have hle := Nat.le_of_dvd (show 0 < a i from by have := (ha i hi).2.1; omega) hg
  obtain ⟨hlo,hp⟩ := hu (i-d) (by omega)
  exact (hp.eq_one_or_self_of_dvd _ hv).resolve_right (by omega)

/-- d bounds the length of the block ending in x, including x itself.
    Each block pays w extra bits per step, with a possible shortfall t. -/
def Pays (w t x : ℕ) : Prop :=
  x = 2 ∨ ∃ d : ℕ, ¬ Nat.Coprime x (2^(d+1)-1) ∧
    2 * 2^(w*d) ≤ x * 2^t

theorem block_cap {w : ℕ} {t : ℕ → ℕ} (hm : 7 ≤ M)
    (hu : ∀ i ≤ s, M < u i ∧ (u i).Prime)
    (ha : ∀ i < s, 2 ∣ a i ∧ 2 ≤ a i ∧ u i + 1 = a i * u (i+1))
    (hsmall : ∀ i < s, a i ≤ M)
    (hpay : ∀ i < s, Pays w (t i) (a i)) :
    2^(s + w*s) ≤ (∏ i ∈ Finset.range s, a i) *
      2^((∑ i ∈ Finset.range s, t i) + w * run a s) := by
  induction s with
  | zero => simp [run]
  | succ n ih =>
    have prev := ih (fun i hi => hu i (by omega)) (fun i hi => ha i (by omega))
      (fun i hi => hsmall i (by omega)) (fun i hi => hpay i (by omega))
    have step : 2^(1 + w*(run a n + 1)) ≤ a n * 2^(t n + w*run a (n+1)) := by
      rw [run,pow_add, pow_one]
      rcases hpay n (by omega) with h2|⟨d,hbad,hcost⟩
      · rw [ite_eq_left h2,h2]
        exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) (by omega))
      · have hd : run a n < d := lt_of_not_ge fun h =>
          hbad (run_coprime hm hu ha (by omega) (hsmall n (by omega)) d h)
        refine le_trans (Nat.mul_le_mul_left 2 (Nat.pow_le_pow_right (by decide)
            (Nat.mul_le_mul_left w hd))) (hcost.trans ?_)
        exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) (by omega))
    have h := Nat.mul_le_mul prev step
    rw [← pow_add, show n + w*n + (1 + w*(run a n + 1)) =
      (n+1 + w*(n+1)) + w*run a n by ring, pow_add] at h
    rw [Finset.prod_range_succ, Finset.sum_range_succ]
    apply Nat.le_of_mul_le_mul_right _ (Nat.two_pow_pos (w*run a n))
    refine h.trans_eq ?_
    simp only [pow_add]
    ring

/-- A necessary condition for a missed orbit. The parameter w need not
    depend on the length or on the bound m. -/
theorem missed_budget {w m D A b : ℕ} {t : ℕ → ℕ}
    (hm : 7 ≤ M) (hlim : M ≤ 2^m) (hsize : 2^s*D < M)
    (hA : A < D) (hb : b.Prime) (hbM : M < b)
    (hbound : D*b < M^2+M) (htop : D*b-A < M^2) :
    let X := fun i : ℕ => (fun x => x - Nat.gcd D x)^[i] A
    let R := (Finset.Iic s).image X
    let c := fun i : ℕ => Nat.gcd D (X (i+1)) / Nat.gcd D (X i)
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    (∀ i < s, Pays w (t i) (c i)) →
    ¬ Covered D M b R →
    (w+2)*s < m + (∑ i ∈ Finset.range s, t i) + w * run c s ∧
    (∀ j ≤ run c s, (1 + 2^j * (b-1)).Prime) ∧
    (m + (∑ i ∈ Finset.range s, t i) ≤ (w+2)*s → b % 3 = 1) := by
  intro X R c hend hcard hnest hpay miss
  obtain ⟨v,a',he,_,hb',hv,ha,hprod⟩ :=
    chain_of_miss_ratios (by omega) hsize hA hb hbM hbound htop hend hcard hnest miss
  change a' = c at he
  rw [he] at ha hprod
  have hp (i : ℕ) (hi : i ≤ s) : M < v i ∧ (v i).Prime :=
    ⟨(hv i hi).1,(hv i hi).2.2⟩
  have hp' (i : ℕ) (hi : i ≤ s) : 7 < v i ∧ (v i).Prime :=
    ⟨hm.trans_lt (hp i hi).1,(hp i hi).2⟩
  have hsmall (i : ℕ) (hi : i < s) : c i ≤ M := by
    have hd := Finset.dvd_prod_of_mem c (Finset.mem_range.mpr hi)
    have hpos : 0 < ∏ j ∈ Finset.range s, c j :=
      Finset.prod_pos fun j hj => by have := (ha j (Finset.mem_range.mp hj)).2.1; omega
    exact (Nat.le_of_dvd hpos hd).trans
      ((Nat.le_mul_of_pos_left _ (Nat.two_pow_pos s)).trans hprod.le)
  have hc := block_cap hm hp ha hsmall hpay
  have hcost : (w+2)*s < m + (∑ i ∈ Finset.range s, t i) + w * run c s := by
    apply (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
    rw [show (w+2)*s = s+(s+w*s) by ring, pow_add, Nat.add_assoc m, pow_add 2 m]
    refine lt_of_le_of_lt (Nat.mul_le_mul_left _ hc) ?_
    rw [← Nat.mul_assoc]
    exact Nat.mul_lt_mul_of_pos_right (hprod.trans_le hlim) (Nat.two_pow_pos _)
  refine ⟨hcost, ?_, ?_⟩
  · intro j hj
    rw [← hb', ← run_value hp' ha j hj]
    exact (hp _ (Nat.sub_le _ _)).2
  · intro hh
    rw [← hb']
    apply shared_three hp' ha
    by_contra! hz
    rw [Nat.eq_zero_of_le_zero hz, Nat.mul_zero] at hcost
    omega

#print axioms run_coprime
#print axioms block_cap
#print axioms missed_budget
end OrbitChain.Contact
