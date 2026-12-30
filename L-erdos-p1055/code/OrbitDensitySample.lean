import OrbitDensityRate
namespace OrbitChain.Spacing.Density

/-- Each prefix has to cover the last integer before the next
    prime can be used. No assertion of completeness is required. -/
def verify (D H lo Q : ℕ) : List ℕ → Bool
  | [] => decide (7*H ≤ 13*(Nat.log 2 Q+D))
  | p :: ps => decide (lo < p) && test p &&
      decide (7*(p-2) ≤ 13*(Nat.log 2 Q+D)) && verify D H p (p*Q) ps

theorem sufficient {D H lo Q l : ℕ} {ls : List ℕ} (ht : verify D H lo Q ls = true)
    (hp : Pool lo Q) (hl : lo ≤ l+1) (hh : l ≤ H) :
    ∃ S : Finset ℕ, (∀ p ∈ S, p.Prime ∧ p ≤ l+1 ∧ OrbitChain.Contact.Sweep p) ∧
      (l:ℚ) ≤ (13/7 : ℚ) * ((Nat.log 2 (∏ p ∈ S, p) : ℕ) + (D:ℚ)) := by
  induction ls generalizing lo Q with
  | nil =>
    have hu := of_decide_eq_true ht
    obtain ⟨S,hS,rfl⟩ := hp
    refine ⟨S,fun p h => ⟨(hS p h).1,(hS p h).2.1.trans hl,(hS p h).2.2⟩,?_⟩
    have hc : 7*(l:ℚ) ≤ 13*((Nat.log 2 (∏ p ∈ S,p) : ℚ)+D) := by
      exact_mod_cast (show 7*l ≤ 13*(Nat.log 2 (∏ p ∈ S,p)+D) by omega)
    linarith
  | cons p ps ih =>
    simp only [verify,Bool.and_eq_true,decide_eq_true_eq] at ht
    obtain ⟨⟨⟨h0,h1⟩,hu⟩,ht⟩ := ht
    obtain ⟨S,hS,rfl⟩ := hp
    by_cases h : p ≤ l+1
    · refine ih ht ⟨insert p S,?_,?_⟩ h
      · intro a ha
        rcases Finset.mem_insert.mp ha with rfl|ha
        · exact ⟨(test_sound h1).1,le_rfl,(test_sound h1).2⟩
        exact ⟨(hS a ha).1, (hS a ha).2.1.trans h0.le,(hS a ha).2.2⟩
      rw [Finset.prod_insert (show p ∉ S from fun h => h0.not_ge (hS p h).2.1)]
    refine ⟨S,fun a h => ⟨(hS a h).1,(hS a h).2.1.trans hl,(hS a h).2.2⟩,?_⟩
    have hc : 7*(l:ℚ) ≤ 13*((Nat.log 2 (∏ p ∈ S,p) : ℚ)+D) := by
      exact_mod_cast (show 7*l ≤ 13*(Nat.log 2 (∏ p ∈ S,p)+D) by omega)
    linarith

theorem demo : Stock (13/7) 2 250 := by
  have ht : verify 2 250 0 1 [2,3,5,11,13,19,29,37,53,59,61,67,83,101,107,
    131,139,149,163,173,179,181,197,211,227] = true := by decide +kernel
  exact fun _ hh => sufficient ht ⟨∅,by simp,by simp⟩ (Nat.zero_le _) hh

theorem demo_class (a : ℕ+) (lo : 171 ≤ (a:ℕ)) (hi : (a:ℕ) ≤ 250)
    (p : ℕ) (hp : p.Prime) (h : IsOfClass a p) : 2^((a:ℕ)+4) < p := by
  apply class_bound (q:=13/7) (D:=2) (by norm_num) (by decide)
    (fun l hl => demo l (hl.trans hi)) _ (by omega) hp h
  have hh : ceiling (13/7) 2 4 < 171 := by
    unfold ceiling envelope
    rw [show 4=(2:ℕ)^2 by decide,dyadic]
    norm_num
  exact hh.trans_le (by exact_mod_cast lo)

#print axioms sufficient
#print axioms demo
#print axioms demo_class

end OrbitChain.Spacing.Density
