import OrbitChain
import Mathlib.Data.Nat.ChineseRemainder
import Mathlib.Tactic.Ring

/- One final multiplier 2*k followed upwards by ordinary doubling. -/
namespace OrbitChain.Bridge

def Safe (s k : ℕ) : Prop :=
  ∀ p : ℕ, p.Prime → p ∣ k → ∀ j : ℕ, 1 ≤ j → j ≤ s → ¬ p ∣ 2^j-1

def term (k b : ℕ) : ℕ → ℕ
  | 0 => b
  | j+1 => 1 + 2^(j+1) * (k*b-1)

def ratio (s k i : ℕ) : ℕ := if i+1 = s then 2*k else 2

variable {M s k b p j : ℕ}

theorem auxiliary (k M : ℕ) (hM : 2 ≤ M) :
    ∃ z : ℕ, 0 < z ∧ ∀ p : ℕ, p.Prime → p ≤ M →
      (p ∣ k ∧ z ≡ 1 [MOD p]) ∨ k*z ≡ 1 [MOD p] := by
  have hex (p : ℕ) : ∃ a : ℕ, p.Prime → (p ∣ k ∧ a ≡ 1 [MOD p]) ∨ k*a ≡ 1 [MOD p] := by
    by_cases h : p.Prime ∧ ¬ p ∣ k
    · obtain ⟨n,h1,h0⟩ := Nat.chineseRemainder (h.1.coprime_iff_not_dvd.mpr h.2) 1 0
      obtain ⟨a,rfl⟩ := Nat.modEq_zero_iff_dvd.mp h0
      exact ⟨a, fun _ => Or.inr h1⟩
    · exact ⟨1, fun hp => Or.inl ⟨by by_contra hn; exact h ⟨hp,hn⟩, Nat.ModEq.refl _⟩⟩
  choose seed hs using hex
  let S := Nat.primesLE M
  have hP (p : ℕ) (hp : p ∈ S) := (Nat.mem_primesLE.mp hp).2
  obtain ⟨z,hz⟩ := Nat.chineseRemainderOfFinset seed id S (fun p hp => (hP p hp).ne_zero)
    (fun p hp q hq hne => (Nat.coprime_primes (hP p hp) (hP q hq)).mpr hne)
  have he (p : ℕ) (hp : p.Prime) (hl : p ≤ M) :
      (p ∣ k ∧ z ≡ 1 [MOD p]) ∨ k*z ≡ 1 [MOD p] := by
    have hu : z ≡ seed p [MOD p] := hz p (Nat.mem_primesLE.mpr ⟨hl,hp⟩)
    rcases hs p hp with ⟨hd,h1⟩|h1
    · exact Or.inl ⟨hd,hu.trans h1⟩
    · exact Or.inr ((hu.mul_left _).trans h1)
  refine ⟨z, Nat.pos_of_ne_zero ?_, he⟩
  intro h
  subst z
  have hu := he 2 Nat.prime_two hM
  norm_num [Nat.ModEq] at hu

theorem term_eq (hk : 0 < k) (hb : 0 < b) (hj : 1 ≤ j) :
    term k b j + (2^j-1) = 2^j * (k*b) := by
  cases j with
  | zero => omega
  | succ i =>
    have hu := Nat.mul_le_mul_left (2^(i+1)) (show 1 ≤ k*b from Nat.mul_pos hk hb)
    have hv := Nat.two_pow_pos (i+1)
    rw [term, Nat.mul_sub, Nat.mul_one]
    rw [Nat.mul_one] at hu
    omega

theorem safe_term (hk : 0 < k) (hb : 0 < b) (hs : Safe s k)
    (hp : p.Prime) (hd : p ∣ k) (hj : 1 ≤ j) (hl : j ≤ s) : ¬ p ∣ term k b j := by
  intro hn
  apply hs _ hp hd j hj hl
  rw [Nat.dvd_add_iff_right hn, term_eq hk hb hj]
  exact dvd_mul_of_dvd_right (dvd_mul_of_dvd_left hd _) _

theorem unit_term (hk : 0 < k) (hb : 0 < b) (hp : p.Prime) (he : k*b ≡ 1 [MOD p])
    (hj : 1 ≤ j) : ¬ p ∣ term k b j := by
  have ht := he.mul_left (2^j)
  rw [← term_eq hk hb hj, Nat.mul_one] at ht
  have hr : 2^j = 1 + (2^j-1) := by have := Nat.two_pow_pos j; omega
  have hu : term k b j ≡ 1 [MOD p] :=
    Nat.ModEq.add_right_cancel' _ (ht.trans (by rw [← hr]))
  exact fun h => hp.not_dvd_one ((hu.dvd_iff (dvd_refl _)).mp h)

theorem term_step (hk : 0 < k) (hb : 0 < b) (i : ℕ) (hi : i < s) :
    term k b (s-i) + 1 = ratio s k i * term k b (s-(i+1)) := by
  unfold ratio
  split
  next h =>
    rw [show s-i = 1 by omega, show s-(i+1) = 0 by omega, term, term]
    have := Nat.mul_pos hk hb
    rw [pow_one, Nat.mul_assoc]
    omega
  next h =>
    obtain ⟨r,hr⟩ : ∃ r : ℕ, s-(i+1) = r+1 := ⟨s-i-2,by omega⟩
    rw [show s-i = r+1+1 by omega, hr, term, term, pow_succ]
    ring

