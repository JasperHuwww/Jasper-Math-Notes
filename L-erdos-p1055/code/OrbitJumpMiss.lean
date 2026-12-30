import OrbitJumpProjection
import Mathlib.NumberTheory.Bertrand

/- Realizing the two-run obstruction at m=4s with a genuine prime
   terminal. Only the final cutoff is lowered to two. -/
namespace OrbitChain.Contact.SingleJump
open OrbitChain.Projection

variable {a c z i t b M s Y : ℕ}

def ratios (c z i : ℕ) := 2 * (if i = c then 2^z else 1)

def path (a c z t i : ℕ) :=
  if i ≤ c then 1+2^(c-i)*base a z t else 1+2^(c+1+a-i)*t

theorem path_end (a c z t : ℕ) : path a c z t (c+1+a) = t+1 := by
  unfold path
  rw [ite_eq_right (by omega),Nat.sub_self,pow_zero,one_mul,Nat.add_comm]

theorem path_start (a c z t : ℕ) :
    path a c z t 0 + (center a c z-1) = scale a c z*(t+1) := by
  have hh := upper_eq (c := c) (a := a) (z := z) (t := t) le_rfl
  simpa only [upper,Nat.sub_self,pow_zero,one_mul,path,ite_eq_left (Nat.zero_le _),Nat.sub_zero] using hh

