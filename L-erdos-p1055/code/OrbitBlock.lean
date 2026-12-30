import OrbitMass
import Mathlib.Data.Nat.ModEq

/- Four consecutive 2-adic exponents, with the last partial block controlled
   by a nonnegative potential. -/
namespace OrbitChain.Aggregate

noncomputable section

def flag (p x : ℕ) : Bool := decide (p ∣ x+1)
def hit (p x a : ℕ) : ℝ :=
  if p ∣ x+1 then 1 / ((p:ℝ)-1) else if p ∣ x+1+a then 1 else 0
def cost (x a : ℕ) : ℝ :=
  1 - 597/10000 * hit 3 x a - 686/10000 * hit 5 x a

theorem hit_range (p x a : ℕ) (hp : 2 ≤ p) : 0 ≤ hit p x a ∧ hit p x a ≤ 1 := by
  have hh : (2:ℝ) ≤ p := by exact_mod_cast hp
  unfold hit
  split
  · exact ⟨by apply div_nonneg <;> linarith,
      (div_le_iff₀ (by linarith)).mpr (by linarith)⟩
  · split <;> norm_num

theorem cost_pos (x a : ℕ) : 0 ≤ cost x a := by
  unfold cost
  linarith [(hit_range 3 x a (by decide)).2, (hit_range 5 x a (by decide)).2]

theorem cost_period (x a : ℕ) : cost x (16*a) = cost x a := by
  have h3 : 3 ∣ x+1+16*a ↔ 3 ∣ x+1+a := by omega
  have h5 : 5 ∣ x+1+16*a ↔ 5 ∣ x+1+a := by omega
  simp only [cost, hit, h3, h5]

def block (f : ℕ → ℝ) (a : ℕ) : ℝ :=
  tilt 2 ^ 3 * f (2*a) + tilt 2 ^ 2 * f (4*a) + tilt 2 * f (8*a) + f (16*a)

def total : ℝ := tilt 2 ^ 3 + tilt 2 ^ 2 + tilt 2 + 1

theorem reduce_right (p x k a : ℕ) :
    (x+1+k*(a%p)) % p = (x+1+k*a) % p :=
  (Nat.ModEq.refl (x+1)).add ((Nat.mod_modEq a p).mul_left k)

theorem hit_three {x a : ℕ} (h : 3 ∣ a ↔ 3 ∣ x+1) :
    total * (if flag 3 x then 1/2 else 3285/10000) ≤ block (hit 3 x) a := by
  have lower := tilt_two.1
  have upper := tilt_two.2
  have hh : 1 ≤ tilt 2 := by linarith
  by_cases hi : 3 ∣ x+1
  · simp [flag, hi, total, block, hit]
    norm_num
    linarith
  have ha := mt h.mp hi
  have either : (3 ∣ x+1+2*a ∧ 3 ∣ x+1+8*a) ∨ (3 ∣ x+1+4*a ∧ 3 ∣ x+1+16*a) := by
    have check : ∀ i j : Fin 3, ¬ 3 ∣ i.val → ¬ 3 ∣ j.val →
        (3 ∣ i.val + 2*j.val ∧ 3 ∣ i.val + 8*j.val) ∨ (3 ∣ i.val + 4*j.val ∧ 3 ∣ i.val + 16*j.val) := by decide
    have hc := check ⟨(x+1)%3, Nat.mod_lt _ (by decide)⟩ ⟨a%3, Nat.mod_lt _ (by decide)⟩
    simp only [Nat.dvd_iff_mod_eq_zero, Nat.mod_mod, Nat.mod_add_mod, reduce_right] at hc hi ha ⊢
    exact hc hi ha
  have h0 : total * (3285/10000) ≤ tilt 2 ^ 2 + 1 := by
    unfold total
    have hc : (tilt 2 + 1) * (3285/10000) ≤ 1 := by linarith
    linarith only [mul_le_mul_of_nonneg_right hc (by positivity : 0 ≤ tilt 2 ^ 2 + 1)]
  simp only [flag, decide_eq_true_eq, hi, ↓reduceIte]
  apply h0.trans
  have h2 := (hit_range 3 x (2*a) (by decide)).1
  have h4 := (hit_range 3 x (4*a) (by decide)).1
  have h8 := (hit_range 3 x (8*a) (by decide)).1
  have h16 := (hit_range 3 x (16*a) (by decide)).1
  unfold block
  rcases either with ⟨u,v⟩ | ⟨u,v⟩
  · rw [show hit 3 x (2*a) = 1 by simp [hit, hi, u],
      show hit 3 x (8*a) = 1 by simp [hit, hi, v]]
    nlinarith [mul_le_mul_of_nonneg_right hh (sq_nonneg (tilt 2)),
      mul_nonneg (sq_nonneg (tilt 2)) h4]
  · rw [show hit 3 x (4*a) = 1 by simp [hit, hi, u],
      show hit 3 x (16*a) = 1 by simp [hit, hi, v]]
    have hp := tilt_pos (show 0 < 2 by decide)
    linarith [show 0 ≤ tilt 2 ^ 3 * hit 3 x (2*a) by positivity,
      show 0 ≤ tilt 2 * hit 3 x (8*a) by positivity]

