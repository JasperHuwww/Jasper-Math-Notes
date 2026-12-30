import OrbitResidue
import OrbitTail
import OrbitAggregate
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset

/- Unconditional application of the finite sieve to normalized tops. -/
namespace OrbitChain.Aggregate

noncomputable section

def edges (P : Finset ℕ) (B : ℕ) : Graph := fun x =>
  ((words B P (insert 2 (active P x))) ×ˢ (units P)).filter fun e =>
    e.1*e.2 ≡ x+1 [MOD modulus P]

variable {B M : ℕ} {P : Finset ℕ}

theorem graph_includes (hP : ∀ q ∈ P, Nat.Prime q) (hPM : modulus P ≤ M) :
    Includes (edges P (M^2)) M (modulus P) := by
  intro u v a hu hU _ hv _ hvp heven ha heq
  have hn : 0 < modulus P := modulus_pos hP
  have hab : a ≤ M^2 := by
    have := Nat.le_mul_of_pos_right a hvp.pos
    omega
  have hfree (q : ℕ) (hq : q ∈ P) : ¬ q ∣ v := by
    have hd : q ∣ modulus P := Finset.dvd_prod_of_mem (fun p => p) hq
    have hlt : q < v := lt_of_le_of_lt ((Nat.le_of_dvd hn hd).trans hPM) hv
    exact fun h => hlt.ne ((Nat.prime_dvd_prime_iff_eq (hP _ hq) hvp).mp h)
  have he : a*(v % modulus P) ≡ u%modulus P+1 [MOD modulus P] := by
    apply ((Nat.mod_modEq v _).mul_left a).trans
    rw [← heq]
    exact ((Nat.mod_modEq u _).add_right 1).symm
  refine Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨mem_words.mpr ⟨hab,by omega,?_⟩,
    mem_units.mpr ⟨Nat.mod_lt _ hn,?_⟩⟩,he⟩
  · intro p hp
    by_cases h : p = 2
    · subst p; simp [heven]
    have hd : p ∣ modulus P := Finset.dvd_prod_of_mem (fun q => q) hp
    have eq := ((Nat.mod_modEq u _).add_right 1).dvd_iff hd
    rw [heq, (hP p hp).dvd_mul, or_iff_left (hfree p hp)] at eq
    simp [active, hp, h, eq]
  · intro p hp
    have hd : p ∣ modulus P := Finset.dvd_prod_of_mem (fun q => q) hp
    exact (hP p hp).coprime_iff_not_dvd.mpr fun h =>
      hfree p hp (((Nat.mod_modEq v _).dvd_iff hd).mp h)

