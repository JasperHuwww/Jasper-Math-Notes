import OrbitArtinJump
import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.Analysis.SpecificLimits.Normed

/- Elementary divisor bounds for the exponent of an isolated dyadic jump. -/
namespace OrbitChain.Contact.SingleJump
open OrbitChain.Spacing.Density Filter

theorem poly_bound (k : ℕ) :
    ∃ C : ℕ, 1 ≤ C ∧ ∀ n : ℕ, (n+1)^k ≤ C*2^n := by
  obtain ⟨N,hN⟩ := eventually_atTop.1
    ((tendsto_pow_const_div_const_pow_of_one_lt k (by norm_num : (1:ℝ) < 2)).eventually
      (gt_mem_nhds (by norm_num : (0:ℝ) < 1)))
  refine ⟨(N+1)^k+2,by omega,?_⟩
  intro n
  by_cases hn : N ≤ n+1
  · have hh := (div_lt_iff₀ (by positivity : 0 < (2:ℝ)^(n+1))).mp (hN (n+1) hn)
    rw [one_mul] at hh
    have ha : (n+1)^k < 2^(n+1) := by exact_mod_cast hh
    rw [pow_succ',Nat.mul_comm 2] at ha
    rw [Nat.mul_comm _ (2^n)]
    exact ha.le.trans (Nat.mul_le_mul_left _ (by omega))
  exact (Nat.pow_le_pow_left (by omega : n+1 ≤ N+1) _).trans
    ((Nat.le_add_right _ _).trans (Nat.le_mul_of_pos_right _ (Nat.two_pow_pos _)))

theorem tau_bound (k : ℕ) :
    ∃ C : ℕ, ∀ z : ℕ, 1 ≤ z → z.divisors.card^k ≤ C*z := by
  obtain ⟨C,hC,h⟩ := poly_bound k
  refine ⟨C^(2^k),?_⟩
  intro z hz
  have hn : z ≠ 0 := by omega
  let S := z.primeFactors
  have hp (p : ℕ) (hsp : p ∈ S) :
      (z.factorization p+1)^k ≤ (if p < 2^k then C else 1)*p^(z.factorization p) := by
    have ht := (Nat.prime_of_mem_primeFactors hsp).two_le
    split
    · exact (h _).trans (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left ht _))
    · rw [one_mul]
      have h1 := Nat.pow_le_pow_left (Nat.lt_two_pow_self (n:=z.factorization p)) k
      rw [← pow_mul,Nat.mul_comm, pow_mul] at h1
      exact h1.trans (Nat.pow_le_pow_left (by omega) _)
  have hc : (S.filter fun p => p < 2^k).card ≤ 2^k := by
    apply le_trans _ (Finset.card_range (2^k)).le
    apply Finset.card_le_card
    exact fun p hp => Finset.mem_range.mpr (Finset.mem_filter.mp hp).2
  rw [Nat.card_divisors hn,← Finset.prod_pow]
  apply le_trans (Finset.prod_le_prod hp)
  rw [Finset.prod_mul_distrib,← Finset.prod_filter (fun p => p < 2^k) (fun _ => C),
    Finset.prod_const]
  exact Nat.mul_le_mul (Nat.pow_le_pow_right hC hc) (Nat.prod_primeFactors_pow_factorization hn).symm.le

theorem projected_tau (hr : Rate (13/7)) :
    ∃ N : ℕ, ∀ l ≥ N, ∀ a c Y z : ℕ, 1 ≤ z → l ≤ a → l ≤ c → l+1 ≤ Y →
    Projects Y a c z → l ≤ 2*(Nat.log 2 (z+1)+1)*z.divisors.card := by
  obtain ⟨N,hN⟩ := hr
  refine ⟨N,?_⟩
  intro l hl a c Y z hz ha hc hY proj
  obtain ⟨S,hs,hb⟩ := hN l hl
  have hh : (l:ℚ) ≤ 2*(Nat.log 2 (∏ p ∈ S,p) : ℚ) := by
    linarith [Nat.cast_nonneg (α:=ℚ) (Nat.log 2 (∏ p ∈ S,p))]
  obtain ⟨t,ht⟩ := (projects_iff _ _ _ _).mp proj
  have wh : Window (l+1) (2^z) a c := ⟨t,fun p hp he => ht p hp (he.trans hY)⟩
  have w := (window_iff (by omega : l+1 ≤ a+2) (by omega : l+1 ≤ c+2)).mp wh
  have hd (p : ℕ) (hp : p ∈ S) : p-1 ∣ z :=
    order_divides w (hs p hp).1 (hs p hp).2.1 (hs p hp).2.2
  have hc : S.card ≤ z.divisors.card := by
    apply Finset.card_le_card_of_injOn (fun p => p-1)
    · exact fun p hp => Nat.mem_divisors.mpr ⟨hd p hp,by omega⟩
    · intro p hp q hq he
      have := (hs p hp).1.two_le
      have := (hs q hq).1.two_le
      change p-1=q-1 at he
      omega
  let k := Nat.log 2 (z+1)+1
  have hp := Finset.prod_le_pow_card S (fun p => p) (2^k : ℕ)
    (fun p h => by
      have := Nat.le_of_dvd hz (hd p h)
      exact (show p ≤ z+1 by omega).trans (Nat.lt_pow_succ_log_self (by decide) _).le)
  rw [← pow_mul] at hp
  have hlog := Nat.log_mono_right (b:=2) hp
  rw [Nat.log_pow (by decide : 1 < 2)] at hlog
  rw [Nat.mul_assoc]
  exact (show l ≤ 2*Nat.log 2 (∏ p ∈ S,p) by exact_mod_cast hh).trans
    (Nat.mul_le_mul_left _ (hlog.trans (Nat.mul_le_mul_left _ hc)))

