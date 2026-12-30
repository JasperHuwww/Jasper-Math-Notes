import Mathlib.Data.Nat.ModEq
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

open Finset ComplexConjugate

/- Finite bilinear Fourier estimate, with the geometric sum bounds
   separated from the matrix and probability arguments. -/
namespace OrbitChain.Bilinear

variable {α β ι : Type} {I : Finset α} {J : Finset β} {T : Finset ι}
    {B N C A : ℝ} {F : ι → α → ℂ} {H : ι → β → ℂ}

def gram (I : Finset α) (F : ι → α → ℂ) (t u : ι) :=
  ∑ x ∈ I, F t x * conj (F u x)

def synth (T : Finset ι) (F : ι → α → ℂ) (z : ι → ℂ) (x : α) :=
  ∑ t ∈ T, F t x * conj (z t)

def coeff (I : Finset α) (F : ι → α → ℂ) (a : α → ℂ) (t : ι) :=
  ∑ x ∈ I, a x * F t x

theorem swap (I : Finset α) (F : ι → α → ℂ) (u t : ι) :
    ‖gram I F t u‖ = ‖gram I F u t‖ := by
  rw [← Complex.norm_conj (gram I F t u)]
  unfold gram
  simp only [map_sum,map_mul,starRingEnd_self_apply]
  exact congrArg norm (sum_congr rfl fun _ _ => mul_comm _ _)

