import OrbitReturnCost

/- Direct forms for prime classes and for any descent. -/
namespace OrbitChain.Spacing.ReturnCost
open OrbitChain.Global

variable {u : ℕ → ℕ} {s : ℕ}

theorem base345 : 20*speed 345*2^345 ≤ tower 5 := by
  rw [tower,speed]
  apply le_trans (Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (by decide : 20 ≤ 2^5)))
  rw [← pow_add,← pow_add]
  exact Nat.pow_le_pow_right (by decide) (by decide +kernel)

theorem descent_345 (h : Descent u s) (hlen : 2 ≤ s) :
    2^(s+345*(Lstar (s+1)-5)) < u 0 := by
  let m := s-2
  have hm : m ≤ s := Nat.sub_le _ _
  have hh : Descent u m := ⟨fun i hi => h.1 i (hi.trans hm),fun i hi => h.2 i (hi.trans_le hm)⟩
  have hl (i : ℕ) (hi : i ≤ m) : 5 ≤ u i := by
    have ht := size h (hi.trans hm)
    have h2 := Nat.pow_le_pow_right (by decide : 0 < 2) (by unfold m at hi;omega : 2 ≤ s-i)
    omega
  obtain ⟨e,he⟩ := to_up hh hl
  obtain ⟨hc,ha,hu⟩ := speed_conditions (by decide : 1 ≤ 345)
  have hx := hl m le_rfl
  have hr : s+1 ≤ u m+0+m := by unfold m at *;omega
  obtain ⟨k,hk⟩ := greedy (le_refl 345) (by decide) (Up.nil (by omega) (hh.1 m le_rfl)) ha he hr
  rw [one_mul] at hk
  have ht := (basic he).2.2.2.2.2.2.2
  have hy := hl 0 (Nat.zero_le _)
  have hg : 2^s*(u m-1)*e < 4*u 0 := by
    rw [show s=m+2 by unfold m;omega,pow_add]
    have hlt : 2^m*(u m-1)*e < u 0 := by omega
    nlinarith
  obtain ⟨d,h1,h2⟩ := tower_top hk hc ha hu hx base345 hg
  have hl : Lstar (s+1) ≤ 5+d := by
    apply Nat.sInf_le
    change s+1 ≤ Nat.rec 1 (fun _ t => 2^t) (5+d)
    rw [← tower_rec]
    exact h1
  apply lt_of_le_of_lt _ h2
  rw [← pow_mul,← pow_add]
  exact Nat.pow_le_pow_right (by decide) (by omega)

/-- Expanded statement with the class recursion and both tower functions
    local to the proposition. No imported project lemma is required. -/
theorem expanded_345 :
    let Class : ℕ+ → ℕ → Prop := fun r =>
      PNat.caseStrongInductionOn (p := fun _ => ℕ → Prop) r
        (fun p => (p+1).primeFactors ⊆ {2,3})
        (fun n H p =>
          (∀ m : ℕ+, ∀ hm : m ≤ n, ¬ H m hm p) ∧
          (∀ q ∈ (p+1).primeFactors, ∃ m : ℕ+, ∃ hm : m ≤ n, H m hm q) ∧
          (∃ q ∈ (p+1).primeFactors, ∀ m : ℕ+, ∀ hm : m ≤ n, H m hm q → m = n))
    let U : ℕ → ℕ := fun h => Nat.rec 1 (fun _ z => 2^z) h
    let L : ℕ → ℕ := fun a => sInf {j : ℕ | a ≤ U j}
    ∀ r : ℕ+, 2 ≤ (r : ℕ) → ∀ p : ℕ, p.Prime → Class r p →
      2^((r : ℕ)+1+345*(L r-5)) < p := by
  exact class_345

#print axioms base345
#print axioms descent_345
#print axioms expanded_345

end OrbitChain.Spacing.ReturnCost
