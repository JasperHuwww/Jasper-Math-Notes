import OrbitArtinConstant
import OrbitArtinCount

namespace OrbitChain.Spacing.Density.Artin
open Filter Topology
noncomputable section

/-- This is the type of the Goldbach theorem
    Conjectures.MathEncyclopedia.ArtinConstantNonpower.
    The local proof takes a term of this type as an explicit input. -/
def Source : Prop := (by
  classical
  exact
    ∀ a u b : ℤ, a = u*b^2 → (∀ (v : ℤ) (j : ℕ), j ≠ 1 → a ≠ v^j) → Squarefree u → u % 4 ≠ 1 →
      let rate := fun N : ℕ =>
        let P := (Finset.range N).filter Nat.Prime
        ((P.filter (fun p => orderOf (a : ZMod p) = p-1)).card : ℝ) / P.card
      let A := ∏' p : Nat.Primes, (1 - 1 / ((p.val:ℝ)*(p.val-1)))
      Filter.Tendsto rate Filter.atTop (nhds (A)))

theorem nonpower (v : ℤ) (j : ℕ) (hj : j ≠ 1) : (2 : ℤ) ≠ v^j := by
  intro h
  have hh := congrArg Int.natAbs h.symm
  rw [Int.natAbs_pow] at hh
  exact hj (Nat.prime_two.pow_eq_iff.mp hh).2

theorem counts (h : Source) :
    Tendsto (fun n => ((full n).card:ℝ) / n.primeCounting) atTop (𝓝 product) := by
  classical
  unfold Source at h
  have ht := h 2 2 1 (by norm_num) nonpower Int.prime_two.squarefree (by decide)
  have he : Tendsto (fun n : ℕ => n+1) atTop atTop :=
    tendsto_atTop_mono (fun n => Nat.le_succ n) tendsto_id
  have hh := ht.comp he
  refine hh.congr fun n => ?_
  rw [← Nat.primesLE_card_eq_primeCounting]
  simp only [Function.comp_apply,full,Nat.primesLE,Nat.primesBelow,Int.cast_ofNat]

theorem weighted (h : Source) :
    Tendsto (fun n => Real.log (∏ p ∈ full n,p : ℕ) / n) atTop (𝓝 product) :=
  log_limit sub (counts h)

theorem log_cost (n : ℕ) (hn : 0 < n) :
    Real.log n - Real.log 2 < (Nat.log 2 n : ℝ) * Real.log 2 := by
  have hu : (n:ℝ) < 2^(Nat.log 2 n+1) := by
    exact_mod_cast Nat.lt_pow_succ_log_self (by decide : 1 < 2) n
  have hh := Real.log_lt_log (by exact_mod_cast hn) hu
  rw [Real.log_pow,Nat.cast_add,Nat.cast_one] at hh
  linarith

theorem transfer {a : ℝ} {q : ℚ} (hq : 0 < q)
    (hw : Tendsto (fun n : ℕ => Real.log (∏ p ∈ full n,p : ℕ) / n) atTop (𝓝 a))
    (ha : Real.log 2 < (q:ℝ)*a) : Rate q := by
  have ht : Tendsto (fun n : ℕ => Real.log 2 / n) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_natCast_atTop_atTop (R:=ℝ))
  have hl := (hw.sub ht).const_mul (q:ℝ)
  rw [sub_zero] at hl
  obtain ⟨N,hN⟩ := eventually_atTop.1
    ((hl.eventually (lt_mem_nhds ha)).and (eventually_gt_atTop 0))
  refine ⟨N,fun n hn => ⟨full n,sweep n,?_⟩⟩
  let z := ∏ p ∈ full n,p
  have hz : 0 < z := Finset.prod_pos fun p hp => (sweep n p hp).1.pos
  have h₁ : Real.log 2 < (q:ℝ)*(Real.log z / n - Real.log 2 / n) := (hN n hn).1
  rw [← sub_div,← mul_div_assoc,lt_div_iff₀ (by exact_mod_cast (hN n hn).2 : 0 < (n:ℝ))] at h₁
  have h₂ := h₁.trans (mul_lt_mul_of_pos_left (log_cost z hz) (by exact_mod_cast hq : (0:ℝ)<q))
  rw [mul_comm (Real.log 2),← mul_assoc] at h₂
  have h₃ : (n:ℝ) ≤ (q:ℝ)*(Nat.log 2 z:ℝ) :=
    le_of_lt (lt_of_mul_lt_mul_right h₂ (Real.log_pos (by norm_num : (1:ℝ)<2)).le)
  exact_mod_cast h₃

theorem rate_of_source (h : Source) : Rate (13/7) := by
  apply transfer (by norm_num) (weighted h)
  push_cast
  linarith [margin]

theorem uniform_of_source (h : Source) :
    ∃ C : ℕ, 0 < C ∧ ∀ a : ℕ+, 2 ≤ (a:ℕ) → ∀ p : ℕ, p.Prime → IsOfClass a p →
      (a:ℕ)^20 ≤ C * (Nat.log 2 p-(a:ℕ))^39 :=
  uniform (rate_of_source h)

#print axioms nonpower
#print axioms counts
#print axioms weighted
#print axioms transfer
#print axioms rate_of_source
#print axioms uniform_of_source
end
end OrbitChain.Spacing.Density.Artin
