import OrbitDurationParity
namespace OrbitChain.Spacing.ReturnCost.Duration.Parity
open OrbitChain.Contact
variable {i j k n u w t : ℕ} {L X : ℕ → ℕ} {E : ℕ → ℕ → ℕ}

theorem duration (hc : Clean 13 2145)
    (hp : PathData n L X E) (hi : i < j) (hj : j ≤ n)
    (ha : 2145 ∣ X i-1) (hn : ∀ k, i < k → k < j → ¬ 2145 ∣ X k-1) :
    2^span L i j * v (span L i j) (X j%2145) ≤ (E i j)^3 := by
  induction j with
  | zero => omega
  | succ j ih =>
    have hh := hp i (by omega)
    obtain ⟨hd,he⟩ := hh.link j hj
    rw [he]
    rcases (show i ≤ j by omega).eq_or_lt with rfl|hlt
    · rw [single,pow_one]
      apply begin_edge hd (by omega)
      rw [residue (by decide) (by omega),Nat.add_sub_cancel_left]
      exact dvd_mul_of_dvd_right ha _
    obtain ⟨hg,hu⟩ := hh.rest j hlt (by omega)
    have hne := hn j hlt (by omega)
    have hm := ladder (span L i j) hc hg hu hne
    have := Nat.le_mul_of_pos_left (X j-1) (Nat.two_pow_pos (L j))
    have ht := later (span L i j+L j) (by omega : 1 ≤ E j (j+1)) (by omega)
      (hc _ (hu.2 _ le_rfl) (by omega)) (off valid2145 hne (L j))
    have hq := ih hlt (by omega) (fun k hk hk' => hn k hk (by omega))
    rw [cut L hlt (show j < j+1 by omega),single,pow_succ,pow_add,hh.mult j _ hlt (by omega) hj,mul_pow]
    calc
      _ = 2^span L i j * 2^L j * (2 * v (span L i j+L j+1) ((2*E j (j+1)*(1+2^L j*(X j-1))-1)%2145)) := by rw [Nat.mul_assoc _ 2]
      _ ≤ 2^span L i j * 2^L j * ((E j (j+1))^3 * v (span L i j+L j) ((1+2^L j*(X j-1))%2145)) := Nat.mul_le_mul_left _ ht
      _ = (E j (j+1))^3 * (2^span L i j * (2^L j * v (span L i j+L j) ((1+2^L j*(X j-1))%2145))) := by ring
      _ ≤ (E j (j+1))^3 * ((E i j)^3) := Nat.mul_le_mul_left _
        ((Nat.mul_le_mul_left _ hm).trans hq)
      _ = _ := by ring


theorem cap12 (hp : PathData n L X E) (hi : i < j) (hj : j ≤ n)
    (hl : 11 ≤ min (L i) (L j)) (he : E i j < 2^(12+1)) :
    span L i j ≤ 15 := by
  have hh := cap2145 (w:=12) hp hi hj hl (by decide) he
  rw [show f2145 12 = 16 by decide +kernel] at hh
  by_contra! hbad
  have heq : span L i j = 16 := by omega
  let st : Finset ℕ := {3,5,11,13}
  have hQ : 2145 = ∏ p ∈ st, p := by unfold st;decide +kernel
  have hst (p : ℕ) (h : p ∈ st) : p.Prime ∧ p ≤ 13 ∧ Sweep p := by
    simp [st] at h
    rcases h with rfl|rfl|rfl|rfl <;> exact ⟨by decide,by decide,by decide +kernel⟩
  have hc : Clean 13 2145 := clean_of_product st
    (fun p hh => ⟨(hst p hh).1.pos,(hst p hh).2.1⟩) hQ
  have hd {l x : ℕ} (ht : x=1 ∨ Pure l x) (h1 : 11 ≤ l) : 2145 ∣ x-1 := by
    rcases ht with rfl|ht
    · simp
    rw [hQ]
    apply sweep_product st _ ht.2
    intro p hu
    obtain ⟨h3,h4,h5⟩ := hst p hu
    exact ⟨h3,h4.trans_lt (enough ht (by decide : 13 ≤ 19) (by omega) (by omega)),by omega,h5⟩
  have cl := hp i (by omega)
  have ha := hd cl.left (by omega)
  have hb := hd (Or.inr (cl.rest j hi hj).2) (by omega)
  have hne (k : ℕ) (hik : i < k) (hkj : k < j) (hdiv : 2145 ∣ X k-1) : False := by
    have h₁ := price hc test2145 hp hik (by omega) ha hdiv
    have h₂ := price hc test2145 hp hkj hj hdiv hb
    rw [cl.mult _ _ hik hkj hj] at he
    have := Nat.mul_le_mul h₁ h₂
    omega
  have ht := duration hc hp hi hj ha hne
  have hx := (cl.rest j hi hj).1
  rw [heq,(residue (by decide) (by omega : 1 ≤ X j)).mpr hb,terminal] at ht
  have := ht.trans (Nat.pow_le_pow_left (by omega : E i j ≤ 8191) 3)
  exact (by decide : ¬ (2:ℕ)^16 * 8388608 ≤ 8191^3) this

#print axioms duration
#print axioms cap12
end OrbitChain.Spacing.ReturnCost.Duration.Parity