theorem hit_five {x a : ℕ} (h : 5 ∣ a ↔ 5 ∣ x+1) :
    total * (if flag 5 x then 1/4 else 634/10000) ≤ block (hit 5 x) a := by
  have lower := tilt_two.1
  have upper := tilt_two.2
  have hh : 1 ≤ tilt 2 := by linarith
  by_cases hi : 5 ∣ x+1
  · simp [flag, hi, total, block, hit]
    norm_num
    linarith
  have ha := mt h.mp hi
  have either : 5 ∣ x+1+2*a ∨ 5 ∣ x+1+4*a ∨ 5 ∣ x+1+8*a ∨ 5 ∣ x+1+16*a := by
    have check : ∀ i j : Fin 5, ¬ 5 ∣ i.val → ¬ 5 ∣ j.val →
        5 ∣ i.val + 2*j.val ∨ 5 ∣ i.val + 4*j.val ∨ 5 ∣ i.val + 8*j.val ∨ 5 ∣ i.val + 16*j.val := by decide
    have hc := check ⟨(x+1)%5, Nat.mod_lt _ (by decide)⟩ ⟨a%5, Nat.mod_lt _ (by decide)⟩
    simp only [Nat.dvd_iff_mod_eq_zero, Nat.mod_mod, Nat.mod_add_mod, reduce_right] at hc hi ha ⊢
    exact hc hi ha
  have h0 : total * (634/10000) ≤ 1 := by
    have hu : total ≤ (2.04380:ℝ)^3 + 2.04380^2 + 2.04380 + 1 := by
      unfold total
      have hp := tilt_pos (show 0 < 2 by decide)
      gcongr
    linarith
  simp only [flag, decide_eq_true_eq, hi, ↓reduceIte]
  apply h0.trans
  have hp := tilt_pos (show 0 < 2 by decide)
  have hn (k : ℕ) := (hit_range 5 x (k*a) (by decide)).1
  have h2 := mul_nonneg (pow_nonneg hp.le 3) (hn 2)
  have h4 := mul_nonneg (pow_nonneg hp.le 2) (hn 4)
  have h8 := mul_nonneg hp.le (hn 8)
  have h16 := hn 16
  have eq (k : ℕ) (hk : 5 ∣ x+1+k*a) : hit 5 x (k*a) = 1 := by simp [hit, hi, hk]
  unfold block
  rcases either with u|u|u|u
  · rw [eq 2 u]; linarith [one_le_pow₀ hh (n := 3)]
  · rw [eq 4 u]; linarith [one_le_pow₀ hh (n := 2)]
  · rw [eq 8 u]; linarith
  · rw [eq 16 u]; linarith

