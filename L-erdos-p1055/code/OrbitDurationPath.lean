import OrbitDurationLabel
import OrbitFlankWindow

namespace OrbitChain.Spacing.ReturnCost.Duration
open OrbitChain.Contact

variable {Q a b S C P R i j k n u w t : ℕ} {V J D : ℕ → ℕ}
variable {L X : ℕ → ℕ} {E : ℕ → ℕ → ℕ}

def PathData (n : ℕ) (L X : ℕ → ℕ) (E : ℕ → ℕ → ℕ) :=
  ∀ i ≤ n, Flank.Clip i n L X E

def span (L : ℕ → ℕ) (i j : ℕ) := j-i + inner L i j

theorem single (L : ℕ → ℕ) (i : ℕ) : span L i (i+1) = 1 := by
  have he : Finset.Ioo i (i+1) = ∅ := by ext t; simp
  simp [span,inner,he]

theorem cut (L : ℕ → ℕ) (hi : i < k) (hk : k < j) :
    span L i j = span L i k + L k + span L k j := by
  unfold span
  rw [split L hi hk]
  omega

theorem price (hc : Clean 13 Q) (h : check Q R D = true)
    (hp : PathData n L X E) (hi : i < j) (hj : j ≤ n)
    (ha : Q ∣ X i-1) (hb : Q ∣ X j-1) : R ≤ E i j := by
  have hr : D (X j%Q) ≤ E i j := by
    clear hb
    induction j with
    | zero => omega
    | succ j ih =>
      have hh := hp i (by omega)
      obtain ⟨hd,he⟩ := hh.link j hj
      rw [he]
      rcases (show i ≤ j by omega).eq_or_lt with rfl|hlt
      · apply start h (by omega) _ hd
        rw [residue (info h).1 (by omega),Nat.add_sub_cancel_left]
        exact dvd_mul_of_dvd_right ha _
      obtain ⟨hg,hu⟩ := hh.rest j hlt (by omega)
      have hm := pure_cost hc h hg hu
      have := Nat.le_mul_of_pos_left (X j-1) (Nat.two_pow_pos (L j))
      have ht := step h (by omega) (hc _ (hu.2 _ le_rfl) (by omega)) (by omega : 1 ≤ E j (j+1))
      rw [hh.mult j _ hlt (by omega) hj,Nat.mul_comm (E i j)]
      exact ht.trans (Nat.mul_le_mul_left _ (hm.trans (ih hlt (by omega))))
  have hx := ((hp i (by omega)).rest j hi hj).1
  rw [(residue (info h).1 (by omega : 1 ≤ X j)).mpr hb,(info h).2.2] at hr
  exact hr

