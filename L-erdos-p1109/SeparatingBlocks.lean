import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-!
Selected finite steps of separating-blocks.md.
The lattice volume inequalities, analytic hypotheses and limit passages
are inputs. Decimal constants in the final checks are exact rationals.
-/
namespace P1109.SeparatingBlocks

open Finset

/-- A fixed mesh for four absolute values whose sum is at least four. -/
theorem mesh (a b c d t : ℝ) (ht : 0 ≤ t) (h : 4*t ≤ a+b+c+d) :
    4*t^2 ≤ a^2+b^2+c^2+d^2 := by
  nlinarith [sq_nonneg (a-t), sq_nonneg (b-t), sq_nonneg (c-t),
    sq_nonneg (d-t), mul_le_mul_of_nonneg_right h ht]

/-- Summing over the disjoint blocks uses only a trace budget. -/
theorem block_trace {ι : Type*} (s : Finset ι) (loss size : ι → ℝ) (τ : ℝ)
    (bound : ∀ i ∈ s, loss i ≤ size i * τ^2) :
    ∑ i ∈ s, loss i ≤ (∑ i ∈ s, size i) * τ^2 := by
  rw [sum_mul]
  exact sum_le_sum bound

/-- The basis in the quotient and the removed lattice both pay for volume.
All volume variables are logarithmic. -/
theorem joint_volume (j r q d U b T t D V err : ℝ)
    (hb : 0 ≤ b) (hu : 0 ≤ U) (hd : j+r ≤ d) (hq : q ≤ r) (ht : t ≤ T)
    (removed : D ≤ j*U-t*b*j)
    (projected : V ≤ r*U-T*b*(r-q)+err) :
    D+V ≤ d*U-t*b*(j+r-q)+err := by
  have hm := mul_le_mul_of_nonneg_right ht (mul_nonneg hb (sub_nonneg.mpr hq))
  have hs := mul_le_mul_of_nonneg_right hd hu
  linarith

/-- The displayed endpoint example has room for a finite separation error. -/
theorem volume_exclusion (L H loss cost err : ℝ)
    (hl : 0 < loss) (h0 : L-H ≤ 2.001*loss)
    (h1 : 0.997*loss ≤ cost) (he : err ≤ 0.002*loss)
    (h2 : H ≤ L-2.01*cost+err) : False := by
  linarith

/-- A subset of the balanced row space with small leakage. -/
theorem trace_step {ι : Type*} (s : Finset ι) (leak : ι → ℝ)
    (α θ m m' : ℝ) (hr : θ*m ≤ s.card)
    (hl : ∀ i ∈ s, leak i ≤ 1/2)
    (hu : (∑ i ∈ s, (1-leak i)) ≤ α*m') :
    θ*m ≤ 2*α*m' := by
  have h : (∑ _i ∈ s, (1/2:ℝ)) ≤ ∑ i ∈ s, (1-leak i) := by
    exact sum_le_sum (fun i hi => by linarith [hl i hi])
  simp only [sum_const, nsmul_eq_mul] at h
  linarith

/-- Iterate the actual leverage inequality up to a finite stopping index. -/
theorem leverage_growth (m : ℕ → ℝ) (α θ g : ℝ) (J : ℕ)
    (ha : 0 < α) (hg : 0 ≤ g) (ht : 2*α*g ≤ θ)
    (h0 : 1 ≤ m 0)
    (step : ∀ l < J, θ*m l ≤ 2*α*m (l+1)) :
    g^J ≤ m J := by
  induction J with
  | zero => simpa using h0
  | succ J ih =>
    have h := ih (fun l hl => step l (Nat.lt_succ_of_lt hl))
    have hm : 0 ≤ m J := (pow_nonneg hg J).trans h
    rw [pow_succ]
    apply le_of_mul_le_mul_left _ (show 0 < 2*α by linarith)
    calc
      _ = 2*α*g * g^J := by ring
      _ ≤ 2*α*g * m J := mul_le_mul_of_nonneg_left h (mul_nonneg (by linarith) hg)
      _ ≤ θ*m J := mul_le_mul_of_nonneg_right ht hm
      _ ≤ _ := step J (Nat.lt_succ_self J)

/-- A finite form of the strict interval for K₁ after eliminating x. -/
theorem degree_range (c x K T χ γ : ℝ)
    (hx : 0 < x)
    (hg : 2*x < 1/2-2*γ)
    (ht : 2 < T) (hkx : T < K*x)
    (hc : 2*K*c^2 < χ) (hχ : χ < 3/2) :
    c^2 < 3*(1-4*γ)/32 := by
  have h1 := mul_le_mul_of_nonneg_right (lt_trans ht hkx).le (sq_nonneg c)
  have h2 := mul_lt_mul_of_pos_right (lt_trans hc hχ) hx
  linarith

/-- Supporting-line bound on every injective projected graph. -/
theorem entropy_cap (F G h β β' gap B : ℝ)
    (hf : 0 ≤ F) (hh : 0 ≤ h) (hp : 0 < gap)
    (hstep : gap ≤ β-β') (hsec : F+(β-β')*h ≤ G) (hg : G ≤ B) :
    h ≤ B/gap := by
  apply (le_div_iff₀ hp).mpr
  linarith [mul_le_mul_of_nonneg_right hstep hh]

theorem endpoint_constants :
    (1.499:ℝ) < 1.5*0.9999^2 ∧
    (2:ℝ)*0.247 < 0.5-3*0.001 ∧
    (8.2:ℝ)*0.247 > 2.02 ∧
    (2.01:ℝ)*8.2*0.3^2 < 1.49 ∧
    (1.49:ℝ) < 1.5 ∧
    (2.01:ℝ)*(1-2*0.001) > 2 ∧
    (2000:ℝ)*(0.5-3*0.001-2*0.247) > 2*2.02 ∧
    (2:ℝ)*2.02+2*0.247*2000 < 1000 ∧
    (0.3:ℝ)^2 < 3/32 := by norm_num

theorem coefficient_rounding (a : ℝ)
    (ha : (11/43+(11/43)^3/3)/2 ≤ a) :
    0.13 < a ∧ 0.039 < 0.3*a ∧ (0.0025:ℝ) < 8*0.039/121 := by
  norm_num at ha ⊢
  constructor
  · linarith
  · linarith

#print axioms mesh
#print axioms block_trace
#print axioms joint_volume
#print axioms volume_exclusion
#print axioms trace_step
#print axioms leverage_growth
#print axioms degree_range
#print axioms entropy_cap
#print axioms endpoint_constants
#print axioms coefficient_rounding
end P1109.SeparatingBlocks
