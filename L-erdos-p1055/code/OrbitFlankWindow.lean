import OrbitMeet29

/- At each endpoint use a window of t+1 units. A left window only
   constrains the departure vertex. A right window imposes a high
   arrival price. Neither endpoint has to be fixed modulo Q. -/
namespace OrbitChain.Spacing.ReturnCost.Flank

variable {Q C t P x y d n i j l b : ℕ} {D : ℕ → ℕ}
variable {L X : ℕ → ℕ} {E : ℕ → ℕ → ℕ}

def window (Q t a : ℕ) : Bool :=
  (List.range (t+1)).all fun k => decide (Nat.gcd (1+2^k*a) Q = 1)

def ends (Q C t : ℕ) (D : ℕ → ℕ) : Bool :=
  (List.range Q).all fun a =>
    !window Q t a ||
      (decide (C ≤ D ((1+a)%Q)) &&
        (List.range C).all fun d =>
          decide (2 ≤ d → D (edge Q ((1+2^t*a)%Q) d) ≤ d))

def Good (P Q C t : ℕ) (D : ℕ → ℕ) : Prop :=
  P ≤ 13 ∧ (2 ≤ t ∧ P ≤ 7 ∨ 3 ≤ t) ∧ Clean P Q ∧
  check Q C D = true ∧ ends Q C t D = true

theorem large (h : Good P Q C t D) (hx : Pure l x) (ht : t ≤ l) : P < x := by
  have hp := h.1
  have hh := hx.1
  by_cases hl : 3 ≤ l
  · have := FiniteCost.fifteen hx hl;omega
  have hh' := h.2.1
  have h0 := hx.2 0 (by omega)
  have h1 := hx.2 1 (by omega)
  have h2 := hx.2 2 (by omega)
  by_contra! hle
  have hx7 : x ≤ 7 := by omega
  interval_cases x <;> revert h0 h1 h2 <;> decide

theorem win (h : Good P Q C t D) (hx : x=1 ∨ Pure l x) (hu : b+t ≤ l) :
    window Q t ((2^b*(x-1))%Q) = true := by
  have hc := h.2.2.1
  apply List.all_eq_true.mpr
  intro k hk
  apply decide_eq_true
  have hk' := List.mem_range.mp hk
  rcases hx with rfl|hx
  · simp
  have hs : P < x := large (P:=P) (Q:=Q) (C:=C) (D:=D) (t:=t) h hx (by omega)
  have h0 := Nat.le_mul_of_pos_left (x-1) (Nat.two_pow_pos (b+k))
  have hg := hc _ (hx.2 (b+k) (by omega)) (by omega)
  rw [Nat.coprime_iff_gcd_eq_one,pow_add,show 2^b*2^k*(x-1)=2^k*(2^b*(x-1)) by ring] at hg
  rw [Nat.gcd_comm,Nat.gcd_rec Q,Nat.add_mod,Nat.mul_mod_mod,← Nat.add_mod,← Nat.gcd_rec,Nat.gcd_comm Q]
  exact hg

theorem arrive (h : Good P Q C t D) (hx : Pure l x) (ht : t ≤ l) :
    C ≤ D (x%Q) := by
  have hw := win h (Or.inr hx) (by omega : 0+t ≤ l)
  have hq := (info h.2.2.2.1).1
  have he := List.all_eq_true.mp h.2.2.2.2 _ (List.mem_range.mpr
    (Nat.mod_lt (2^0*(x-1)) (by omega : 0<Q)))
  rw [hw] at he
  simp only [Bool.not_true,Bool.false_or,Bool.and_eq_true,decide_eq_true_eq] at he
  have hh := he.1
  rw [pow_zero,one_mul,Nat.add_mod_mod,show 1+(x-1)=x by have := hx.1;omega] at hh
  exact hh