theorem synthesis_identity (I : Finset α) (T : Finset ι) (F : ι → α → ℂ) (z : ι → ℂ) :
    ((∑ x ∈ I, ‖synth T F z x‖^2 : ℝ) : ℂ) =
    ∑ t ∈ T, ∑ u ∈ T, conj (z t) * z u * gram I F t u := by
  conv => rhs; rw [sum_comm]
  rw [Complex.ofReal_sum]
  simp only [← Complex.normSq_eq_norm_sq,← Complex.mul_conj,synth,map_sum,map_mul,
    starRingEnd_self_apply,Finset.sum_mul,Finset.mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro t ht
  rw [sum_comm]
  apply sum_congr rfl
  intro u hu
  rw [gram,mul_sum]
  exact sum_congr rfl fun _ _ => by ring

theorem synthesis (hg : ∀ t ∈ T, ∑ u ∈ T, ‖gram I F t u‖ ≤ B) (z : ι → ℂ) :
    (∑ x ∈ I, ‖synth T F z x‖^2) ≤ B * ∑ t ∈ T, ‖z t‖^2 := by
  have h0 : 0 ≤ ∑ x ∈ I, ‖synth T F z x‖^2 := sum_nonneg fun _ _ => sq_nonneg _
  rw [← Complex.norm_of_nonneg h0,synthesis_identity]
  have h1 : (∑ t ∈ T, ∑ u ∈ T, ‖z t‖^2 * ‖gram I F t u‖) ≤
      B * ∑ t ∈ T, ‖z t‖^2 := by
    rw [mul_sum]
    refine sum_le_sum ?_
    intro t ht
    rw [← mul_sum,mul_comm B]
    exact mul_le_mul_of_nonneg_left (hg _ ht) (sq_nonneg _)
  have h2 : (∑ t ∈ T, ∑ u ∈ T, ‖z u‖^2 * ‖gram I F t u‖) ≤
      B * ∑ t ∈ T, ‖z t‖^2 := by
    rw [sum_comm]
    exact (sum_congr rfl fun t _ => sum_congr rfl fun u _ =>
      congrArg (‖z t‖^2 * ·) (swap I F t u)).trans_le h1
  refine (norm_sum_le _ _).trans ?_
  have h3 := sum_le_sum (s := T) fun t _ =>
    (norm_sum_le T (fun u => conj (z t) * z u * gram I F t u)).trans
      (sum_le_sum (s := T) fun u _ => show ‖conj (z t) * z u * gram I F t u‖ ≤
        ‖z t‖^2 * ‖gram I F t u‖ / 2 + ‖z u‖^2 * ‖gram I F t u‖ / 2 from by
          rw [norm_mul,norm_mul,Complex.norm_conj]
          linarith [mul_nonneg (sq_nonneg (‖z t‖-‖z u‖)) (norm_nonneg (gram I F t u))])
  simp only [sum_add_distrib,← sum_div] at h3
  exact h3.trans (by linarith)

theorem energy (hb : 0 ≤ B) (hg : ∀ t ∈ T, ∑ u ∈ T, ‖gram I F t u‖ ≤ B) (a : α → ℂ) :
    (∑ t ∈ T, ‖coeff I F a t‖^2) ≤ B * ∑ x ∈ I, ‖a x‖^2 := by
  let z := coeff I F a
  let w := synth T F z
  let W := ∑ t ∈ T, ‖z t‖^2
  have hw : 0 ≤ W := sum_nonneg fun _ _ => sq_nonneg _
  have hid : (W : ℂ) = ∑ x ∈ I, a x * w x := by
    unfold W
    rw [Complex.ofReal_sum]
    simp only [← Complex.normSq_eq_norm_sq,← Complex.mul_conj]
    simp only [w,synth,mul_sum]
    conv => rhs; rw [sum_comm]
    apply sum_congr rfl
    intro t ht
    change (∑ x ∈ I, a x * F t x) * conj (z t) = _
    rw [sum_mul]
    exact sum_congr rfl fun _ _ => mul_assoc _ _ _
  have h1 : W ≤ ∑ x ∈ I, ‖a x‖ * ‖w x‖ := by
    rw [← Complex.norm_of_nonneg hw,hid]
    simpa only [norm_mul] using norm_sum_le I (fun x => a x * w x)
  have h2 := (pow_le_pow_left₀ hw h1 2).trans
    (sum_mul_sq_le_sq_mul_sq I (fun x => ‖a x‖) (fun x => ‖w x‖))
  have h3 := h2.trans (mul_le_mul_of_nonneg_left (synthesis hg z)
    (sum_nonneg fun x _ => sq_nonneg ‖a x‖))
  change W ≤ B * ∑ x ∈ I, ‖a x‖^2
  rcases hw.eq_or_lt with h|h
  · rw [← h]
    exact mul_nonneg hb (sum_nonneg fun _ _ => sq_nonneg _)
  refine le_of_mul_le_mul_right ?_ h
  rw [← sq]
  refine h3.trans_eq ?_
  unfold W
  ring

theorem row_bound [DecidableEq ι] (hb : 0 ≤ B)
    (hd : ∀ t ∈ T, ‖gram I F t t‖ ≤ N)
    (hoff : ∀ t ∈ T, ∀ u ∈ T, t ≠ u → ‖gram I F t u‖ ≤ B) :
    ∀ t ∈ T, ∑ u ∈ T, ‖gram I F t u‖ ≤ N + T.card*B := by
  intro t ht
  have hh : (∑ u ∈ T, ‖gram I F t u‖) ≤ ∑ u ∈ T, ((if t=u then N else 0)+B) := by
    refine sum_le_sum ?_
    intro u hu
    split
    · next he => subst u; exact (hd t ht).trans (le_add_of_nonneg_right hb)
    · next he => rw [zero_add]; exact hoff t ht u hu he
  simpa only [sum_add_distrib,sum_ite_eq,ite_eq_left ht,sum_const,nsmul_eq_mul] using hh

theorem pair_bound (a : α → ℂ) (b : β → ℂ) (c : ι → ℂ)
    (ha : (∑ t ∈ T, ‖coeff I F a t‖^2) ≤ A)
    (hb : (∑ t ∈ T, ‖coeff J H b t‖^2) ≤ A)
    (hc : 0 ≤ C) (hcoeff : ∀ t ∈ T, ‖c t‖ ≤ C) :
    ‖∑ t ∈ T, c t * coeff I F a t * coeff J H b t‖ ≤ C*A := by
  refine (norm_sum_le _ _).trans ?_
  have h := sum_le_sum (s := T) fun t ht =>
    show ‖c t * coeff I F a t * coeff J H b t‖ ≤
      C * ((‖coeff I F a t‖^2+‖coeff J H b t‖^2)/2) from by
      rw [norm_mul,norm_mul,mul_assoc]
      exact mul_le_mul (hcoeff t ht) (by nlinarith [sq_nonneg (‖coeff I F a t‖-‖coeff J H b t‖)])
        (by positivity) hc
  rw [← mul_sum,← sum_div,sum_add_distrib] at h
  exact h.trans (mul_le_mul_of_nonneg_left (by linarith) hc)

#print axioms synthesis
#print axioms energy
#print axioms row_bound
#print axioms pair_bound

theorem preserve {R D : ℕ} (h : Nat.Coprime R D) :
    Set.InjOn (fun a : ℕ => D*a%R) (Set.Iio R) := by
  intro a ha b hb he
  have ht := Nat.ModEq.cancel_left_of_coprime h (show D*a ≡ D*b [MOD R] from he)
  exact (Nat.mod_eq_of_lt ha).symm.trans ((show a%R=b%R from ht).trans (Nat.mod_eq_of_lt hb))

theorem atom_energy {d : ℝ} (hd : 0 < d) (hb : 0 ≤ B)
    (hg : ∀ t ∈ T, ∑ u ∈ T, ‖gram I F t u‖ ≤ B)
    (hB : B ≤ 2*d) (a : α → ℂ) (ha : ∑ x ∈ I, ‖a x‖ = 1)
    (hmax : ∀ x ∈ I, ‖a x‖ ≤ A/d) :
    (∑ t ∈ T, ‖coeff I F a t‖^2) ≤ 2*A := by
  have h1 : (∑ x ∈ I, ‖a x‖^2) ≤ ∑ x ∈ I, A/d * ‖a x‖ := by
    refine sum_le_sum ?_
    intro x hx
    rw [sq]
    exact mul_le_mul_of_nonneg_right (hmax _ hx) (norm_nonneg _)
  rw [← mul_sum,ha,mul_one] at h1
  exact (energy hb hg a).trans ((mul_le_mul hB h1
    (sum_nonneg fun _ _ => sq_nonneg _) (by positivity)).trans_eq (by field_simp))

#print axioms atom_energy
#print axioms preserve
end OrbitChain.Bilinear
