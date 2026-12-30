import OrbitSingleJump
import OrbitProjection

/- How the finite prime tests act on an actual orbit with two runs. -/
namespace OrbitChain.Contact.SingleJump
open OrbitChain.Projection

variable {a c z i j t p Y : ℕ}

def factor (c z : ℕ) := 2^(c+1)*2^z
def scale (a c z : ℕ) := factor c z * 2^a
def center (a c z : ℕ) := 2^(c+1)+factor c z*(2^a-1)
def upper (a c z j : ℕ) := center a c z - 2^(c-j)
def lower (a c z i : ℕ) := scale a c z - factor c z*2^(a-i)
def base (a z t : ℕ) := 2*2^z*(1+2^a*t)-2

theorem scale_pos (a c z : ℕ) : 0 < scale a c z :=
  Nat.mul_pos (Nat.mul_pos (Nat.two_pow_pos _) (Nat.two_pow_pos _)) (Nat.two_pow_pos _)

theorem base_pos (a z t : ℕ) : 2 ≤ 2*2^z*(1+2^a*t) :=
  (Nat.le_mul_of_pos_right _ (Nat.two_pow_pos _)).trans (Nat.le_mul_of_pos_right _ (by omega))

theorem upper_eq (hj : j ≤ c) :
    2^(c-j)*(1+2^j*base a z t) + upper a c z j = scale a c z*(t+1) := by
  have he : 2^(c-j) ≤ center a c z :=
    (Nat.pow_le_pow_right (by decide) (by omega : c-j ≤ c+1)).trans (Nat.le_add_right _ _)
  unfold upper
  rw [Nat.mul_add,Nat.mul_one,← Nat.mul_assoc (2^(c-j)),← pow_add,Nat.sub_add_cancel hj,
    Nat.add_right_comm,Nat.add_sub_of_le he]
  have hv := Nat.two_pow_pos a
  have ht := base_pos a z t
  unfold base center scale factor
  rw [Nat.mul_sub,Nat.mul_one,Nat.mul_sub,pow_succ]
  have h1 := Nat.mul_le_mul_left (2^(c+1)*2^z) hv
  have h2 := Nat.mul_le_mul_left (2^c) ht
  rw [pow_succ,Nat.mul_one] at h1
  nlinarith only [h1,h2,Nat.sub_add_cancel h1,Nat.sub_add_cancel h2]

theorem lower_eq (hi : i ≤ a) :
    factor c z*2^(a-i)*(1+2^i*t)+lower a c z i = scale a c z*(t+1) := by
  have he : factor c z*2^(a-i) ≤ scale a c z :=
    Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) (by omega))
  unfold lower
  rw [Nat.mul_add,Nat.mul_one,Nat.add_right_comm,Nat.add_sub_of_le he,
    ← Nat.mul_assoc _ (2^i), Nat.mul_assoc (factor c z) _ (2^i),
    ← pow_add,Nat.sub_add_cancel hi]
  unfold scale
  ring

theorem upper_gcd (hj : j ≤ c) :
    Nat.gcd (scale a c z) (upper a c z j) = 2^(c-j) := by
  have he := upper_eq (a := a) (z := z) (t := 0) hj
  have hsum : scale a c z ∣ 2^(c-j)*(1+2^j*base a z 0)+upper a c z j :=
    he ▸ dvd_mul_right _ _
  have hb : 2 ∣ base a z 0 :=
    Nat.dvd_sub (dvd_mul_of_dvd_left (dvd_mul_right _ _) _) (dvd_refl _)
  have hc : Nat.Coprime (1+2^j*base a z 0) 2 := by
    have := dvd_mul_of_dvd_right hb (2^j)
    rw [Nat.coprime_two_right,Nat.odd_iff]
    omega
  have hu : 2^(c-j) ∣ scale a c z := dvd_mul_of_dvd_left (dvd_mul_of_dvd_left
    (Nat.pow_dvd_pow _ (by omega : c-j ≤ c+1)) _) _
  have hn : Nat.Coprime (1+2^j*base a z 0) (scale a c z) := by
    unfold scale factor
    rw [← pow_add,← pow_add]
    exact hc.pow_right _
  rw [← gcd_complement hsum,hn.gcd_mul_right_cancel_right,Nat.gcd_eq_right hu]

theorem lower_gcd (hi : i ≤ a) :
    Nat.gcd (scale a c z) (lower a c z i) = factor c z*2^(a-i) := by
  have ht := lower_eq (c := c) (z := z) (t := 0) hi
  simp only [mul_zero,add_zero,mul_one,zero_add] at ht
  have hd : factor c z*2^(a-i) ∣ scale a c z :=
    Nat.mul_dvd_mul_left _ (Nat.pow_dvd_pow _ (by omega))
  have hs : scale a c z ∣ factor c z*2^(a-i)+lower a c z i := by rw [ht]
  rw [← gcd_complement hs,Nat.gcd_eq_right hd]

