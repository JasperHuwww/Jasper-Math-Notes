import OrbitDensityStock

namespace OrbitChain.Spacing.Density
variable {q : ℚ} {D H W i j k n : ℕ} {L X : ℕ → ℕ} {E : ℕ → ℕ → ℕ}

/-- A dominated interval has both large endpoints. Split at a
    longest interior run and bound that run using either child. -/
theorem inside (hs : Input q D H W) (h : Marked n L X E)
    (hi : i < j) (hj : j ≤ n) (hw : weight E i j ≤ W)
    (hmax : ∀ k, i < k → k < j → L k ≤ min (L i) (L j)) :
    score D L E i j ≤ envelope q D (weight E i j) := by
  induction d : j-i using Nat.strong_induction_on generalizing i j with
  | ind d ih =>
    by_cases hlt : i+1 < j
    · obtain ⟨k,hik,hkj,hm⟩ := pivot L hlt
      have he := hmax k hik hkj
      have hc := (weights h hik hkj hj).1
      have hl := ih (k-i) (by omega) hik (hkj.le.trans hj) (by omega)
        (fun t ht ht' => by have := hm t ht (by omega);omega) rfl
      have hr := ih (j-k) (by omega) hkj hj (by omega)
        (fun t ht ht' => by have := hm t (by omega) ht';omega) rfl
      have tl := terminal hs h hik (hkj.le.trans hj) (by omega) hl
      have tr := terminal hs h hkj hj (by omega) hr
      rw [min_eq_right (by omega : L k ≤ L i)] at tl
      rw [min_eq_left (by omega : L k ≤ L j)] at tr
      have tk := le_min tl tr
      rw [← mul_min_of_nonneg _ _ hs.slope] at tk
      exact (score_split hs.scale h hik hkj hj).trans
        ((add_le_add (add_le_add hl hr) tk).trans (combine hs.slope hc))
    have hz : Finset.Ioo i j = ∅ := by ext t;simp;omega
    have hu : 1 ≤ weight E i j := (show 1 ≤ j-i by omega).trans (marked_budget h hi hj)
    have h1 := mul_le_mul_of_nonneg_left (floor hs.slope (weight E i j))
      (show (0:ℚ) ≤ D+2 by positivity)
    have h2 := mul_le_mul_of_nonneg_left (show 1 ≤ (weight E i j : ℚ) by exact_mod_cast hu)
      (Nat.cast_nonneg (α:=ℚ) D)
    simp only [score,inner,hz,Finset.sum_empty,Nat.cast_zero,zero_add,envelope]
    linarith

/-- Only the left endpoint needs to dominate in the full estimate. -/
theorem left_bound (hs : Input q D H W) (h : Marked n L X E)
    (hi : i < j) (hj : j ≤ n) (hw : weight E i j ≤ W)
    (hmax : ∀ k, i < k → k ≤ j → L k ≤ L i) :
    score D L E i j + (L j : ℚ) ≤ (1+q)*envelope q D (weight E i j) := by
  have two {a b : ℕ} (hab : a < b) (hb : b ≤ n) (hw' : weight E a b ≤ W)
      (hm : ∀ k, a < k → k ≤ b → L k ≤ L a)
      (ht : ∀ k, a < k → k < b → L k ≤ L b) :
      score D L E a b + (L b : ℚ) ≤ (1+q)*envelope q D (weight E a b) := by
    have hl := inside hs h hab hb hw' (fun k hk hk' => le_min (hm k hk hk'.le) (ht k hk hk'))
    have hh := terminal hs h hab hb hw' hl
    rw [min_eq_right (hm b hab le_rfl)] at hh
    linarith
  induction d : j-i using Nat.strong_induction_on generalizing i with
  | ind d ih =>
    by_cases ht : ∀ k, i < k → k < j → L k ≤ L j
    · exact two hi hj hw hmax ht
    push Not at ht
    obtain ⟨t,hit,htj,hgt⟩ := ht
    obtain ⟨k,hik,hkj,hm⟩ := pivot L (show i+1 < j by omega)
    have hc := (weights h hik hkj hj).1
    have hl := two hik (hkj.le.trans hj) (by omega)
      (fun a ha hb => hmax a ha (by omega)) (fun a ha hb => hm a ha (by omega))
    have hr := ih (j-k) (by omega) hkj (by omega) (by
      intro a ha hb
      rcases hb.eq_or_lt with rfl|hlt
      · have := hm t hit htj;omega
      exact hm a (by omega) hlt) rfl
    have hspl := score_split hs.scale h hik hkj hj
    have hc' : envelope q D (weight E i k) + envelope q D (weight E k j) ≤
        envelope q D (weight E i j) := by
      unfold envelope
      rw [← mul_add]
      exact mul_le_mul_of_nonneg_left (super hs.slope hc) (by positivity)
    have hu := mul_le_mul_of_nonneg_left hc' (show 0 ≤ 1+q by linarith [hs.slope])
    linarith

def ceiling (q : ℚ) (D W : ℕ) := (1+q)*envelope q D W

theorem marked_length {x y s e : ℕ} (hs : Input q D H W) (h : Up x y s e)
    (hw : Nat.log 2 ((x+1)/2*e) ≤ W) : ((s+1 : ℕ) : ℚ) ≤ ceiling q D W := by
  obtain ⟨n,L,X,E,hr,h0,he',hx,hlen,hk⟩ := pack h
  have h1 := (basic h).2.1
  have h2 := (basic h).2.2.1.eq_two_or_odd
  let a := (x+1)/2
  have ha : 2 ≤ a := by unfold a;omega
  have hx0 : X 0 = 2*a-1 := by unfold a;omega
  have hm := mark hr ha hx0 h0 s
  have hc : weight (extend a E) 0 (n+1) ≤ W := by
    simpa [weight,extend,he',a] using hw
  have ht := marked_budget hm (Nat.zero_lt_succ n) le_rfl
  change n+1-0 ≤ weight (extend a E) 0 (n+1) at ht
  have hm' (i : ℕ) (hi : 0 < i) (hi' : i ≤ n+1) : front s L i ≤ front s L 0 := by
    cases i with
    | zero => omega
    | succ i => exact (hk i (by omega)).1
  have hh := left_bound hs hm (show 0<n+1 by omega) le_rfl hc hm'
  have he : totals (front s L) (n+1) = totals L n + s := by
    unfold totals
    rw [Finset.sum_range_succ']
    rfl
  rw [size_split _ (show 0<n+1 by omega)] at he
  change s + inner (front s L) 0 (n+1) + front s L (n+1) = totals L n + s at he
  have hsmall : s+1 ≤ inner (front s L) 0 (n+1) + 2*weight (extend a E) 0 (n+1) +
      D + front s L (n+1) := by omega
  apply le_trans _ (hh.trans (mul_le_mul_of_nonneg_left (mono hs.slope hc)
    (show 0 ≤ 1+q by linarith [hs.slope])))
  unfold score
  exact_mod_cast hsmall

#print axioms inside
#print axioms left_bound
#print axioms marked_length

end OrbitChain.Spacing.Density