theorem leave (h : Good P Q C t D) (hx : x=1 ∨ Pure l x) (ht : t ≤ l) (hd : 2 ≤ d) :
    D ((2*d*(1+2^l*(x-1))-1)%Q) ≤ d := by
  have hq := (info h.2.2.2.1).1
  by_cases hlt : d < C
  · let b := l-t
    have hl : b+t=l := Nat.sub_add_cancel ht
    have hw := win h hx hl.le
    have he := List.all_eq_true.mp h.2.2.2.2 _ (List.mem_range.mpr
      (Nat.mod_lt (2^b*(x-1)) (by omega : 0<Q)))
    rw [hw] at he
    simp only [Bool.not_true,Bool.false_or,Bool.and_eq_true,decide_eq_true_eq] at he
    have h1 := of_decide_eq_true (List.all_eq_true.mp he.2 _ (List.mem_range.mpr hlt))
    have h2 : (1+2^t*((2^b*(x-1))%Q))%Q = (1+2^l*(x-1))%Q := by
      rw [Nat.add_mod,Nat.mul_mod_mod,← Nat.add_mod,← hl,pow_add]
      ring_nf
    rw [edge_mod hq (by omega) (by omega),← h2]
    exact h1 hd
  exact ((state h.2.2.2.1 (Nat.mod_lt _ (by omega))).1.1).trans (by omega)

structure Clip (i n : ℕ) (L X : ℕ → ℕ) (E : ℕ → ℕ → ℕ) : Prop where
  left : X i=1 ∨ Pure (L i) (X i)
  rest : ∀ k, i<k → k≤n → 13 < X k ∧ Pure (L k) (X k)
  link : ∀ k, k<n → 2 ≤ E k (k+1) ∧ X (k+1)=2*E k (k+1)*(1+2^(L k)*(X k-1))-1
  mult : ∀ k j, i<k → k<j → j≤n → E i j=E i k*E k j

theorem real (h : Runs n L X E) (hi : i ≤ n) : Clip i n L X E := by
  refine ⟨Or.inr (h.pure i hi),?_,h.link,h.mult i⟩
  intro k hik hk
  refine ⟨?_,h.pure k hk⟩
  cases k with
  | zero => omega
  | succ k =>
    obtain ⟨hd,he⟩ := h.link k hk
    have hx := (h.pure k (by omega)).1
    have h1 := Nat.le_mul_of_pos_left (X k-1) (Nat.two_pow_pos (L k))
    have h2 := Nat.mul_le_mul_right (1+2^(L k)*(X k-1)) (show 4 ≤ 2*E k (k+1) by omega)
    omega

theorem virtual (h : Marked n L X E) (hb : 19 < X 1) (hi : i ≤ n) : Clip i n L X E := by
  refine ⟨?_,fun k hik hk => ⟨lt_trans (by decide : 13 < 19)
    (Wide.big h hb hk (by omega)),h.pure k (by omega) hk⟩,h.link,h.mult i⟩
  by_cases h0 : i=0
  · exact Or.inl (h0.symm ▸ h.first)
  exact Or.inr (h.pure i (by omega) hi)

theorem reach (h : Good P Q C t D) (hp : Clip i n L X E)
    (hij : i < j) (hj : j ≤ n) (ha : t ≤ L i) : D (X j%Q) ≤ E i j := by
  induction j with
  | zero => omega
  | succ j ih =>
    obtain ⟨hd,he⟩ := hp.link j hj
    rw [he]
    rcases (show i ≤ j by omega).eq_or_lt with rfl|hlt
    · exact leave h hp.left ha hd
    have hc := h.2.2.1
    have hv := h.2.2.2.1
    obtain ⟨hx,hp'⟩ := hp.rest j hlt (by omega)
    have hgt := h.1.trans_lt hx
    have hm := pure_cost hc hv hgt hp'
    have hz := Nat.le_mul_of_pos_left (X j-1) (Nat.two_pow_pos (L j))
    have ht := step hv (by omega) (hc _ (hp'.2 _ le_rfl) (by omega)) (by omega : 1 ≤ E j (j+1))
    rw [hp.mult j _ hlt (by omega) hj, Nat.mul_comm (E i j)]
    exact ht.trans (Nat.mul_le_mul_left _ (hm.trans (ih hlt (by omega))))

theorem charge (h : Good P Q C t D) (hp : Clip i n L X E)
    (hij : i < j) (hj : j ≤ n) (ha : t ≤ min (L i) (L j)) : C ≤ E i j :=
  (arrive h (hp.rest j hij hj).2 (by omega)).trans (reach h hp hij hj (by omega))

#print axioms large
#print axioms win
#print axioms arrive
#print axioms leave
#print axioms real
#print axioms virtual
#print axioms reach
#print axioms charge

end OrbitChain.Spacing.ReturnCost.Flank