theorem row_fibers (hP : ∀ q ∈ P, Nat.Prime q) (h3 : 3 ∈ P) (h5 : 5 ∈ P) (x : ℕ) :
    (∑ e ∈ edges P B x, weight e.2 / tilt e.1) ≤
      choices (active P x) * mass (words B P (insert 2 (active P x))) (cost x) := by
  rw [edges, Finset.sum_filter, Finset.sum_product, mass, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro a ha
  change (∑ y ∈ units P, if a*y ≡ x+1 [MOD modulus P] then weight y / tilt a else 0) ≤ _
  rw [← Finset.sum_filter, ← mul_div_assoc]
  simp only [div_eq_mul_inv]
  rw [← Finset.sum_mul, ← div_eq_mul_inv, ← div_eq_mul_inv]
  exact div_le_div_of_nonneg_right (fiber_bound hP h3 h5) (tilt_pos (mem_words.mp ha).2.1).le

theorem row_two (hP : ∀ q ∈ P, Nat.Prime q) (h2 : 2 ∈ P) (h3 : 3 ∈ P)
    (h5 : 5 ∈ P) (x : ℕ) :
    (∑ e ∈ edges P B x, weight e.2 / tilt e.1) ≤
      F 2 * avg x * (choices (active P x) * plain B P (active P x)) := by
  apply (row_fibers hP h3 h5 x).trans
  have hn : 2 ∉ active P x := by simp [active]
  have hc : 0 ≤ choices (active P x) :=
    choices_nonneg (fun _ h => hP _ (active_sub h))
  have hs := peel_two (B := B) (x := x) hP h2 h3 h5 (Finset.mem_insert_self 2 (active P x))
    (by simp [active_three h3]) (by simp [active_five h5])
  rw [Finset.erase_insert hn] at hs
  rw [mul_left_comm (F 2 * avg x)]
  exact mul_le_mul_of_nonneg_left hs hc

theorem euler_reduced (hP : ∀ q ∈ P, Nat.Prime q) (h3 : 3 ∈ P)
    (h5 : 5 ∈ P) (x : ℕ) :
    choices (active P x) * plain B P (active P x) ≤
      (if flag 3 x then F 3 else 1) * (if flag 5 x then F 5 else 1) * plain B P ∅ := by
  apply (euler hP active_sub).trans
  apply mul_le_mul_of_nonneg_right _ plain_nonneg
  rw [split_prod F h3 h5, mul_comm (if flag 3 x then F 3 else 1)]
  have hh : (∏ p ∈ other P x, F p) ≤ 1 := by
    calc
      _ ≤ ∏ _q ∈ other P x, (1:ℝ) := Finset.prod_le_prod₀
        (fun q hq => (factor_range (hP q (other_sub hq))).1)
        (fun q hq => (factor_range (hP q (other_sub hq))).2)
      _ = 1 := by simp
  have hi : 0 ≤ (if flag 3 x then F 3 else 1) := by split <;> first | exact F_three.1 | norm_num
  have hj : 0 ≤ (if flag 5 x then F 5 else 1) := by split <;> first | exact F_five.1 | norm_num
  rw [mul_assoc]
  exact mul_le_of_le_one_left (mul_nonneg hj hi) hh

theorem row_bound (hP : ∀ q ∈ P, Nat.Prime q) (h2 : 2 ∈ P)
    (h3 : 3 ∈ P) (h5 : 5 ∈ P) (hb : plain B P ∅ ≤ 1.00005) :
    Bound (edges P B) weight := by
  intro x
  constructor
  · intro e he
    exact (mem_words.mp (Finset.mem_product.mp (Finset.mem_filter.mp he).1).1).2.1
  have hc : 0 ≤ avg x := by
    unfold avg
    cases flag 3 x <;> cases flag 5 x <;> norm_num [localCost]
  have hi : 0 ≤ (if flag 3 x then F 3 else 1) := by split <;> first | exact F_three.1 | norm_num
  have hj : 0 ≤ (if flag 5 x then F 5 else 1) := by split <;> first | exact F_five.1 | norm_num
  have h := (euler_reduced (B := B) hP h3 h5 x).trans
    (mul_le_mul_of_nonneg_left hb (mul_nonneg hi hj))
  apply le_trans _ (contraction (flag 3 x) (flag 5 x))
  refine (mul_le_mul_of_nonneg_left ((row_two hP h2 h3 h5 x).trans
    (mul_le_mul_of_nonneg_left h (mul_nonneg F_two.1 hc))) bonus_pos.le).trans ?_
  unfold avg
  exact le_of_eq (by ring)

def threshold : ℕ := modulus (Nat.primesLE cutoff)

theorem power_saving {m : ℕ} (hm : threshold ≤ 2^m) (S : Finset ℕ)
    (hS : ∀ z ∈ S, ExceptionalTop m z) :
    (S.card:ℝ) ≤ 4 * ((2:ℝ)^m)^2 * 0.999^((m+3)/4) := by
  have hp : ∀ q ∈ Nat.primesLE cutoff, Nat.Prime q :=
    fun _ h => (Nat.mem_primesLE.mp h).2
  have h2 := Nat.mem_primesLE.mpr ⟨le_trans (by decide : 2 ≤ 5) cutoff_large, Nat.prime_two⟩
  have h3 := Nat.mem_primesLE.mpr ⟨le_trans (by decide : 3 ≤ 5) cutoff_large, Nat.prime_three⟩
  have h5 := Nat.mem_primesLE.mpr ⟨cutoff_large, (by decide : Nat.Prime 5)⟩
  exact aggregate_k1 (graph_includes hp hm)
    (row_bound hp h2 h3 h5 (rough_bound _)) weight_range (modulus_pos hp) hm S hS

#print axioms power_saving

/-- Outside a single small exceptional set, the original cover holds at K = 1.
    The unused sum, projection, and other nesting conditions can be imposed freely. -/
theorem almost_cover {m : ℕ} (hm : threshold ≤ 2^m) :
    ∃ S : Finset ℕ, (S.card:ℝ) ≤ 4 * ((2:ℝ)^m)^2 * 0.999^((m+3)/4) ∧
      ∀ s D A b : ℕ,
        let M := 2^m
        let X := fun i : ℕ => (fun x => x - Nat.gcd D x)^[i] A
        let R := (Finset.Iic s).image X
        m ≤ 4*s → 2^s*D < M → A < D → X s = 0 → R.card = s+1 →
        (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
        b.Prime → M < b → D*b < M^2+M → D*b - A < M^2 →
        (D*b-A) / Nat.gcd D A ∉ S → Covered D M b R := by
  classical
  let S := (Finset.range ((2^m)^2)).filter (ExceptionalTop m)
  refine ⟨S, power_saving hm S (fun _ hz => (Finset.mem_filter.mp hz).2), ?_⟩
  intro s D A b M X R hms hsize hA hend hcard hnest hb hbM hbound htop hout
  by_contra miss
  obtain ⟨u,a,hzero,_,hu,ha,hprod⟩ :=
    chain_of_miss_at (by omega : 0 < D) hsize hA hb hbM hbound htop hend hcard hnest miss
  exact hout (Finset.mem_filter.mpr ⟨Finset.mem_range.mpr
    (lt_of_le_of_lt (Nat.div_le_self _ _) htop), ⟨s,u,a,hms,hzero,hu,ha,hprod⟩⟩)

#print axioms almost_cover
end
end OrbitChain.Aggregate
