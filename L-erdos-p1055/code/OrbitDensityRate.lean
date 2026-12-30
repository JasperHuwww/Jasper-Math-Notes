import OrbitDensityGain

/- The only asymptotic input concerns products over full-order primes.
   Each individual conclusion uses a finite portion of that input. -/
namespace OrbitChain.Spacing.Density
open OrbitChain.Contact

def Rate (q : ℚ) : Prop :=
  ∃ N : ℕ, ∀ l ≥ N, ∃ S : Finset ℕ,
    (∀ p ∈ S, p.Prime ∧ p ≤ l+1 ∧ Sweep p) ∧
    (l : ℚ) ≤ q * (Nat.log 2 (∏ p ∈ S, p) : ℚ)

theorem stock_of_rate {q : ℚ} (hq : 1 ≤ q) (h : Rate q) :
    ∃ D : ℕ, 2 ≤ D ∧ ∀ H, Stock q D H := by
  obtain ⟨N,hN⟩ := h
  refine ⟨N+2,by omega,?_⟩
  intro H l _
  by_cases hl : l < N
  · refine ⟨∅,by simp,?_⟩
    simp only [Finset.prod_empty,show Nat.log 2 1=0 by decide,Nat.cast_zero,zero_add]
    exact (show (l:ℚ) ≤ ((N+2:ℕ):ℚ) by exact_mod_cast (show l ≤ N+2 by omega)).trans
      (le_mul_of_one_le_left (Nat.cast_nonneg (α:=ℚ) (N+2)) hq)
  obtain ⟨S,hS,he⟩ := hN l (by omega)
  exact ⟨S,hS,he.trans (mul_le_mul_of_nonneg_left (le_add_of_nonneg_right
    (Nat.cast_nonneg _)) (by linarith))⟩

theorem base_log {a : ℕ+} {p : ℕ} (ha : 2 ≤ (a:ℕ)) (hp : p.Prime) (h : IsOfClass a p) :
    (a:ℕ)+1 ≤ Nat.log 2 p := by
  have hl : 5 ≤ p := by
    induction a generalizing p with
    | one => exact False.elim ((by decide : ¬2 ≤ ((1 : ℕ+) : ℕ)) ha)
    | succ r _ => exact (next_prime hp h).1
  obtain ⟨x,e,hx,he⟩ := class_path hp hl h
  have hu := basic he
  apply Nat.le_log_of_pow_le (by decide)
  rw [show (a:ℕ)+1 = (a:ℕ)-1+2 by omega,pow_add]
  exact ((Nat.mul_le_mul_left _ (show 2^2 ≤ x-1 by omega)).trans
    (Nat.le_mul_of_pos_right _ hu.1)).trans
      (hu.2.2.2.2.2.2.2.trans (Nat.sub_le _ _))

theorem class_scale {D : ℕ} {a : ℕ+} {p : ℕ} (hd : 2 ≤ D) (hs : Stock (13/7) D a)
    (ha : 2 ≤ (a:ℕ)) (hp : p.Prime) (h : IsOfClass a p) :
    (a:ℕ)^20 ≤ ((12*(D+2))^20 * 2^39) * (Nat.log 2 p-(a:ℕ))^39 := by
  let w := Nat.log 2 p-(a:ℕ)
  have hl : 1 ≤ w := by unfold w; have := base_log ha hp h;omega
  by_contra! hsmall
  have hu : (12*(D+2))^20 * (w+1)^39 < (a:ℕ)^20 := by
    apply lt_of_le_of_lt _ hsmall
    rw [Nat.mul_assoc,← mul_pow]
    exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (show w+1 ≤ 2*w by omega) _)
  have h1 := class_power hd hs (by omega : 0 < w+1) hu ha hp h
  have h2 := Nat.lt_pow_succ_log_self (by decide : 1 < 2) p
  apply h1.not_ge
  exact h2.le.trans (Nat.pow_le_pow_right (by decide) (by unfold w;omega))

theorem uniform (h : Rate (13/7)) :
    ∃ C : ℕ, 0 < C ∧ ∀ a : ℕ+, 2 ≤ (a:ℕ) → ∀ p : ℕ, p.Prime → IsOfClass a p →
      (a:ℕ)^20 ≤ C * (Nat.log 2 p-(a:ℕ))^39 := by
  obtain ⟨D,hd,hs⟩ := stock_of_rate (by norm_num) h
  exact ⟨(12*(D+2))^20*2^39,by positivity,fun a ha _ hp hc => class_scale hd (hs a) ha hp hc⟩

/-- Sharp dyadic obstruction for any homogeneous majorant using only
    the two-child merge. This asserts nothing about realizable primes. -/
theorem balanced {q : ℚ} (hq : 0 ≤ q) {f : ℕ → ℚ} (h1 : 1 ≤ f 1)
    (hj : ∀ a b : ℕ, 1 ≤ a → 1 ≤ b → f a + f b + q*min (f a) (f b) ≤ f (a+b))
    (k : ℕ) : curve q (2^k) ≤ f (2^k) := by
  rw [dyadic]
  induction k with
  | zero => simpa
  | succ k ih =>
    have hh := hj (2^k) (2^k) (Nat.two_pow_pos _) (Nat.two_pow_pos _)
    rw [min_self,← two_mul,← two_mul (2^k : ℕ)] at hh
    rw [pow_succ',pow_succ']
    apply le_trans _ hh
    linarith [mul_le_mul_of_nonneg_left ih hq]

#print axioms stock_of_rate
#print axioms base_log
#print axioms class_scale
#print axioms uniform
#print axioms balanced

end OrbitChain.Spacing.Density
