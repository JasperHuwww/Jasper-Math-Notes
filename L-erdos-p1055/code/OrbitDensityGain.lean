import OrbitDensityPath
namespace OrbitChain.Spacing.Density
open OrbitChain.Global

variable {q : ℚ} {D W x y s e p r m t : ℕ}

theorem finite_input (hq : 0 ≤ q) (hD : 2 ≤ D) (hs : Stock q D r)
    (hr : ceiling q D W < (r : ℚ)) : Input q D r W := by
  have hc : 0 ≤ curve q W := (Nat.cast_nonneg _).trans (floor hq W)
  have he : 0 ≤ envelope q D W := mul_nonneg (by positivity) hc
  unfold ceiling at hr
  exact ⟨hq,hD,hs,by linarith⟩

theorem up_gain (hq : 0 ≤ q) (hD : 2 ≤ D) (hs : Stock q D (s+1))
    (hr : ceiling q D W < ((s+1:ℕ) : ℚ)) (h : Up x y s e) :
    2^(s+W+1) < y := by
  have hp := basic h
  have hx := hp.2.1
  have hg : W < Nat.log 2 ((x+1)/2*e) :=
    lt_of_not_ge (fun hh => hr.not_ge (marked_length (finite_input hq hD hs hr) h hh))
  have he := Nat.pow_le_of_le_log (by have := hp.1;exact
    (Nat.mul_pos (by omega : 0 < (x+1)/2) this).ne') (show W+1 ≤ _ from hg)
  have hh := he.trans (Nat.mul_le_mul_right e (show (x+1)/2 ≤ x-1 by omega))
  rw [Nat.add_assoc,pow_add]
  have hb := hp.2.2.2.2.2.2.2
  rw [Nat.mul_assoc] at hb
  exact (Nat.mul_le_mul_left _ hh).trans_lt (by have := hp.2.2.2.1;omega)

theorem class_bound {a : ℕ+} (hq : 0 ≤ q) (hD : 2 ≤ D)
    (hs : Stock q D a) (hr : ceiling q D W < ((a : ℕ) : ℚ))
    (ha : 2 ≤ (a : ℕ)) (hp : p.Prime) (h : IsOfClass a p) : 2^((a : ℕ)+W) < p := by
  have hl : 5 ≤ p := by
    induction a generalizing p with
    | one => exact False.elim ((by decide : ¬2 ≤ ((1 : ℕ+) : ℕ)) ha)
    | succ r _ => exact (next_prime hp h).1
  obtain ⟨x,e,_,he⟩ := class_path hp hl h
  have heq : (a : ℕ)-1+1 = (a : ℕ) := by omega
  have hh := up_gain hq hD (by rwa [heq] : Stock q D ((a : ℕ)-1+1))
    (W:=W) (by rwa [heq]) he
  rwa [show (a : ℕ)-1+W+1 = (a : ℕ)+W by omega] at hh

theorem descent_bound {u : ℕ → ℕ} (h : Descent u s) (hlen : 2 ≤ s)
    (hq : 0 ≤ q) (hD : 2 ≤ D) (hs : Stock q D (s-1))
    (hr : ceiling q D W < ((s-1:ℕ) : ℚ)) : 2^(s-1+W) < u 0 := by
  let m := s-2
  have hm : m ≤ s := Nat.sub_le _ _
  have hh : Descent u m := ⟨fun i hi => h.1 i (hi.trans hm), fun i hi => h.2 i (hi.trans_le hm)⟩
  have hl (i : ℕ) (hi : i ≤ m) : 5 ≤ u i := by
    have ht := size h (hi.trans hm)
    have h2 := Nat.pow_le_pow_right (by decide : 0 < 2) (by unfold m at hi;omega : 2 ≤ s-i)
    omega
  obtain ⟨e,he⟩ := to_up hh hl
  have heq : m+1=s-1 := by unfold m;omega
  have hh' := up_gain hq hD (by rwa [heq] : Stock q D (m+1)) (W:=W) (by rwa [heq]) he
  rwa [show m+W+1=s-1+W by omega] at hh'

theorem power (hq : 0 ≤ q) (hw : 0 < W) (hpow : (2+q)^m ≤ (2:ℚ)^t) :
    (curve q W)^m ≤ (2*(W:ℚ))^t := by
  let k := Nat.log 2 W
  have hk : W < 2^(k+1) := Nat.lt_pow_succ_log_self (by decide) _
  have hk' : 2^k ≤ W := Nat.pow_log_le_self _ hw.ne'
  have hu := monotone hq hk.le
  have hl : 0 ≤ curve q W := (Nat.cast_nonneg _).trans (floor hq W)
  rw [dyadic] at hu
  calc
    _ ≤ ((2+q)^(k+1))^m := pow_le_pow_left₀ hl hu _
    _ = ((2+q)^m)^(k+1) := by rw [← pow_mul,Nat.mul_comm, pow_mul]
    _ ≤ ((2:ℚ)^t)^(k+1) := pow_le_pow_left₀ (by positivity) hpow _
    _ = ((2:ℚ)^(k+1))^t := by rw [← pow_mul,Nat.mul_comm, pow_mul]
    _ ≤ _ := pow_le_pow_left₀ (by positivity) (by
      rw [pow_succ']
      exact mul_le_mul_of_nonneg_left (by exact_mod_cast hk') (by decide)) _

theorem threshold (hq : 0 ≤ q) (hw : 0 < W) (hpow : (2+q)^m ≤ (2:ℚ)^t)
    (hsize : ((1+q)*((D:ℚ)+2))^m * (2*(W:ℚ))^t < (r:ℚ)^m) :
    ceiling q D W < (r:ℚ) := by
  by_contra! hbad
  have hhigh := pow_le_pow_left₀ (Nat.cast_nonneg (α:=ℚ) r) hbad m
  unfold ceiling envelope at hhigh
  rw [← mul_assoc,mul_pow] at hhigh
  exact hsize.not_ge (hhigh.trans (mul_le_mul_of_nonneg_left (power hq hw hpow) (by positivity)))

theorem beta (hw : 0 < W) (hsize : (12*(D+2))^20 * W^39 < r^20) :
    ceiling (13/7) D W < (r:ℚ) := by
  apply threshold (by norm_num) hw (by norm_num : (2+(13:ℚ)/7)^20 ≤ 2^39)
  have hs : (12*((D:ℚ)+2))^20 * (W:ℚ)^39 < (r:ℚ)^20 := by exact_mod_cast hsize
  apply lt_of_le_of_lt _ hs
  rw [mul_pow,mul_pow 2,mul_pow 12]
  rw [show (1+(13:ℚ)/7)^20 * ((D:ℚ)+2)^20 * (2^39 * (W:ℚ)^39) =
       ((1+(13:ℚ)/7)^20 * 2^39)*(((D:ℚ)+2)^20 * (W:ℚ)^39) by ring,mul_assoc (12^20 : ℚ)]
  exact mul_le_mul_of_nonneg_right (by norm_num) (by positivity)

theorem class_power {a : ℕ+} (hD : 2 ≤ D) (hs : Stock (13/7) D a)
    (hw : 0 < W) (hsize : (12*(D+2))^20 * W^39 < (a:ℕ)^20)
    (ha : 2 ≤ (a : ℕ)) (hp : p.Prime) (h : IsOfClass a p) : 2^((a : ℕ)+W) < p :=
  class_bound (by norm_num) hD hs (beta hw hsize) ha hp h

theorem descent_power {u : ℕ → ℕ} (h : Descent u s) (hlen : 2 ≤ s)
    (hD : 2 ≤ D) (hs : Stock (13/7) D (s-1)) (hw : 0 < W)
    (hsize : (12*(D+2))^20 * W^39 < (s-1)^20) : 2^(s-1+W) < u 0 :=
  descent_bound h hlen (by norm_num) hD hs (beta hw hsize)

#print axioms finite_input
#print axioms up_gain
#print axioms class_bound
#print axioms descent_bound
#print axioms power
#print axioms threshold
#print axioms beta
#print axioms class_power
#print axioms descent_power

end OrbitChain.Spacing.Density