theorem duration (hv : Valid Q a b S C V J) (hc : Clean 13 Q)
    (hp : PathData n L X E) (hi : i < j) (hj : j ≤ n)
    (ha : Q ∣ X i-1) (hn : ∀ k, i < k → k < j → ¬ Q ∣ X k-1) :
    b^span L i j * V (X j%Q) ≤ (E i j)^a*S := by
  induction j with
  | zero => omega
  | succ j ih =>
    have hh := hp i (by omega)
    obtain ⟨hd,he⟩ := hh.link j hj
    rw [he]
    rcases (show i ≤ j by omega).eq_or_lt with rfl|hlt
    · rw [single,pow_one]
      apply begin_edge hv hd (by omega)
      rw [residue hv.1 (by omega),Nat.add_sub_cancel_left]
      exact dvd_mul_of_dvd_right ha _
    obtain ⟨hg,hu⟩ := hh.rest j hlt (by omega)
    have hne := hn j hlt (by omega)
    have hm := ladder hv hc hg hu hne
    have := Nat.le_mul_of_pos_left (X j-1) (Nat.two_pow_pos (L j))
    have ht := later hv (by omega : 1 ≤ E j (j+1)) (by omega)
      (hc _ (hu.2 _ le_rfl) (by omega)) (off hv hne (L j))
    have hq := ih hlt (by omega) (fun k hk hk' => hn k hk (by omega))
    rw [cut L hlt (show j < j+1 by omega),single,pow_succ,pow_add,hh.mult j _ hlt (by omega) hj,mul_pow]
    calc
      _ = b^span L i j * b^L j * (b * V ((2*E j (j+1)*(1+2^L j*(X j-1))-1)%Q)) := by rw [Nat.mul_assoc _ b]
      _ ≤ b^span L i j * b^L j * ((E j (j+1))^a * V ((1+2^L j*(X j-1))%Q)) := Nat.mul_le_mul_left _ ht
      _ = (E j (j+1))^a * (b^span L i j * (b^L j * V ((1+2^L j*(X j-1))%Q))) := by ring
      _ ≤ (E j (j+1))^a * ((E i j)^a*S) := Nat.mul_le_mul_left _
        ((Nat.mul_le_mul_left _ hm).trans hq)
      _ = _ := by ring

/-- Two nontrivial trips to 1 would cost at least R squared. -/
theorem first_return (hv : Valid Q a b S C V J) (hc : Clean 13 Q)
    (h : check Q R D = true) (hp : PathData n L X E) (hi : i < j) (hj : j ≤ n)
    (ha : Q ∣ X i-1) (hb : Q ∣ X j-1) (he : E i j < R*R) :
    R ≤ E i j ∧ b^span L i j * V 1 ≤ (E i j)^a*S := by
  have hne (k : ℕ) (hik : i < k) (hkj : k < j) (hdiv : Q ∣ X k-1) : False := by
    have h₁ := price hc h hp hik (by omega) ha hdiv
    have h₂ := price hc h hp hkj hj hdiv hb
    rw [(hp i (by omega)).mult _ _ hik hkj hj] at he
    exact he.not_ge (Nat.mul_le_mul h₁ h₂)
  have ht := duration hv hc hp hi hj ha hne
  have hx := ((hp i (by omega)).rest j hi hj).1
  rw [(residue hv.1 (by omega : 1 ≤ X j)).mpr hb] at ht
  exact ⟨price hc h hp hi hj ha hb,ht⟩

def Bands (a b S R U W : ℕ) (f : ℕ → ℕ) : Prop :=
  2^(W+1) ≤ R*R ∧ ((List.range (W+1)).all fun w =>
    decide (2^(w+1) ≤ R ∨ (2^(w+1)-1)^a*S < b^(f w+1)*U)) = true

theorem bound {W : ℕ} {f : ℕ → ℕ}
    (st : Finset ℕ) (hst : ∀ p ∈ st, p.Prime ∧ p ≤ P ∧ Sweep p)
    (hQ : Q = ∏ p ∈ st, p) (hP : P ≤ 13)
    (h : check Q R D = true) (hv : Valid Q a b S C V J) (hf : Bands a b S R (V 1) W f)
    (hp : PathData n L X E) (hi : i < j) (hj : j ≤ n)
    (hl : 3 ≤ min (L i) (L j)) (hl' : P ≤ min (L i) (L j)+2)
    (hw : w ≤ W) (he : E i j < 2^(w+1)) : span L i j ≤ f w := by
  have hc : Clean 13 Q := clean_of_product st
    (fun p hh => ⟨(hst p hh).1.pos,(hst p hh).2.1.trans hP⟩) hQ
  have hd {l x : ℕ} (ht : x=1 ∨ Pure l x) (h1 : 3 ≤ l) (h2 : P ≤ l+2) : Q ∣ x-1 := by
    rcases ht with rfl|ht
    · simp
    rw [hQ]
    apply sweep_product st _ ht.2
    intro p hu
    obtain ⟨h3,h4,h5⟩ := hst p hu
    exact ⟨h3,h4.trans_lt (enough ht (by omega : P ≤ 19) h2 h1),h4.trans h2,h5⟩
  have cl := hp i (by omega)
  have h₁ := hd cl.left (by omega) (by omega)
  have h₂ := hd (Or.inr (cl.rest j hi hj).2) (by omega) (by omega)
  have hh := he.trans_le ((Nat.pow_le_pow_right (by decide : 0 < 2)
    (Nat.succ_le_succ hw)).trans hf.1)
  obtain ⟨hlo,hup⟩ := first_return hv hc h hp hi hj h₁ h₂ hh
  have hb := of_decide_eq_true (List.all_eq_true.mp hf.2 w (List.mem_range.mpr (by omega)))
  have ht := hb.resolve_left (by omega)
  by_contra! hbad
  have hu := Nat.mul_le_mul_right S (Nat.pow_le_pow_left (by omega : E i j ≤ 2^(w+1)-1) a)
  exact ht.not_ge ((Nat.mul_le_mul_right _ (Nat.pow_le_pow_right hv.2.2.1 hbad)).trans
    (hup.trans hu))

#print axioms price
#print axioms duration
#print axioms first_return
#print axioms bound
end OrbitChain.Spacing.ReturnCost.Duration
