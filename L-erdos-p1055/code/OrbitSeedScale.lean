import OrbitSeedBands
import OrbitReturns

/- One adjustable letter at the terminal end. All strict suffix offsets
   stay fixed, and large prime factors of the scale are harmless. -/
namespace OrbitChain.SeedWord

open Period Centers

def stretch (w : ℕ → ℕ) (s k i : ℕ) := if i+1 = s then w i * k else w i

variable {w : ℕ → ℕ} {s k i t L b p M : ℕ}

theorem stretch_legal (hw : Legal w s) (hk : 0 < k) : Legal (stretch w s k) s := by
  intro i hi
  unfold stretch
  split
  · exact ⟨dvd_mul_of_dvd_left (hw i hi).1 _,(hw i hi).2.trans (Nat.le_mul_of_pos_right _ hk)⟩
  · exact hw i hi

theorem before_end (w : ℕ → ℕ) (k : ℕ) (hi : i+t < s) :
    productAt (stretch w s k) i t = productAt w i t := by
  apply Finset.prod_congr rfl
  intro j hj
  have := Finset.mem_range.mp hj
  exact ite_eq_right (by omega : i+j+1 ≠ s)

theorem stretch_offset (w : ℕ → ℕ) (k : ℕ) (hi : i+t ≤ s) :
    offsetAt (stretch w s k) i t = offsetAt w i t := by
  apply Finset.sum_congr rfl
  intro j hj
  have := Finset.mem_range.mp hj
  exact before_end w k (by omega)

theorem stretch_product (w : ℕ → ℕ) (k : ℕ) (hi : i < s) :
    productAt (stretch w s k) i (s-i) = productAt w i (s-i) * k := by
  let t := s-i-1
  have he : i+t+1=s := by unfold t; omega
  rw [show s-i=t+1 by omega]
  unfold productAt
  rw [Finset.prod_range_succ, Finset.prod_range_succ]
  change productAt (stretch w s k) i t * stretch w s k (i+t) =
    productAt w i t * w (i+t) * k
  rw [before_end w k (by omega),stretch, ite_eq_left he,Nat.mul_assoc]

theorem stretch_total (w : ℕ → ℕ) (k : ℕ) (hs : 1 ≤ s) :
    total (stretch w s k) s = total w s * k := by
  simpa [productAt,total] using stretch_product w k (show 0 < s from hs)

theorem stretch_good (h : Good w s (k*b) p) : Good (stretch w s k) s b p := by
  intro i hi
  rcases hi.eq_or_lt with rfl | hi
  · simpa [productAt,offsetAt,Nat.modEq_zero_iff_dvd] using
      (show ¬ p ∣ b from fun hb => unit h (dvd_mul_of_dvd_right hb k))
  · rw [stretch_product w k hi,stretch_offset w k (by omega),Nat.mul_assoc]
    exact h i hi.le

theorem safe_factor (hw : Legal w s) (hk : p ∣ k) (hl : total w s < p)
    (hb : ¬ p ∣ b) : Good (stretch w s k) s b p := by
  intro i hi
  rcases hi.eq_or_lt with rfl | hi
  · simpa [productAt,offsetAt,Nat.modEq_zero_iff_dvd] using hb
  rw [stretch_product w k hi,stretch_offset w k (by omega)]
  intro he
  have hd : p ∣ offsetAt w i (s-i) := Nat.modEq_zero_iff_dvd.mp
    (he.symm.trans (Nat.modEq_zero_iff_dvd.mpr
      (dvd_mul_of_dvd_left (dvd_mul_of_dvd_right hk _) _)))
  have hp : 0 < offsetAt w i (s-i) := by
    have hh := Finset.single_le_sum (f := productAt w i)
      (fun j (_ : j ∈ Finset.range (s-i)) => Nat.zero_le _)
      (Finset.mem_range.mpr (show 0 < s-i by omega))
    change 1 ≤ offsetAt w i (s-i)
    simpa [productAt,offsetAt] using hh
  have hc := Returns.prod_offset (w := w) (i := i) (t := s-i)
    (fun j hj => (hw j hj).2) (by omega)
  have h1 := Nat.le_of_dvd (Nat.pos_of_ne_zero (nonzero hw)) (suffix_dvd w hi.le)
  have h2 := Nat.le_of_dvd hp hd
  omega

theorem stretch_sifted (hw : Legal w s) (hs : 1 ≤ s) (hb : b.Prime)
    (hk : k < b) (hk' : 0 < k) (hr : Rough (total w s) k)
    (ht : Sifted w s (k*b) L) : Sifted (stretch w s k) s b L := by
  intro p hp h
  rw [stretch_total w k hs] at h
  rcases h with hl | hd
  · exact stretch_good (ht p hp (.inl hl))
  rcases hp.dvd_mul.mp hd with hd | hd
  · exact stretch_good (ht p hp (.inr hd))
  have hl := lt_of_not_ge (fun he => hr p hp he hd)
  have hpb : p < b := (Nat.le_of_dvd hk' hd).trans_lt hk
  exact safe_factor hw hd hl (fun he => hpb.ne ((Nat.prime_dvd_prime_iff_eq hp hb).mp he))

theorem stretch_miss (hw : Legal w s) (hs : 1 ≤ s) (hb : b.Prime)
    (hm : M < b) (hu : b ≤ 2*M) (hk : 0 < k) (hr : Rough (total w s) k)
    (hsize : 2^s * (total w s*k) < M) (hl : s+1 ≤ L) (ht : Sifted w s (k*b) L) :
    Nat.gcd (total w s*k) (offsetAt w 0 s) = 1 ∧
    Uncovered L M s b (total w s*k) (offsetAt w 0 s) := by
  have hk' : k < b := (Nat.le_mul_of_pos_left _ (Nat.pos_of_ne_zero (nonzero hw))).trans_lt
    ((Nat.le_mul_of_pos_left _ (Nat.two_pow_pos s)).trans_lt (hsize.trans hm))
  have hx := near (stretch_legal hw hk) hs hb hm hu (by rwa [stretch_total w k hs])
    hl (stretch_sifted hw hs hb hk' hk hr ht)
  rwa [stretch_total w k hs,stretch_offset w k (by omega)] at hx

theorem stretch_band {K r n : ℕ} {Y : ℕ → ℕ} (hw : Legal w s)
    (hs : 1 ≤ s) (he : s = radius (K*r) n) (hb : 2^n < b) (hu : b < 2^(n+1))
    (hk : 0 < k) (hc : (total w s*k)^r < 2^n) (ht : Sifted w s (k*b) (Y n)) :
    Band (FixedCut Y) K r n := by
  unfold Band
  rw [← he]
  exact ⟨stretch w s k,b,stretch_legal hw hk,by rwa [stretch_total w k hs],
    hb,hu,fun p hp hl => stretch_good (ht p hp (.inl hl))⟩

#print axioms stretch_legal
#print axioms before_end
#print axioms stretch_offset
#print axioms stretch_product
#print axioms stretch_total
#print axioms stretch_good
#print axioms safe_factor
#print axioms stretch_sifted
#print axioms stretch_miss
#print axioms stretch_band

end OrbitChain.SeedWord
