import OrbitClass

/- The auxiliary vertex at 1 has all the required divisibilities.
   Primality is only used at real vertices. -/
namespace OrbitChain.Spacing
open OrbitChain.Contact

variable {i j k a b n W w : ℕ} {L x : ℕ → ℕ} {E : ℕ → ℕ → ℕ}

theorem marked_pair {x y a b r E : ℕ} (hs : Supply W)
    (hx : x = 1 ∨ Pure a x) (hy : Pure b y) (hr : 1 ≤ r) (hr' : r ≤ w) (hw : w ≤ W)
    (hE : E < 2^(w+1)) (h : Across (1+2^a*(x-1)) (r+k) E y)
    (ht : k+2*w ≤ bits w) : min a b ≤ cap w := by
  rcases hx with rfl|hx
  · rw [Nat.sub_self,mul_zero,add_zero] at h
    by_contra! hn
    by_cases hh : w = 1
    · subst w
      have hc : cap 1 = 0 := by decide
      have hb : bits 1 = 2 := by decide
      have hd' := pure_three hy (by omega)
      obtain ⟨z,hz,_,he,hz'⟩ := jump le_rfl h (by decide : 3 ∣ 1-1) hd'
      have h1 := he (by omega)
      omega
    have hc : cap w = 2*w^2 := ite_eq_right hh
    obtain ⟨S,hS,hQ⟩ := hs w (by omega) hw
    have hv : (∏ p ∈ S, p) ∣ y-1 := by
      apply sweep_product S _ hy.2
      intro p hp
      obtain ⟨h1,h2,h3⟩ := hS p hp
      exact ⟨h1,h2.trans_lt (large hy (by omega)),by omega,h3⟩
    obtain ⟨z,hz,hz',_,hz''⟩ := jump le_rfl h (by simp) hv
    have h1 := hQ.trans (Nat.le_of_dvd hz hz'')
    have h2 := Nat.mul_lt_mul_of_pos_left hE (Nat.two_pow_pos (r+k))
    rw [← pow_add] at h2
    exact (h1.trans_lt (hz'.trans h2)).not_ge
      (Nat.pow_le_pow_right (by decide) (by omega))
  · exact pair hs hx hy hr hr' hw hE h ht

structure Marked (n : ℕ) (L x : ℕ → ℕ) (E : ℕ → ℕ → ℕ) : Prop where
  first : x 0 = 1
  pure : ∀ i, 0 < i → i ≤ n → Pure (L i) (x i)
  link : ∀ i, i < n → 2 ≤ E i (i+1) ∧ x (i+1) = 2 * E i (i+1) * (1+2^(L i)*(x i-1)) - 1
  mult : ∀ i k j, i < k → k < j → j ≤ n → E i j = E i k * E k j

theorem marked_connect (h : Marked n L x E) (hij : i < j) (hj : j ≤ n) :
    Across (1+2^(L i)*(x i-1)) (j-i + inner L i j) (E i j) (x j) := by
  induction j with
  | zero => omega
  | succ j ih =>
    obtain ⟨hl,he⟩ := h.link j hj
    have hh : Across (1+2^(L j)*(x j-1)) 1 (E j (j+1)) (x (j+1)) := by
      rw [he];exact Across.start hl
    rcases (show i ≤ j by omega).eq_or_lt with rfl|hlt
    · have h0 : Finset.Ioo i (i+1) = ∅ := by ext t; simp
      simpa [inner,h0] using hh
    · have ht := pure_extend (ih hlt (by omega)) (by have := (h.pure j (by omega) (by omega)).1;omega) (L j)
      have h0 : Finset.Ioo j (j+1) = ∅ := by ext t; simp
      have h1 : inner L j (j+1) = 0 := by simp [inner,h0]
      rw [h.mult i j _ hlt (by omega) hj,split L hlt (show j < j+1 by omega),h1,
        show j+1-i+(inner L i j + L j + 0) = j-i+inner L i j + L j + 1 by omega]
      exact concatenation ht hh

theorem marked_budget (h : Marked n L x E) (hij : i < j) (hj : j ≤ n) :
    j-i ≤ Nat.log 2 (E i j) := by
  induction j with
  | zero => omega
  | succ j ih =>
    have h1 := (h.link j hj).1
    have h2 : 1 ≤ Nat.log 2 (E j (j+1)) := Nat.le_log_of_pow_le (by decide) h1
    rcases (show i ≤ j by omega).eq_or_lt with rfl|hlt
    · omega
    · have hp := (affine (by omega) (marked_connect h hlt (by omega))).2.1
      have ht := Tree.log_prod (by omega : 0 < E i j) (by omega : 0 < E j (j+1))
      have := ih hlt (by omega)
      rw [h.mult i j _ hlt (by omega) hj]
      omega

theorem marked_subcost (h : Marked n L x E) (hij : i < j) (hj : j ≤ n) :
    Nat.log 2 (E i j) ≤ Nat.log 2 (E 0 n) := by
  apply Nat.log_mono_right
  have ht : E i j ≤ E i n := by
    rcases hj.eq_or_lt with rfl|hlt
    · exact le_rfl
    have hp := (affine (by omega) (marked_connect h hlt le_rfl)).2.1
    rw [h.mult _ _ _ hij hlt le_rfl]
    exact Nat.le_mul_of_pos_right _ (by omega)
  apply ht.trans
  by_cases hi : i = 0
  · subst i;exact le_rfl
  have hi' : 0 < i := by omega
  have hp := (affine (by omega) (marked_connect h hi' (by omega))).2.1
  rw [h.mult 0 i n hi' (by omega) le_rfl]
  exact Nat.le_mul_of_pos_left _ (by omega)

theorem marked_rules_of_supply (hs : Supply W) (h : Marked n L x E) (hw : Nat.log 2 (E 0 n) ≤ W) :
    Rules n L (fun i j => Nat.log 2 (E i j)) := by
  constructor
  · intro i j hij hj;exact le_trans (by omega) (marked_budget h hij hj)
  · intro i k j hik hkj hj
    have h1 := (affine (by omega) (marked_connect h hik (by omega))).2.1
    have h2 := (affine (by omega) (marked_connect h hkj hj)).2.1
    rw [h.mult i k j hik hkj hj]
    exact Tree.log_prod (by omega) (by omega)
  · intro i j hij hj ht
    have hleft : x i = 1 ∨ Pure (L i) (x i) := by
      by_cases hi : i = 0
      · left;rw [hi,h.first]
      · exact Or.inr (h.pure i (by omega) (by omega))
    exact marked_pair hs hleft (h.pure j (by omega) hj) (by omega) (marked_budget h hij hj)
      ((marked_subcost h hij hj).trans hw) (Nat.lt_pow_succ_log_self (by decide) _) (marked_connect h hij hj) ht

theorem mark (h : Runs n L x E) (hd : 2 ≤ a) (he : x 0 = 2*a-1) (h0 : E 0 0 = 1)
    (M : ℕ) : Marked (n+1) (front M L) (front 1 x) (extend a E) := by
  refine ⟨rfl,?_,?_,?_⟩
  · intro i hi hi'
    cases i with
    | zero => omega
    | succ i => exact h.pure i (by omega)
  · intro i hi
    cases i with
    | succ i => exact h.link i (by omega)
    | zero => simpa [front,extend,h0] using And.intro hd he
  · rintro (_|i) (_|k) (_|j) hik hkj hj <;> try omega
    · simp only [extend]
      rcases k with _|k
      · simp [h0]
      · rw [h.mult 0 (k+1) j (by omega) (by omega) (by omega),Nat.mul_assoc]
    · exact h.mult i k j (by omega) (by omega) (by omega)

variable {v y s e : ℕ}

theorem finite_length (hs : Supply W) (h : Up v y s e) (hw : Nat.log 2 ((v+1)/2*e) ≤ W) :
    s+1 ≤ 3*W^2+W := by
  obtain ⟨n,L,x,E,hr,h0,he',hx,hlen,hk⟩ := pack h
  have h1 := (basic h).2.1
  have h2 := (basic h).2.2.1.eq_two_or_odd
  let a := (v+1)/2
  have ha : 2 ≤ a := by unfold a;omega
  have hv : x 0 = 2*a-1 := by unfold a;omega
  have hm := mark hr ha hv h0 s
  have hc : Nat.log 2 (extend a E 0 (n+1)) ≤ W := by
    simpa [extend,he',a] using hw
  have ht := marked_budget hm (Nat.zero_lt_succ n) le_rfl
  have hm' (i : ℕ) (_ : 0 ≤ i) (hi : i ≤ n+1) : front s L i ≤ s := by
    cases i with
    | zero => exact le_rfl
    | succ i => exact (hk i (by omega)).1
  have hh := except_one (marked_rules_of_supply hs hm hc) (Nat.zero_lt_succ n) le_rfl hm'
  rw [← size_split _ (Nat.zero_lt_succ n)] at hh
  have he : totals (front s L) (n+1) = totals L n + s := by
    unfold totals
    rw [Finset.sum_range_succ']
    rfl
  change totals (front s L) (n+1) ≤ s + 3*(Nat.log 2 (extend a E 0 (n+1)))^2 at hh
  change n+1-0 ≤ Nat.log 2 (extend a E 0 (n+1)) at ht
  rw [he] at hh
  have := Nat.pow_le_pow_left hc 2
  omega

theorem finite_factor (hs : Supply W) (h : Up v y s e) (hw : 3*W^2+W ≤ s) :
    2^(W+1) ≤ (v+1)/2*e := by
  by_contra! hlt
  have hv := (basic h).2.1
  have he := (basic h).1
  have hp := Nat.mul_pos (by omega : 0 < (v+1)/2) he
  have ht := Nat.log_lt_of_lt_pow hp.ne' hlt
  have := finite_length hs h (by omega)
  omega

theorem finite_top (hs : Supply W) (h : Up v y s e) (hw : 3*W^2+W ≤ s) :
    2^(s+(W+1)) < y := by
  have hl := finite_factor hs h hw
  have hv := (basic h).2.1
  have ht := (basic h).2.2.2.2.2.2.2
  have hy := (basic h).2.2.2.1
  have hf := hl.trans (Nat.mul_le_mul_right e (by omega : (v+1)/2 ≤ v-1))
  rw [pow_add]
  exact (Nat.mul_le_mul_left _ hf).trans_lt (by rw [← Nat.mul_assoc];omega)

theorem supply_mono (hs : Supply W) (hw : w ≤ W) : Supply w :=
  fun i hl hi => hs i hl (hi.trans hw)

theorem class_finite {r : ℕ+} {p : ℕ} (hw : w ≤ 144) (hr : 2 ≤ (r : ℕ))
    (hl : 3*w^2+w < (r : ℕ)) (hp : p.Prime) (h : IsOfClass r p) :
    2^((r : ℕ)+w) < p := by
  have hx : 5 ≤ p := by
    induction r generalizing p with
    | one => exact False.elim ((by decide : ¬2 ≤ ((1 : ℕ+) : ℕ)) hr)
    | succ r _ => exact (next_prime hp h).1
  obtain ⟨v,e,_,he⟩ := class_path hp hx h
  have ht := finite_top (supply_mono supply_144 hw) he (by omega)
  rwa [show (r : ℕ)+w=(r : ℕ)-1+(w+1) by omega]

#print axioms marked_pair
#print axioms marked_connect
#print axioms marked_budget
#print axioms marked_subcost
#print axioms marked_rules_of_supply
#print axioms mark
#print axioms finite_length
#print axioms finite_factor
#print axioms finite_top
#print axioms supply_mono
#print axioms class_finite

end OrbitChain.Spacing
