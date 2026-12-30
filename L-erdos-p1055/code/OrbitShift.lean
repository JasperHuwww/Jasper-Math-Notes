import OrbitBackward

/- Shift tests at 2^d - 1 and 2^d + 1. No primality of the modulus is needed. -/
namespace OrbitChain.Contact

variable {b v w L k i t j s m D A : ℕ}

def Clean (L n : ℕ) : Prop := ∀ d : ℕ, 1 < d → d ∣ n → L+1 < d
def Deep (L n : ℕ) : Prop := ∀ d h : ℕ, Odd h → n = d*h → L+1 < 2*d

theorem clean_prime (hc : Clean L k) (hk : 1 < k) (hs : k < (L+2)^2) :
    k.Prime ∧ L+1 < k := by
  refine ⟨?_,hc k hk (dvd_refl _)⟩
  by_contra hn
  have hd := hc k.minFac (Nat.minFac_prime (by omega)).one_lt (Nat.minFac_dvd _)
  have := Nat.pow_le_pow_left (by omega : L+2 ≤ k.minFac) 2
  exact hs.not_ge (this.trans (Nat.minFac_sq_le_self (by omega) hn))

theorem deep_power (hd : Deep L k) (hk : 0 < k) :
    ∃ a h : ℕ, k = 2^a*h ∧ Odd h ∧ L+1 < 2*2^a := by
  obtain ⟨a,h,ho,he⟩ := Nat.exists_eq_two_pow_mul_odd (by omega : k ≠ 0)
  exact ⟨a,h,he,ho,hd _ _ ho he⟩

