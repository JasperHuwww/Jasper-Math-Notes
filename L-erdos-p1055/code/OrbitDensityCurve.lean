import OrbitMarked
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.Positivity

/- Rational piecewise-linear interpolation between the points
   (2^k,(2+q)^k). This is an exact majorant for the weighted split,
   avoiding losses from rounding up to the next dyadic interval. -/
namespace OrbitChain.Spacing.Density

variable {q : ℚ} {i j a b w : ℕ}

def slope (q : ℚ) (i : ℕ) : ℚ :=
  if i=0 then 1 else (1+q)*((2+q)/2)^(Nat.log 2 i)

def curve (q : ℚ) (w : ℕ) : ℚ :=
  ∑ i ∈ Finset.range w, slope q i

theorem slope_mono (hq : 0 ≤ q) (h : i ≤ j) : slope q i ≤ slope q j := by
  by_cases hj : j=0
  · rw [show i=0 by omega,hj]
  have hr : 1 ≤ (2+q)/2 := by linarith
  by_cases hi : i=0
  · simp only [slope,hi,ite_true,ite_eq_right hj]
    exact one_le_mul_of_one_le_of_one_le (by linarith) (one_le_pow₀ hr)
  simp only [slope,ite_eq_right hi,ite_eq_right hj]
  exact mul_le_mul_of_nonneg_left (pow_le_pow_right₀ hr (Nat.log_mono_right h)) (by linarith)

theorem slope_floor (hq : 0 ≤ q) (i : ℕ) : 1 ≤ slope q i := by
  simpa [slope] using (slope_mono hq (Nat.zero_le i))

theorem pair (q : ℚ) (i : ℕ) : slope q (2*i)+slope q (2*i+1) = (2+q)*slope q i := by
  by_cases hi : i=0
  · simp [hi,slope];ring
  have he : Nat.log 2 (2*i) = Nat.log 2 i + 1 := by rw [Nat.mul_comm,Nat.log_mul_base (by decide) hi]
  have he' : Nat.log 2 (2*i+1) = Nat.log 2 i + 1 := by
    refine (Nat.log_eq_iff (Or.inl (by omega))).mpr ⟨?_,?_⟩
    · have h1 := Nat.pow_log_le_self 2 hi
      rw [pow_succ]
      omega
    · have h1 := Nat.lt_pow_succ_log_self (by decide : 1 < 2) i
      rw [pow_succ 2 (Nat.log 2 i + 1)]
      change i < 2^(Nat.log 2 i + 1) at h1
      omega
  simp only [slope,ite_eq_right (by omega : 2*i ≠ 0),ite_eq_right (by omega : 2*i+1 ≠ 0),
    ite_eq_right hi,he,he',pow_succ]
  ring

theorem twice (q : ℚ) (w : ℕ) : curve q (2*w) = (2+q)*curve q w := by
  induction w with
  | zero => simp [curve]
  | succ w ih =>
    unfold curve at *
    rw [show 2*(w+1) = 2*w+1+1 by omega,Finset.sum_range_succ,Finset.sum_range_succ,
      ih,Finset.sum_range_succ,add_assoc,pair,mul_add]

theorem dyadic (q : ℚ) (k : ℕ) : curve q (2^k) = (2+q)^k := by
  induction k with
  | zero => simp [curve,slope]
  | succ k ih => rw [pow_succ',twice,ih,pow_succ']

theorem floor (hq : 0 ≤ q) (w : ℕ) : (w:ℚ) ≤ curve q w := by
  induction w with
  | zero => simp [curve]
  | succ w ih =>
    unfold curve at *
    rw [Finset.sum_range_succ,Nat.cast_succ]
    exact add_le_add ih (slope_floor hq w)

theorem monotone (hq : 0 ≤ q) (h : i ≤ j) : curve q i ≤ curve q j := by
  induction j,h using Nat.le_induction with
  | base => exact le_rfl
  | succ j _ ih =>
    unfold curve at *
    rw [Finset.sum_range_succ]
    exact ih.trans (le_add_of_nonneg_right ((by decide : (0:ℚ) ≤ 1).trans (slope_floor hq j)))

theorem increment (hq : 0 ≤ q) (hab : a ≤ b) :
    (1+q)*curve q a + curve q b ≤ curve q (a+b) := by
  have hh : curve q (a+a) - curve q a ≤ curve q (b+a) - curve q b := by
    unfold curve
    rw [Finset.sum_range_add,Finset.sum_range_add,add_sub_cancel_left,add_sub_cancel_left]
    exact Finset.sum_le_sum (fun j _ => slope_mono hq (by omega))
  rw [← two_mul,twice,Nat.add_comm b a] at hh
  linarith

theorem join (hq : 0 ≤ q) (hab : a+b ≤ w) :
    curve q a + curve q b + q * min (curve q a) (curve q b) ≤ curve q w := by
  apply le_trans _ (monotone hq hab)
  rcases le_total a b with h|h
  · rw [min_eq_left (monotone hq h)]
    linarith [increment hq h]
  rw [min_eq_right (monotone hq h),Nat.add_comm a b]
  linarith [increment hq h]

theorem super (hq : 0 ≤ q) (hab : a+b ≤ w) :
    curve q a + curve q b ≤ curve q w := by
  apply le_trans _ (join hq hab)
  exact le_add_of_nonneg_right (mul_nonneg hq (le_min
    ((Nat.cast_nonneg _).trans (floor hq a)) ((Nat.cast_nonneg _).trans (floor hq b))))

#print axioms slope_mono
#print axioms slope_floor
#print axioms pair
#print axioms twice
#print axioms dyadic
#print axioms floor
#print axioms monotone
#print axioms increment
#print axioms join
#print axioms super

end OrbitChain.Spacing.Density