theorem ratio_product (hs : 1 ≤ s) : (∏ i ∈ Finset.range s, ratio s k i) = 2^s*k := by
  cases s with
  | zero => omega
  | succ n =>
    have h : (∏ i ∈ Finset.range n, ratio (n+1) k i) = ∏ _i ∈ Finset.range n, (2:ℕ) := by
      exact Finset.prod_congr rfl fun i hi => by
        have := Finset.mem_range.mp hi
        unfold ratio; rw [ite_eq_right (by omega)]
    rw [Finset.prod_range_succ, h, Finset.prod_const, Finset.card_range,
      ratio, ite_eq_left rfl, pow_succ, Nat.mul_assoc]

theorem rough_bridge {L : ℕ} (hL : L ≤ M) (hM : 2 ≤ M) (hs : 1 ≤ s)
    (hbp : b.Prime) (hbM : M < b) (hub : b ≤ 2^s*M)
    (hk : 0 < k) (hsize : 2^s*(2^s*k) < M)
    (hgood : Safe s k) (hres : ∀ p : ℕ, p.Prime → p ≤ L → ∀ j : ℕ, 1 ≤ j → j ≤ s → ¬ p ∣ term k b j) :
    CutMiss L M s b := by
  obtain ⟨z,hz,haux⟩ := auxiliary k M hM
  have hb := hbp.pos
  have ht : term k b s < M^2 := by
    have hu := term_eq hk hb hs
    calc
      _ ≤ 2^s * (k*b) := by omega
      _ ≤ 2^s * (k * (2^s * M)) := Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ hub)
      _ = 2^s*(2^s*k)*M := by ring
      _ < M^2 := by rw [pow_two]; exact Nat.mul_lt_mul_of_pos_right hsize (by omega)
  apply cutMiss_of_rough (fun i => term k b (s-i)) (fun i => term k z (s-i)) (ratio s k)
  · simp [term]
  · exact hbp
  · exact hbM
  · exact ht
  · intro i hi
    refine ⟨?_,?_,term_step hk hb i hi⟩
    · unfold ratio; split <;> simp
    · unfold ratio; split <;> omega
  · rwa [ratio_product hs]
  · intro i hi
    rw [ratio_product hs, Nat.coprime_comm]
    apply Nat.coprime_of_dvd
    intro p hp hd
    by_cases he : i = s
    · subst i
      rw [Nat.sub_self, term]
      have hle := Nat.le_of_dvd (Nat.mul_pos (Nat.two_pow_pos s) hk) hd
      have hl := Nat.le_mul_of_pos_left (2^s*k) (Nat.two_pow_pos s)
      exact rough_of_prime hbM hbp p hp (by omega)
    rcases hp.dvd_mul.mp hd with hd | hd
    · have hp2 := (Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp (hp.dvd_of_dvd_pow hd)
      subst p
      obtain ⟨r,hr⟩ : ∃ r : ℕ, s-i = r+1 := ⟨s-i-1, by omega⟩
      rw [hr, term, pow_succ', Nat.mul_assoc]
      omega
    · exact safe_term hk hb hgood hp hd (by omega) (by omega)
  · intro i hi p hp hl
    by_cases he : i = s
    · subst i
      rw [Nat.sub_self, term]
      exact rough_of_prime hbM hbp p hp (hl.trans hL)
    exact hres p hp hl _ (by omega) (by omega)
  · exact fun i hi => term_step hk hz i hi
  · intro i hi p hp hl
    rcases haux p hp hl with ⟨hd,h1⟩|h1
    · by_cases he : i = s
      · subst i
        rw [Nat.sub_self, term]
        exact fun h => hp.not_dvd_one ((h1.dvd_iff (dvd_refl _)).mp h)
      exact safe_term hk hz hgood hp hd (by omega) (by omega)
    · by_cases he : i = s
      · subst i
        rw [Nat.sub_self, term]
        exact fun h => hp.not_dvd_one ((h1.dvd_iff (dvd_refl _)).mp (dvd_mul_of_dvd_right h _))
      exact unit_term hk hz hp h1 (by omega)

theorem bridge {L : ℕ} (hL : L ≤ M) (hM : 2 ≤ M) (hs : 1 ≤ s)
    (hbp : b.Prime) (hbM : M < b) (hub : b ≤ 2^s*M)
    (hk : 0 < k) (hsize : 2^s*(2^s*k) < M)
    (hgood : Safe s k) (hres : ∀ p : ℕ, p.Prime → p ≤ L → k*b ≡ 1 [MOD p]) :
    CutMiss L M s b := by
  apply rough_bridge hL hM hs hbp hbM hub hk hsize hgood
  exact fun p hp hl _ hj _ => unit_term hk hbp.pos hp (hres p hp hl) hj

#print axioms rough_bridge
#print axioms bridge
end OrbitChain.Bridge
