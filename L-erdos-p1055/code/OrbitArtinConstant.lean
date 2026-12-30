import OrbitArtinPrefix

namespace OrbitChain.Spacing.Density.Artin
open Filter Topology
noncomputable section

/-- Above 500 we overcount by all odd integers. Adjacent odd
    primes are separated by at least two. -/
def allowance (n : ℕ) : ℝ := 997/998+1/(2*(n:ℝ))

theorem step {n m : ℕ} (hn : 499 ≤ n) (hm : n+2=m) :
    allowance m ≤ allowance n * term m := by
  have hn' : (499:ℝ) ≤ n := by exact_mod_cast hn
  have hp : (0:ℝ) < n := by linarith
  subst m
  unfold allowance term
  rw [Nat.cast_add,Nat.cast_ofNat,show (n:ℝ)+2-1=n+1 by ring]
  field_simp
  nlinarith

theorem finite_bound (s : Finset ℕ) :
    ∀ n : ℕ, 499 ≤ n → s ⊆ n.primesLE → partialProd * allowance n ≤ ∏ p ∈ s, term p := by
  have hpos : 0 ≤ partialProd :=
    Finset.prod_nonneg (fun p h => positive p (Nat.mem_primesLE.mp h).2.two_le)
  have short (t : Finset ℕ) (n : ℕ) (hn : 499 ≤ n) (hs : t ⊆ Nat.primesLE 500) :
      partialProd * allowance n ≤ ∏ p ∈ t, term p := by
    have hu : allowance n ≤ 1 := by
      have hh : (499:ℝ) ≤ n := by exact_mod_cast hn
      have hp : (0:ℝ) < n := by linarith
      unfold allowance
      field_simp
      linarith
    refine (mul_le_of_le_one_right hpos hu).trans ?_
    exact Finset.prod_le_prod_of_subset_of_le_one₀ hs
      (fun p h => positive p (Nat.mem_primesLE.mp h).2.two_le)
      (fun p h _ => small p (Nat.mem_primesLE.mp h).2.two_le)
  induction s using Finset.induction_on_max with
  | empty => exact fun n hn _ => short ∅ n hn (Finset.empty_subset _)
  | insert p t hlt ih =>
    intro n hn hs
    have hpt := Nat.mem_primesLE.mp (hs (Finset.mem_insert_self _ _))
    by_cases h : p ≤ 500
    · apply short _ n hn
      intro q hq
      have hpr := (Nat.mem_primesLE.mp (hs hq)).2
      rcases Finset.mem_insert.mp hq with rfl|ht
      · exact Nat.mem_primesLE.mpr ⟨h,hpr⟩
      exact Nat.mem_primesLE.mpr ⟨(hlt q ht).le.trans h,hpr⟩
    have hq : t ⊆ (p-2).primesLE := by
      intro q hq
      have hl := hlt q hq
      have ht := (Nat.mem_primesLE.mp (hs (Finset.mem_insert_of_mem hq))).2
      have := ht.eq_two_or_odd
      have := hpt.2.eq_two_or_odd
      exact Nat.mem_primesLE.mpr ⟨by omega,ht⟩
    have hmono : allowance n ≤ allowance p := by
      have hp : (0:ℝ) < p := by exact_mod_cast hpt.2.pos
      unfold allowance
      exact add_le_add le_rfl (one_div_le_one_div_of_le (by positivity)
        (mul_le_mul_of_nonneg_left (by exact_mod_cast hpt.1) (by norm_num)))
    rw [Finset.prod_insert (show p ∉ t from fun h => (hlt p h).false),mul_comm (term p)]
    refine (mul_le_mul_of_nonneg_left (hmono.trans (step (n:=p-2) (by omega) (by omega))) hpos).trans ?_
    rw [← mul_assoc]
    exact mul_le_mul_of_nonneg_right (ih _ (by omega) hq) (positive p hpt.2.two_le)

theorem all_bound (S : Finset Nat.Primes) : (3736:ℝ)/10000 ≤ ∏ p ∈ S, term p.val := by
  let s := S.image Subtype.val
  let n := max 500 (s.sup id)
  have he : (∏ p ∈ S, term p.val) = ∏ p ∈ s, term p :=
    (Finset.prod_image (f:=term) (g:=Subtype.val) (s:=S) Subtype.val_injective.injOn).symm
  have hs : s ⊆ n.primesLE := by
    intro p hp
    obtain ⟨q,hq,rfl⟩ := Finset.mem_image.mp hp
    exact Nat.mem_primesLE.mpr ⟨(Finset.le_sup (f:=id) hp).trans (le_max_right _ _),q.property⟩
  have hpos : 0 ≤ partialProd :=
    Finset.prod_nonneg (fun p h => positive p (Nat.mem_primesLE.mp h).2.two_le)
  rw [he]
  refine prefix_bound.le.trans (le_trans ?_ (finite_bound s n (by unfold n;omega) hs))
  exact mul_le_mul_of_nonneg_left (le_add_of_nonneg_right (by positivity)) hpos

theorem artin_lower : (3736:ℝ)/10000 ≤ product := by
  unfold product
  by_cases h : Multipliable (fun p : Nat.Primes => term p.val)
  · exact ge_of_tendsto' h.hasProd all_bound
  rw [tprod_eq_one_of_not_multipliable h]
  norm_num

theorem margin : 7 * Real.log 2 < 13 * product := by
  linarith [artin_lower,Real.log_two_lt_d9]

#print axioms finite_bound
#print axioms artin_lower
#print axioms margin
end
end OrbitChain.Spacing.Density.Artin