theorem power_bound (k : ℕ) :
    ∃ C : ℕ, ∀ l z : ℕ, 1 ≤ z → l ≤ 2*(Nat.log 2 (z+1)+1)*z.divisors.card →
      l^(2*k) ≤ C*z^2 := by
  obtain ⟨A,_,ha⟩ := poly_bound (2*k)
  obtain ⟨B,hb⟩ := tau_bound (2*k)
  refine ⟨2^(2*k)*(A*2)*B,?_⟩
  intro l z hz hl
  have he := (ha (Nat.log 2 (z+1))).trans (Nat.mul_le_mul_left A
    ((Nat.pow_log_le_self _ (by omega : z+1 ≠ 0)).trans (show z+1 ≤ 2*z by omega)))
  apply (Nat.pow_le_pow_left hl (2*k)).trans
  rw [mul_pow,mul_pow]
  exact (Nat.mul_le_mul (Nat.mul_le_mul_left _ he) (hb _ hz)).trans (by ring_nf;exact le_rfl)

/-- Every fixed polynomial in the shorter side is eventually strictly
    smaller than the jump exponent itself. The seed can vary freely. -/
theorem projected_powers (hr : Rate (13/7)) (k : ℕ) :
    ∃ N : ℕ, ∀ l ≥ N, ∀ a c Y z : ℕ, 1 ≤ z → l ≤ a → l ≤ c → l+1 ≤ Y →
    Projects Y a c z → l^k < z := by
  obtain ⟨N,hN⟩ := projected_tau hr
  obtain ⟨C,hC⟩ := power_bound (k+1)
  refine ⟨max N (C+1),?_⟩
  intro l hl a c Y z hz ha hc hY proj
  have h := hC l z hz (hN l (by omega) a c Y z hz ha hc hY proj)
  by_contra! hle
  have he := h.trans (Nat.mul_le_mul_left C (Nat.pow_le_pow_left hle 2))
  rw [show 2*(k+1)=2+k*2 by omega, pow_add, pow_mul] at he
  have hs : l^2 ≤ C := Nat.le_of_mul_le_mul_right he (by
    have hlp : 0 < l := by omega
    positivity)
  have := Nat.le_self_pow (by decide : 2 ≠ 0) l
  omega

theorem miss_powers (hr : Rate (13/7)) (k : ℕ) :
    ∃ N : ℕ, ∀ {a c L m z b : ℕ}, N ≤ m → 1 ≤ z →
    Uncovered L (2^m) (c+1+a) b (scale a c z) (center a c z-1) →
    (min a c)^k < m := by
  obtain ⟨N,hN⟩ := projected_powers hr k
  refine ⟨N^k+1,?_⟩
  intro a c L m z b hm hz h
  by_cases hn : N ≤ min a c
  · have ht := h.2.1
    rw [scale_eq,← pow_add] at ht
    have hu := (Nat.pow_lt_pow_iff_right (by decide : 1<2)).mp ht
    have hi : min a c+1 ≤ 2^m := by have := Nat.lt_two_pow_self (n:=m);omega
    exact (hN _ hn a c _ z hz (min_le_left _ _) (min_le_right _ _) hi
      (projects_of_miss h)).trans (by omega)
  exact (Nat.pow_le_pow_left (le_of_not_ge hn) k).trans_lt hm

theorem miss_powers_of_source (h : Artin.Source) (k : ℕ) :
    ∃ N : ℕ, ∀ {a c L m z b : ℕ}, N ≤ m → 1 ≤ z →
    Uncovered L (2^m) (c+1+a) b (scale a c z) (center a c z-1) →
    (min a c)^k < m :=
  miss_powers (Artin.rate_of_source h) k

#print axioms poly_bound
#print axioms tau_bound
#print axioms projected_tau
#print axioms power_bound
#print axioms projected_powers
#print axioms miss_powers
#print axioms miss_powers_of_source

end OrbitChain.Contact.SingleJump