def avg (x : ℕ) : ℝ := localCost (flag 3 x) (flag 5 x)
def carry (x a : ℕ) : ℝ := block (cost x) a / (total * (tilt 2 - 1))

theorem total_pos : 0 < total := by
  have hh := tilt_pos (show 0 < 2 by decide)
  unfold total; positivity

theorem carry_nonneg (x a : ℕ) : 0 ≤ carry x a := by
  have h := tilt_pos (show 0 < 2 by decide)
  have hc := cost_pos x
  have h2 := hc (2*a)
  have h4 := hc (4*a)
  have h8 := hc (8*a)
  have h16 := hc (16*a)
  apply div_nonneg _ (mul_pos total_pos (tilt_gap Nat.prime_two)).le
  unfold block; positivity

theorem carry_bound {x a : ℕ} (h3 : 3 ∣ a ↔ 3 ∣ x+1) (h5 : 5 ∣ a ↔ 5 ∣ x+1) :
    carry x a ≤ F 2 * avg x := by
  have hd := tilt_gap Nat.prime_two
  have ht := total_pos
  have hb : block (cost x) a ≤ total * avg x := by
    calc
      _ = total - 597/10000 * block (hit 3 x) a - 686/10000 * block (hit 5 x) a := by
        unfold total block cost; ring
      _ ≤ _ := by
        unfold avg localCost
        linarith only [hit_three h3, hit_five h5]
  unfold carry F
  rw [div_le_iff₀ (mul_pos ht hd)]
  apply hb.trans
  norm_num
  exact le_of_eq (by field_simp)

theorem carry_step (x a : ℕ) :
    tilt 2 * carry x a = cost x (2*a) + carry x (2*a) := by
  have hd := tilt_gap Nat.prime_two
  have ht := total_pos
  unfold carry block
  rw [cost_period x (2*a)]
  field_simp
  unfold total
  ring_nf

theorem peel_two {B x : ℕ} {P A : Finset ℕ}
    (hP : ∀ q ∈ P, Nat.Prime q) (h2 : 2 ∈ P) (h3 : 3 ∈ P) (h5 : 5 ∈ P)
    (h2a : 2 ∈ A) (h3a : 3 ∈ A ↔ 3 ∣ x+1) (h5a : 5 ∈ A ↔ 5 ∣ x+1) :
    mass (words B P A) (cost x) ≤ F 2 * avg x * plain B P (A.erase 2) := by
  let f := fun a => cost x a + carry x a
  have hf (a : ℕ) : 0 ≤ f a := add_nonneg (cost_pos _ _) (carry_nonneg _ _)
  have he (a : ℕ) : f (2*a) = tilt 2 * carry x a := (carry_step x a).symm
  have hh := peel_prime (B := B) hP h2 h2a f hf
  have hi (s : Finset ℕ) :
      mass s (fun a => f (2*a)) = tilt 2 * mass s (carry x) := by
    unfold mass
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun a _ => by dsimp; rw [he, mul_div_assoc]
  have hj (s : Finset ℕ) : mass s f = mass s (cost x) + mass s (carry x) := by
    simp only [mass, f, add_div, Finset.sum_add_distrib]
  rw [hi, hi, hj, mul_add] at hh
  have hc : mass (words B P A) (cost x) ≤ mass (words B P (A.erase 2)) (carry x) := by
    apply le_of_mul_le_mul_left _ (tilt_pos (show 0 < 2 by decide))
    linarith only [hh]
  apply hc.trans
  unfold plain mass
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro a ha
  obtain ⟨_,hap,hcond⟩ := mem_words.mp ha
  rw [← mul_div_assoc, mul_one]
  apply div_le_div_of_nonneg_right _ (tilt_pos hap).le
  apply carry_bound
  · simpa [Finset.mem_erase, h3a] using hcond _ h3
  · simpa [Finset.mem_erase, h5a] using hcond _ h5

#print axioms peel_two
end
end OrbitChain.Aggregate