theorem raw_step (hi : i < c+1+a) :
    path a c z t i + 1 = ratios c z i * path a c z t (i+1) := by
  rcases lt_trichotomy i c with hl|rfl|hl
  · simp only [path,ratios,ite_eq_left hl.le,ite_eq_left (show i+1 ≤ c from hl),
      ite_eq_right hl.ne,mul_one]
    rw [show c-i=c-(i+1)+1 by omega,pow_succ]
    ring
  · simp only [path,ratios,ite_eq_left le_rfl,ite_eq_right (show ¬ i+1 ≤ i by omega),
      ite_true,Nat.sub_self,pow_zero,one_mul,Nat.add_sub_cancel_left]
    have := base_pos a z t
    unfold base
    omega
  · simp only [path,ratios,ite_eq_right (by omega : ¬ i ≤ c),ite_eq_right (by omega : ¬ i+1 ≤ c),
      ite_eq_right hl.ne',mul_one]
    rw [show c+1+a-i=c+1+a-(i+1)+1 by omega,pow_succ]
    ring

theorem steps (hi : i < c+1+a) :
    2 ∣ ratios c z i ∧ 2 ≤ ratios c z i ∧
      path a c z t i + 1 = ratios c z i * path a c z t (i+1) := by
  refine ⟨dvd_mul_right _ _,?_,raw_step hi⟩
  unfold ratios
  split
  · exact Nat.le_mul_of_pos_right _ (Nat.two_pow_pos _)
  · simp

theorem scale_eq (a c z : ℕ) : scale a c z = 2^(c+1+a+z) := by
  unfold scale factor
  rw [pow_add _ (c+1+a),pow_add _ (c+1),Nat.mul_right_comm]

theorem total (a c z : ℕ) :
    (∏ i ∈ Finset.range (c+1+a), ratios c z i) = scale a c z := by
  unfold ratios
  rw [Finset.prod_mul_distrib,Finset.prod_const,Finset.card_range,
    Finset.prod_ite_eq',scale_eq,ite_eq_left (Finset.mem_range.mpr (by omega)),pow_add _ (c+1+a)]

theorem path_rough
    (hw : ∀ p : ℕ, p.Prime → p ≤ Y →
      (∀ j ≤ a, 1 + 2^j*(t : ZMod p) ≠ 0) ∧
      (∀ j ≤ c, 1 + 2^j*jump (2^z) a (t : ZMod p) ≠ 0))
    (hi : i ≤ c+1+a) : Rough Y (path a c z t i) := by
  intro p hp hl
  unfold path
  split
  · rw [unit_iff,cast_base]
    exact (hw p hp hl).2 _ (Nat.sub_le _ _)
  · rw [unit_iff]
    exact (hw p hp hl).1 _ (by omega)

theorem odd_rough (ht : 2 ∣ t) (_hi : i ≤ c+1+a) : Rough 2 (path a c z t i) := by
  intro p hp hl hd
  have he : p=2 := le_antisymm hl hp.two_le
  subst p
  have hv : 2 ∣ base a z t :=
    Nat.dvd_sub (dvd_mul_of_dvd_left (dvd_mul_right _ _) _) (dvd_refl _)
  unfold path at hd
  split at hd
  · have := dvd_mul_of_dvd_right hv (2^(c-i))
    omega
  · have := dvd_mul_of_dvd_right ht (2^(c+1+a-i))
    omega


theorem miss_of_projects (hp : b.Prime) (hb : M < b) (hu : b ≤ 2*M)
    (hM : 2 ≤ M) (hsize : 2^(c+1+a)*scale a c z < M) (h : Projects M a c z) :
    Uncovered 2 M (c+1+a) b (scale a c z) (center a c z-1) := by
  obtain ⟨t,ht⟩ := (projects_iff _ _ _ _).mp h
  obtain ⟨r,rfl⟩ := Nat.exists_eq_add_of_le (by omega : 1 ≤ b)
  rw [Nat.add_comm 1 r] at hp hb hu ⊢
  have hr : 2 ∣ r := by have := hp.eq_two_or_odd;omega
  have htop : path a c z r 0 < M^2 := by
    have hh := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : 1 ≤ c+1+a)
    rw [pow_one] at hh
    have h2 := (Nat.mul_le_mul_right (scale a c z) hh).trans_lt hsize
    have ht := Nat.mul_lt_mul_of_pos_right h2 (by omega : 0 < M)
    have h1 := Nat.mul_le_mul_left (scale a c z) hu
    rw [← Nat.mul_assoc,Nat.mul_comm (scale a c z) 2] at h1
    have := path_start a c z r
    rw [pow_two]
    omega
  have hcop (i : ℕ) (hi : i ≤ c+1+a) :
      Nat.Coprime (path a c z r i) (∏ j ∈ Finset.range (c+1+a), ratios c z j) := by
    rw [total,scale_eq]
    exact (Nat.prime_two.coprime_iff_not_dvd.mpr
      (odd_rough hr hi 2 Nat.prime_two le_rfl)).symm.pow_right _
  have hx := (exact_of_rough (L := 2) (path a c z r) (path a c z t) (ratios c z)
    (path_end _ _ _ _) hp hb htop (fun _ hi => steps hi)
    (by rw [total];exact hsize) hcop (fun _ hi => odd_rough hr hi)
    (fun _ hi => raw_step hi) (fun _ hi => path_rough ht hi)).2
  rw [total,← path_start a c z r,Nat.add_sub_cancel_left] at hx
  exact hx

theorem projects_of_miss {L : ℕ}
    (h : Uncovered L M (c+1+a) b (scale a c z) (center a c z-1)) :
    Projects M a c z := h.2.2.2.2.2.2.2.1

def height (l : ℕ) := 2^(4*(l+1+l))

def Example (l z : ℕ) : Prop :=
  ∃ b : ℕ, b ≤ 2*height l ∧
    Uncovered 2 (height l) (l+1+l) b (scale l l z) (center l l z-1)

theorem example_iff {l : ℕ} (hz : z ≤ l) :
    Example l z ↔ Projects (height l) l l z := by
  constructor
  · rintro ⟨_,_,h⟩
    exact projects_of_miss h
  intro h
  have hh : 2 ≤ height l := Nat.pow_le_pow_right (n := 2) (by decide)
    (show 1 ≤ 4*(l+1+l) by omega)
  obtain ⟨b,hp,hb,hu⟩ := Nat.exists_prime_lt_and_le_two_mul (height l) (by omega)
  refine ⟨b,hu,miss_of_projects hp hb hu hh ?_ h⟩
  rw [scale_eq,← pow_add]
  exact Nat.pow_lt_pow_right (by decide) (by omega)

/-- Exact obstruction for an exponential projection cutoff in the K=1
    window. Only the last hit cutoff is changed from M to 2. -/
theorem balanced_iff :
    (∀ z : ℕ, 1 ≤ z → ∃ N : ℕ, ∀ l ≥ N, ¬ Example l z) ↔
    (∀ n : ℕ, ∃ p : ℕ, p.Prime ∧ n < p ∧ orderOf (2 : ZMod p) = p-1) := by
  constructor
  · rw [← finite_iff_order]
    intro h z hz
    obtain ⟨N,hN⟩ := h z hz
    let l := max N z
    refine ⟨height l,?_⟩
    intro a c ha hc hw
    have hh := (window_iff ha hc).mp hw
    obtain ⟨t,ht⟩ := (dyadic (height l) l z).mpr ((dyadic _ _ _).mp hh)
    apply hN l (le_max_left _ _)
    apply (example_iff (le_max_right N z)).mpr
    apply (projects_iff _ _ _ _).mpr
    exact ⟨t,fun p hp hl => ⟨fun i _ => (ht p hp hl).1 i,fun i _ => (ht p hp hl).2 i⟩⟩
  intro h z hz
  obtain ⟨N,hN⟩ := projection_barrier.mpr h z hz
  refine ⟨N,?_⟩
  rintro l hl ⟨b,_,hmiss⟩
  have hh : N ≤ height l := (show N ≤ 4*(l+1+l) by omega).trans
    (Nat.lt_two_pow_self (n := 4*(l+1+l))).le
  exact hN l l _ hl hl hh (projects_of_miss hmiss)

#print axioms path_end
#print axioms path_start
#print axioms raw_step
#print axioms steps
#print axioms scale_eq
#print axioms total
#print axioms path_rough
#print axioms odd_rough
#print axioms miss_of_projects
#print axioms projects_of_miss
#print axioms example_iff
#print axioms balanced_iff

end OrbitChain.Contact.SingleJump