theorem minus_shift_clean (hb : b-1 = 2^v*w) (hl : 2^(L+1)+1 < b)
    (hp : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hd : 2^k-1 ∣ w+2^i) : Clean L k := by
  intro d h1 hdiv
  by_contra! h
  have hq := Nat.pow_le_pow_right (by decide : 0 < 2) h
  have h2 := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : 2 ≤ d)
  have he : 2^d ≡ 1 [MOD 2^d-1] :=
    ((Nat.modEq_iff_dvd' (Nat.two_pow_pos d)).mpr (dvd_refl _)).symm
  exact negative_shift hb hp (by omega) (by omega) (by omega) h he i
    (dvd_trans (Nat.pow_sub_one_dvd_pow_sub_one 2 hdiv) hd)

theorem plus_shift_deep (hb : b-1 = 2^v*w) (hl : 2^(L+1)+1 < b)
    (hp : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hk : 0 < k) (hd : 2^k+1 ∣ w+2^i) : Deep L k := by
  rintro d h ⟨a,ha⟩ he
  have hd0 : 0 < d := Nat.pos_of_ne_zero (by intro h0; rw [h0,zero_mul] at he;omega)
  by_contra! h
  have hq := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : d ≤ L+1)
  have hf : 2^d+1 ∣ 2^k+1 := by rw [he,ha]; exact plus_factor a
  exact negative_shift hb hp (by have := Nat.two_pow_pos d;omega) (by omega)
    (by omega) h (square_period d) i (dvd_trans hf hd)

theorem solid_exponents (hb : b-1 = 2^v*w) (hl : 2^(L+1)+1 < b)
    (hp : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hk : 0 < k) (hw : w+1=2^k) : Clean L (k+1) ∧ Deep L k := by
  constructor
  · apply minus_shift_clean (i := k) hb hl hp
    rw [pow_succ, show w+2^k=2^k*2-1 by omega]
  · apply plus_shift_deep (i := 1) hb hl hp hk
    rw [pow_one, show w+2=2^k+1 by omega]

theorem hole_exponents (hb : b-1 = 2^v*w) (hl : 2^(L+1)+1 < b)
    (hp : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hi : i < k) (hw : w+1+2^i=2^k) : Clean L k ∧ Clean L (k-i) := by
  constructor
  · apply minus_shift_clean (i := i) hb hl hp
    rw [← hw, Nat.add_right_comm w 1, Nat.add_sub_cancel]
  · apply minus_shift_clean (i := 0) hb hl hp
    have he : 2^k = 2^i * 2^(k-i) := by rw [← pow_add,Nat.add_sub_of_le hi.le]
    have hh : w+1 = 2^i * (2^(k-i)-1) := by rw [Nat.mul_sub,mul_one]; omega
    rw [pow_zero,hh]
    exact dvd_mul_left _ _

theorem split_exponents (hb : b-1 = 2^v*w) (hl : 2^(L+1)+1 < b)
    (hp : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hi : i < k) :
    (w+1 = 2^k+2^i → Deep L (k-i)) ∧ (w+2^i = 2^k+1 → Deep L k) := by
  constructor
  · intro hw
    apply plus_shift_deep (i := 0) hb hl hp (by omega)
    rw [pow_zero,hw,show 2^k = 2^i * 2^(k-i) by rw [← pow_add,Nat.add_sub_of_le hi.le],
        ← Nat.mul_succ]
    exact dvd_mul_left _ _
  · intro hw
    apply plus_shift_deep (i := i) hb hl hp (by omega)
    rw [hw]

#print axioms solid_exponents
#print axioms hole_exponents
#print axioms split_exponents
theorem hole_position (hb : b-1 = 2^v*w) (hl : 2^(L+1)+1 < b)
    (hp : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hi : 0 < i) (hw : w+1+2^i=2^k) : Deep L i := by
  apply plus_shift_deep (i := i+k) hb hl hp hi
  have he : w+2^(i+k) = (2^i+1)*(2^k-1) := by
    rw [pow_add, Nat.mul_sub, mul_one, add_mul,one_mul]
    omega
  rw [he]
  exact dvd_mul_right _ _

theorem hole_primes (hb : b-1 = 2^v*w) (hl : 2^(L+1)+1 < b)
    (hp : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hi : 0 < i) (hik : i+1 < k) (hw : w+1+2^i=2^k)
    (hs : k < (L+2)^2) :
    k.Prime ∧ (k-i).Prime ∧ L+1 < k-i ∧ Deep L i := by
  have h := hole_exponents hb hl hp (by omega : i < k) hw
  have g := clean_prime h.2 (by omega) (by omega)
  exact ⟨(clean_prime h.1 (by omega) hs).1,g.1,g.2,hole_position hb hl hp hi hw⟩

#print axioms hole_position
#print axioms hole_primes

/-- The nonzero distance d is between two exponents having the same sign. -/
def Signed (w d u z : ℕ) : Prop :=
  w + 2^z = 2^u*(2^d+1) ∨ w + 2^u*(2^d+1) = 2^z

variable {d u z : ℕ}

theorem signed_deep (hb : b-1 = 2^v*w) (hl : 2^(L+1)+1 < b)
    (hp : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hd : 0 < d) (hw : Signed w d u z) : Deep L d := by
  rcases hw with e|e
  · apply plus_shift_deep (i := z) hb hl hp hd
    rw [e]
    exact dvd_mul_left _ _
  · apply plus_shift_deep (i := d+z) hb hl hp hd
    have hh : w+2^(d+z) = (2^d+1)*(2^z-2^u) := by
      have hh := Nat.le_mul_of_pos_right (2^u) (Nat.succ_pos (2^d))
      rw [pow_add, Nat.mul_sub, add_mul,one_mul,Nat.mul_comm (2^d+1)]
      omega
    rw [hh]
    exact dvd_mul_right _ _

theorem signed_size (hw : Signed w d u z) (hd : 0 < d) (hne : w ≠ 2^u) :
    2^d ≤ 2*w := by
  have hp := Nat.two_pow_pos u
  have hd2 : 2 ≤ 2^d := Nat.pow_le_pow_right (by decide : 0 < 2) hd
  have he : 2^(u+d) = 2^u*2^d := pow_add _ _ _
  have ht := Nat.le_mul_of_pos_left (2^d) hp
  have hu := Nat.mul_le_mul_left (2^u) hd2
  unfold Signed at hw
  rw [Nat.mul_add, mul_one] at hw
  rcases lt_trichotomy z (u+d) with h|h|h
  · have := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : z+1 ≤ u+d)
    rw [pow_succ] at this
    omega
  · rw [h] at hw
    omega
  · have := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : u+d+1 ≤ z)
    rw [pow_succ] at this
    omega

#print axioms signed_deep
#print axioms signed_size
end OrbitChain.Contact
