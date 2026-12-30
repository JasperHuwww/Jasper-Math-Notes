import OrbitSparse

/- A bound on the number of possible same-sign exponent differences.
   It applies even beyond the finite range where this number vanishes. -/
namespace OrbitChain.Contact

variable {b v w L d u z m K : ℕ}

theorem deep_multiple {t : ℕ} (h : Deep L d) (hd : 0 < d)
    (ht : 2^t ≤ L+1) : 2^t ∣ d := by
  obtain ⟨a,h,he,_,ha⟩ := deep_power h hd
  have hta : t ≤ a := by
    by_contra! h'
    have hq := Nat.pow_le_pow_right (by decide : 0 < 2) (show a+1 ≤ t by omega)
    rw [pow_succ] at hq
    omega
  rw [he]
  exact dvd_mul_of_dvd_left (Nat.pow_dvd_pow _ hta) _

theorem signed_grid (hb : b-1 = 2^v*w)
    (hp : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hw : Signed w d u z) (hd : 0 < d)
    (hl : 2^(L+1)+1 < b) (hL : 2129 ≤ L)
    (htop : b < 2^(2*m)) (hm : m ≤ 4*K*L) :
    u+1 ≡ z [MOD 54445993398467509538700] ∧
    ∃ r : ℕ, 1 ≤ r ∧ 13611498349616877384675*r < 16*K ∧
      d = 2^(Nat.log 2 (L+1))*13611498349616877384675*r := by
  have hh := Nat.lt_two_pow_self (n := L+1)
  have f := force_signed hb hp hw (by omega) hL
  have h1 := deep_multiple (signed_deep hb hl hp hd hw) hd
    (Nat.pow_log_le_self 2 (by omega : L+1 ≠ 0))
  have h2 : 13611498349616877384675 ∣ d :=
    dvd_trans (by decide : 13611498349616877384675 ∣ 54445993398467509538700) f.1
  have hc : Nat.Coprime 2 13611498349616877384675 := by decide
  obtain ⟨r,hr⟩ := (hc.pow_left _).mul_dvd_of_dvd_of_dvd h1 h2
  refine ⟨f.2,r,?_,?_,hr⟩
  · by_contra! h
    rw [show r=0 by omega,mul_zero] at hr
    omega
  have h15 := fifteen hb hp (by omega) (by omega)
  have hn : w ≠ 2^u := by
    have hu := Phases.power u
    unfold Phases.Letter at hu
    rw [Nat.dvd_iff_mod_eq_zero] at h15
    omega
  have hdw := signed_size hw hd hn
  have hwb := Nat.le_mul_of_pos_left w (Nat.two_pow_pos v)
  have he : d < 2*m+1 := by
    apply (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
    rw [pow_succ]
    omega
  have hlog := Nat.lt_pow_succ_log_self (by decide : 1 < 2) (L+1)
  rw [pow_succ] at hlog
  apply Nat.lt_of_mul_lt_mul_right (a := L)
  calc
    _ < 13611498349616877384675*r * (2^(Nat.log 2 (L+1))*2) :=
      Nat.mul_lt_mul_of_pos_left (by omega) (by
        by_contra! hz
        rw [show r=0 by omega,mul_zero] at hr
        omega)
    _ = 2*d := by rw [hr]; ring
    _ ≤ 16*K*L := by
      rw [show (16:ℕ)*K*L = 4*(4*K*L) by ring]
      omega

#print axioms deep_multiple
#print axioms signed_grid
end OrbitChain.Contact
