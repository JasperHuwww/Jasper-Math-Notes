import OrbitReturnCost

/- Multiplicative potentials for the duration of a first return.
   An edge x -> 2*d*x-1 has price d^a / b. -/
namespace OrbitChain.Spacing.ReturnCost.Duration

variable {Q a b S C u d x P l : ℕ} {V J : ℕ → ℕ}

def source (S : ℕ) (V : ℕ → ℕ) (u : ℕ) := if u=1 then S else V u

def row (Q a b S C : ℕ) (V J : ℕ → ℕ) (u : ℕ) : Bool :=
  decide (V u ≤ C) &&
    (decide (Nat.gcd u Q ≠ 1) ||
      (decide (b*C ≤ (J u)^a * source S V u) &&
        ((List.range (J u)).all fun d =>
          decide ((1 ≤ d ∧ (u=1 → 2 ≤ d)) →
            b * V (edge Q u d) ≤ d^a * source S V u))))

def Valid (Q a b S C : ℕ) (V J : ℕ → ℕ) :=
  1 < Q ∧ Q.Coprime 2 ∧ 0 < b ∧ (List.range Q).all (row Q a b S C V J) = true

theorem row_ok (h : Valid Q a b S C V J) (hu : u < Q) :
    V u ≤ C ∧ (Nat.gcd u Q = 1 →
      b*C ≤ (J u)^a * source S V u ∧
      ∀ d < J u, 1 ≤ d ∧ (u=1 → 2 ≤ d) → b * V (edge Q u d) ≤ d^a * source S V u) := by
  have hh := List.all_eq_true.mp h.2.2.2 _ (List.mem_range.mpr hu)
  simp only [row,Bool.and_eq_true,Bool.or_eq_true,decide_eq_true_eq,List.all_eq_true,
    List.mem_range] at hh
  exact ⟨hh.1,fun hg => hh.2.resolve_left (by simp [hg])⟩

theorem paid (h : Valid Q a b S C V J) (hu : u < Q) (hc : Nat.gcd u Q = 1)
    (hd : 1 ≤ d) (he : u=1 → 2 ≤ d) :
    b * V (edge Q u d) ≤ d^a * source S V u := by
  obtain ⟨hl,ht⟩ := (row_ok h hu).2 hc
  by_cases hk : d < J u
  · exact ht d hk ⟨hd,he⟩
  have hq := h.1
  have h₁ : edge Q u d < Q := Nat.mod_lt _ (by omega)
  exact (Nat.mul_le_mul_left b (row_ok h h₁).1).trans
    (hl.trans (Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (by omega) _)))

theorem begin_edge (h : Valid Q a b S C V J) (hd : 2 ≤ d) (hx : 1 ≤ x) (hm : x%Q=1) :
    b * V ((2*d*x-1)%Q) ≤ d^a * S := by
  rw [edge_mod h.1 hx (by omega),hm]
  simpa [source] using paid h h.1 (by simp) (by omega : 1 ≤ d) (fun _ => hd)

theorem later (h : Valid Q a b S C V J) (hd : 1 ≤ d) (hx : 1 ≤ x)
    (hc : x.Coprime Q) (hm : x%Q ≠ 1) :
    b * V ((2*d*x-1)%Q) ≤ d^a * V (x%Q) := by
  have hu := Nat.mod_lt x (by have := h.1;omega : 0 < Q)
  have hg : Nat.gcd (x%Q) Q = 1 := by rw [← Nat.gcd_rec,Nat.gcd_comm];exact hc
  rw [edge_mod h.1 hx hd]
  simpa [source,hm] using paid h hu hg hd (fun h => (hm h).elim)

theorem residue (hq : 1 < Q) (hx : 1 ≤ x) : x%Q = 1 ↔ Q ∣ x-1 := by
  rw [← Nat.modEq_iff_dvd' hx]
  change x%Q = 1 ↔ 1%Q = x%Q
  rw [Nat.mod_eq_of_lt hq,eq_comm]

theorem off (h : Valid Q a b S C V J) (hx : ¬ Q ∣ x-1) (t : ℕ) :
    (1+2^t*(x-1))%Q ≠ 1 := by
  intro he
  have hh := (residue h.1 (by omega)).mp he
  rw [Nat.add_sub_cancel_left] at hh
  exact hx ((h.2.1.pow_right t).dvd_of_dvd_mul_left hh)

theorem ladder (h : Valid Q a b S C V J) (hc : Clean P Q)
    (hx : P < x) (hp : Pure l x) (hne : ¬ Q ∣ x-1) :
    b^l * V ((1+2^l*(x-1))%Q) ≤ V (x%Q) := by
  suffices hh : ∀ t ≤ l, b^t * V ((1+2^t*(x-1))%Q) ≤ V (x%Q) from hh l le_rfl
  intro t ht
  induction t with
  | zero => simp [show 1+(x-1)=x by omega]
  | succ t ih =>
    have := Nat.le_mul_of_pos_left (x-1) (Nat.two_pow_pos t)
    have hg := later h (le_refl 1) (by omega) (hc _ (hp.2 t (by omega)) (by omega))
      (off h hne t)
    rw [Nat.mul_one,one_pow,one_mul] at hg
    rw [pow_succ b,pow_succ' 2,Nat.mul_assoc 2,show 1+2*(2^t*(x-1))=2*(1+2^t*(x-1))-1 by omega,
      Nat.mul_assoc]
    exact (Nat.mul_le_mul_left _ hg).trans (ih (by omega))

#print axioms paid
#print axioms begin_edge
#print axioms later
#print axioms ladder
end OrbitChain.Spacing.ReturnCost.Duration
