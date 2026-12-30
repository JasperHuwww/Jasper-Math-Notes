import OrbitDensityCurve

/- Only a finite lower envelope for the bits carried by sweep primes
   is required. No analytic result enters the proof. -/
namespace OrbitChain.Spacing.Density
open OrbitChain.Contact

def Stock (q : ℚ) (D H : ℕ) : Prop :=
  ∀ l ≤ H, ∃ S : Finset ℕ, (∀ p ∈ S, p.Prime ∧ p ≤ l+1 ∧ Sweep p) ∧
    (l : ℚ) ≤ q * ((Nat.log 2 (∏ p ∈ S, p) : ℕ) + (D : ℚ))

def weight (E : ℕ → ℕ → ℕ) (i j : ℕ) := Nat.log 2 (E i j)

def score (D : ℕ) (L : ℕ → ℕ) (E : ℕ → ℕ → ℕ) (i j : ℕ) : ℚ :=
  (inner L i j : ℚ) + 2*(weight E i j : ℚ) + (D : ℚ)

def envelope (q : ℚ) (D w : ℕ) : ℚ := (D+2 : ℚ) * curve q w

variable {q : ℚ} {D H W i j k n a b w : ℕ} {L X : ℕ → ℕ} {E : ℕ → ℕ → ℕ}

theorem log_upper (ha : 0 < a) (hb : 0 < b) :
    Nat.log 2 (a*b) ≤ Nat.log 2 a + Nat.log 2 b + 1 := by
  have hh := Nat.mul_lt_mul_of_lt_of_lt (Nat.lt_pow_succ_log_self (by decide : 1 < 2) a)
    (Nat.lt_pow_succ_log_self (by decide : 1 < 2) b)
  rw [← pow_add] at hh
  have := Nat.log_lt_of_lt_pow (Nat.mul_pos ha hb).ne' hh
  omega

theorem weights (h : Marked n L X E) (hi : i < k) (hk : k < j) (hj : j ≤ n) :
    weight E i k + weight E k j ≤ weight E i j ∧
    weight E i j ≤ weight E i k + weight E k j + 1 := by
  have h1 := (affine (by omega) (marked_connect h hi (by omega))).2.1
  have h2 := (affine (by omega) (marked_connect h hk hj)).2.1
  unfold weight
  rw [h.mult i k j hi hk hj]
  exact ⟨Tree.log_prod (by omega) (by omega),log_upper (by omega) (by omega)⟩

theorem score_split (hD : 2 ≤ D) (h : Marked n L X E)
    (hi : i < k) (hk : k < j) (hj : j ≤ n) :
    score D L E i j ≤ score D L E i k + score D L E k j + (L k : ℚ) := by
  have hc : (weight E i j : ℚ) ≤ (weight E i k : ℚ) + (weight E k j : ℚ) + 1 := by
    exact_mod_cast (weights h hi hk hj).2
  have hd : (2 : ℚ) ≤ D := by exact_mod_cast hD
  unfold score
  rw [split L hi hk, Nat.cast_add,Nat.cast_add]
  linarith

theorem force (hs : Stock q D H) (hq : 0 ≤ q)
    (h : Marked n L X E) (hi : i < j) (hj : j ≤ n) :
    (min (min (L i) (L j)) H : ℕ) ≤ q * score D L E i j := by
  let l := min (min (L i) (L j)) H
  obtain ⟨S,hS,hb⟩ := hs l (min_le_right _ _)
  have hd {x m : ℕ} (ht : Pure m x) (hl : l ≤ m) : (∏ p ∈ S, p) ∣ x-1 := by
    apply sweep_product S _ ht.2
    intro p hp
    obtain ⟨h1,h2,h3⟩ := hS p hp
    have := fermat ht
    exact ⟨h1,by omega,by omega,h3⟩
  have he : (∏ p ∈ S, p) ∣ 1+2^(L i)*(X i-1)-1 := by
    rw [Nat.add_sub_cancel_left]
    by_cases hz : i=0
    · simp [hz,h.first]
    exact dvd_mul_of_dvd_right (hd (h.pure i (by omega) (by omega)) (by unfold l;omega)) _
  have hx := hd (h.pure j (by omega) hj) (by unfold l;omega)
  obtain ⟨z,hz,hz',_,hz''⟩ := jump (by omega) (marked_connect h hi hj) he hx
  have hu := (Nat.le_of_dvd hz hz'').trans_lt (hz'.trans
    (Nat.mul_lt_mul_of_pos_left (Nat.lt_pow_succ_log_self (by decide : 1<2) (E i j))
      (Nat.two_pow_pos _)))
  rw [← pow_add] at hu
  have hp : 0 < ∏ p ∈ S, p := Finset.prod_pos fun p hp => (hS p hp).1.pos
  have := Nat.log_lt_of_lt_pow hp.ne' hu
  have := marked_budget h hi hj
  have hl : Nat.log 2 (∏ p ∈ S, p) ≤ inner L i j + 2*weight E i j := by unfold weight;omega
  apply hb.trans
  apply mul_le_mul_of_nonneg_left _ hq
  unfold score
  exact add_le_add_left (by exact_mod_cast hl) _

structure Input (q : ℚ) (D H W : ℕ) : Prop where
  slope : 0 ≤ q
  scale : 2 ≤ D
  stock : Stock q D H
  height : q * envelope q D W < (H : ℚ)

theorem mono (hq : 0 ≤ q) (h : a ≤ b) : envelope q D a ≤ envelope q D b :=
  mul_le_mul_of_nonneg_left (monotone hq h) (by positivity)

theorem combine (hq : 0 ≤ q) (hab : a+b ≤ w) :
    envelope q D a + envelope q D b + q * min (envelope q D a) (envelope q D b) ≤
      envelope q D w := by
  have hu := mul_le_mul_of_nonneg_left (join hq hab) (by positivity : (0:ℚ) ≤ D+2)
  unfold envelope
  rw [← mul_min_of_nonneg _ _ (by positivity : (0:ℚ) ≤ D+2)]
  linarith

theorem terminal (hs : Input q D H W) (h : Marked n L X E)
    (hi : i < j) (hj : j ≤ n) (hw : weight E i j ≤ W)
    (ht : score D L E i j ≤ envelope q D (weight E i j)) :
    (min (L i) (L j) : ℕ) ≤ q * envelope q D (weight E i j) := by
  have hu := (force hs.stock hs.slope h hi hj).trans (mul_le_mul_of_nonneg_left ht hs.slope)
  have hb := (mul_le_mul_of_nonneg_left (mono (D:=D) hs.slope hw) hs.slope).trans_lt hs.height
  have hl : min (min (L i) (L j)) H < H := by exact_mod_cast hu.trans_lt hb
  rwa [min_eq_left (show min (L i) (L j) ≤ H by omega)] at hu

#print axioms log_upper
#print axioms weights
#print axioms score_split
#print axioms force
#print axioms mono
#print axioms combine
#print axioms terminal

end OrbitChain.Spacing.Density