def points (a c z : ℕ) :=
  (Finset.Iic c).image (upper a c z) ∪ (Finset.Iic a).image (lower a c z)

def next (D x : ℕ) := x-Nat.gcd D x

theorem upper_iter (hj : j ≤ c) :
    (next (scale a c z))^[j] (center a c z-1) = upper a c z (c-j) := by
  induction j with
  | zero => simp [upper]
  | succ j ih =>
    rw [Function.iterate_succ_apply',ih (by omega)]
    unfold next
    rw [upper_gcd (by omega)]
    unfold upper
    rw [Nat.sub_sub,Nat.sub_sub_self (by omega : j ≤ c),Nat.sub_sub_self hj,← mul_two,← pow_succ]

theorem lower_iter (hi : i ≤ a) :
    (next (scale a c z))^[c+1+i] (center a c z-1) = lower a c z (a-i) := by
  induction i with
  | zero =>
    rw [Nat.add_zero,Function.iterate_succ_apply',upper_iter le_rfl]
    unfold next
    rw [upper_gcd (by omega)]
    unfold upper lower
    rw [Nat.sub_sub,Nat.sub_self,Nat.sub_zero,Nat.sub_zero,Nat.sub_self,pow_zero,mul_one,
      ← mul_two,← pow_succ]
    unfold center scale
    rw [Nat.add_sub_cancel_left,Nat.mul_sub,Nat.mul_one]
  | succ i ih =>
    rw [← Nat.add_assoc,Function.iterate_succ_apply',ih (by omega)]
    unfold next
    rw [lower_gcd (by omega)]
    unfold lower
    rw [Nat.sub_sub,Nat.sub_sub_self (by omega : i ≤ a),Nat.sub_sub_self hi,
      ← mul_two,Nat.mul_assoc,← pow_succ]

theorem orbit (a c z : ℕ) :
    (Finset.Iic (c+1+a)).image (fun i => (next (scale a c z))^[i] (center a c z-1)) =
      points a c z := by
  ext x
  constructor
  · intro hx
    obtain ⟨i,hi,rfl⟩ := Finset.mem_image.mp hx
    have := Finset.mem_Iic.mp hi
    rcases le_or_gt i c with h|h
    · exact Finset.mem_union.mpr (Or.inl (Finset.mem_image.mpr
        ⟨c-i,Finset.mem_Iic.mpr (Nat.sub_le _ _),(upper_iter h).symm⟩))
    obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le (show c+1 ≤ i from h)
    subst i
    exact Finset.mem_union.mpr (Or.inr (Finset.mem_image.mpr
      ⟨a-k,Finset.mem_Iic.mpr (Nat.sub_le _ _),(lower_iter (by omega)).symm⟩))
  · intro hx
    rcases Finset.mem_union.mp hx with h|h
    · obtain ⟨i,hi,rfl⟩ := Finset.mem_image.mp h
      refine Finset.mem_image.mpr ⟨c-i,Finset.mem_Iic.mpr (by omega),?_⟩
      rw [upper_iter (Nat.sub_le _ _),Nat.sub_sub_self (Finset.mem_Iic.mp hi)]
    · obtain ⟨i,hi,rfl⟩ := Finset.mem_image.mp h
      refine Finset.mem_image.mpr ⟨c+1+(a-i),Finset.mem_Iic.mpr (by omega),?_⟩
      rw [lower_iter (Nat.sub_le _ _),Nat.sub_sub_self (Finset.mem_Iic.mp hi)]

theorem cast_base (a z t p : ℕ) :
    (base a z t : ZMod p) = jump (2^z) a (t : ZMod p) := by
  unfold base jump
  rw [Nat.cast_sub (base_pos _ _ _)]
  push_cast
  rfl

theorem unit_iff (i t p : ℕ) :
    (¬ p ∣ 1+2^i*t) ↔ 1+2^i*(t : ZMod p) ≠ 0 := by
  rw [← ZMod.natCast_eq_zero_iff]
  push_cast
  rfl

theorem unique_label {D b x u : ℕ} {R : Finset ℕ}
    (hD : 0 < D) (hs : Seed D Y b R) (hx : x ∈ R) (he : Nat.gcd D x*u+x = D*b) :
    Rough Y u := by
  obtain ⟨v,hv,he'⟩ := hs x hx
  have hh := Nat.eq_of_mul_eq_mul_left (Nat.gcd_pos_of_pos_left x hD)
    (Nat.add_right_cancel (he.trans he'.symm))
  exact hh.symm ▸ hv

theorem projection_iff (Y a c z : ℕ) :
    Tests (scale a c z) Y (points a c z) ↔ Window Y (2^z) a c := by
  constructor
  · intro h
    obtain ⟨b,hb,hs⟩ := (tests_iff_seed (scale_pos _ _ _)).mp h 1
    obtain ⟨t,rfl⟩ := Nat.exists_eq_add_of_le hb
    rw [Nat.add_comm 1 t] at hs
    refine ⟨t,?_⟩
    intro p hp hle
    constructor
    · intro i hi
      have hx : lower a c z i ∈ points a c z :=
        Finset.mem_union.mpr (Or.inr (Finset.mem_image_of_mem _ (Finset.mem_Iic.mpr hi)))
      apply (unit_iff _ _ _).mp
      apply unique_label (scale_pos _ _ _) hs hx _ p hp hle
      rw [lower_gcd hi]
      exact lower_eq hi
    · intro j hj
      have hx : upper a c z j ∈ points a c z :=
        Finset.mem_union.mpr (Or.inl (Finset.mem_image_of_mem _ (Finset.mem_Iic.mpr hj)))
      rw [← cast_base]
      apply (unit_iff _ _ _).mp
      apply unique_label (scale_pos _ _ _) hs hx _ p hp hle
      rw [upper_gcd hj]
      exact upper_eq hj
  · rintro ⟨t,h⟩
    apply tests_of_seed (b := t+1)
    intro x hx
    rcases Finset.mem_union.mp hx with hh|hh
    · obtain ⟨j,hj,rfl⟩ := Finset.mem_image.mp hh
      have hl := Finset.mem_Iic.mp hj
      refine ⟨1+2^j*base a z t,?_,by rw [upper_gcd hl];exact upper_eq hl⟩
      intro p hp hle
      rw [unit_iff,cast_base]
      exact (h p hp hle).2 j hl
    · obtain ⟨i,hi,rfl⟩ := Finset.mem_image.mp hh
      have hl := Finset.mem_Iic.mp hi
      refine ⟨1+2^i*t,?_,by rw [lower_gcd hl];exact lower_eq hl⟩
      intro p hp hle
      exact (unit_iff _ _ _).mpr ((h p hp hle).1 i hl)

/-- All original projection inequalities, at the exact iterated-gcd orbit. -/
def Projects (Y a c z : ℕ) : Prop :=
  let D := scale a c z
  let A := center a c z-1
  Tests D Y ((Finset.Iic (c+1+a)).image (fun i => (fun x => x-Nat.gcd D x)^[i] A))

theorem projects_iff (Y a c z : ℕ) : Projects Y a c z ↔ Window Y (2^z) a c := by
  rw [← projection_iff,← orbit]
  rfl

theorem finite_test {a c Y : ℕ} (ha : Y ≤ a+2) (hc : Y ≤ c+2) :
    Projects Y a c z ↔
      ∀ p : ℕ, p.Prime → 2 < p → p ≤ Y → orderOf (2 : ZMod p) = p-1 → p ∣ 2^z-1 := by
  rw [projects_iff,window_iff ha hc,dyadic]
  exact ⟨fun h p hp ho hl hf => h p hp ho hl ((sweep_iff_order hp ho).mpr hf),
    fun h p hp ho hl hf => h p hp ho hl ((sweep_iff_order hp ho).mp hf)⟩

/-- Here Y is unrestricted. In particular it can be as large as the
    original exponential cutoff, even in the negative direction. -/
theorem projection_barrier :
    (∀ z : ℕ, 1 ≤ z → ∃ N : ℕ, ∀ a c Y : ℕ, N ≤ a → N ≤ c → N ≤ Y →
      ¬ Projects Y a c z) ↔
    (∀ n : ℕ, ∃ p : ℕ, p.Prime ∧ n < p ∧ orderOf (2 : ZMod p) = p-1) := by
  rw [← finite_iff_order]
  constructor
  · intro h z hz
    obtain ⟨N,hN⟩ := h z hz
    refine ⟨N+2,?_⟩
    intro a c ha hc hw
    exact hN a c (N+2) (by omega) (by omega) (by omega) ((projects_iff _ _ _ _).mpr hw)
  intro h z hz
  obtain ⟨N,hN⟩ := h z hz
  refine ⟨N,?_⟩
  intro a c Y ha hc hY hp
  obtain ⟨t,ht⟩ := (projects_iff _ _ _ _).mp hp
  exact hN a c (by omega) (by omega) ⟨t,fun p hp hl => ht p hp (hl.trans hY)⟩

#print axioms scale_pos
#print axioms base_pos
#print axioms upper_eq
#print axioms lower_eq
#print axioms upper_gcd
#print axioms lower_gcd
#print axioms upper_iter
#print axioms lower_iter
#print axioms orbit
#print axioms cast_base
#print axioms unit_iff
#print axioms unique_label
#print axioms projection_iff
#print axioms projects_iff
#print axioms finite_test
#print axioms projection_barrier

end OrbitChain.Contact.SingleJump
