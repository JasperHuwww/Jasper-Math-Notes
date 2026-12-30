import OrbitBridge
import Mathlib.Data.Nat.ChineseRemainder
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Union

/- Existence in the whole terminal interval via a finite union bound. -/
namespace OrbitChain.Bridge

def wheel (L : ℕ) := ∏ p ∈ Nat.primesLE L, p

def bad (L s : ℕ) := (Nat.primesLE (2^s)).filter fun p =>
  L < p ∧ ∃ j ∈ Finset.Icc 1 s, p ∣ 2^j - 1

variable {N p L b M s : ℕ}

theorem wheel_pos (L : ℕ) : 0 < wheel L :=
  Finset.prod_pos fun _ h => (Nat.mem_primesLE.mp h).2.pos

theorem wheel_dvd (hp : p.Prime) (hl : p ≤ L) : p ∣ wheel L :=
  Finset.dvd_prod_of_mem (fun q => q) (Nat.mem_primesLE.mpr ⟨hl,hp⟩)

theorem wheel_coprime (hp : p.Prime) (hl : L < p) : Nat.Coprime p (wheel L) := by
  apply Nat.coprime_prod_right_iff.mpr
  intro q hq
  obtain ⟨hle,hqp⟩ := Nat.mem_primesLE.mp hq
  exact (Nat.coprime_primes hp hqp).mpr (by omega)

theorem filter_bound (r : ℕ) (hp : p.Prime) (hl : L < p) :
    ((Finset.range N).filter (fun i => p ∣ r + wheel L * i)).card ≤ N/p+1 := by
  let S := (Finset.range N).filter (fun i => p ∣ r + wheel L * i)
  have hi : Set.InjOn (fun i => i/p) (↑S : Set ℕ) := by
    intro i h j k he
    have hu := Nat.modEq_zero_iff_dvd.mpr (Finset.mem_filter.mp h).2
    have hv := Nat.modEq_zero_iff_dvd.mpr (Finset.mem_filter.mp k).2
    have hh := Nat.ModEq.add_left_cancel' r (hu.trans hv.symm)
    have hm : i%p = j%p := Nat.ModEq.cancel_left_of_coprime (wheel_coprime hp hl) hh
    change i/p = j/p at he
    rw [← Nat.div_add_mod i p, ← Nat.div_add_mod j p, he, hm]
  have sub : S.image (fun i => i/p) ⊆ Finset.range (N/p+1) := by
    intro a ha
    obtain ⟨i,h,rfl⟩ := Finset.mem_image.mp ha
    exact Finset.mem_range.mpr (Nat.lt_succ_of_le
      (Nat.div_le_div_right (Finset.mem_range.mp (Finset.mem_filter.mp h).1).le))
  simpa only [Finset.card_image_iff.mpr hi, Finset.card_range] using Finset.card_le_card sub

theorem find_safe (hL : 2 ≤ L) (hb : b.Prime) (hl : L < b)
    (hcount : ∑ p ∈ bad L s, (N/p+1) < N) :
    ∃ k : ℕ, 0 < k ∧ k < wheel L * N ∧ Safe s k ∧
      ∀ p : ℕ, p.Prime → p ≤ L → k*b ≡ 1 [MOD p] := by
  obtain ⟨u,h0,h1⟩ := Nat.chineseRemainder (wheel_coprime hb hl) 0 1
  obtain ⟨v,rfl⟩ := Nat.modEq_zero_iff_dvd.mp h0
  let r := v % wheel L
  let F := fun p => (Finset.range N).filter fun i => p ∣ r + wheel L*i
  have hc : ((bad L s).biUnion F).card < (Finset.range N).card := by
    rw [Finset.card_range]
    apply lt_of_le_of_lt Finset.card_biUnion_le
    refine lt_of_le_of_lt (Finset.sum_le_sum ?_) hcount
    intro p hp
    obtain ⟨hm,hgt,_⟩ := Finset.mem_filter.mp hp
    exact filter_bound r (Nat.mem_primesLE.mp hm).2 hgt
  obtain ⟨i,hi,hu⟩ := Finset.exists_mem_notMem_of_card_lt_card hc
  let k := r + wheel L*i
  have hres (p : ℕ) (hp : p.Prime) (hpl : p ≤ L) : k*b ≡ 1 [MOD p] := by
    apply Nat.ModEq.of_dvd (wheel_dvd hp hpl)
    have hkv : k ≡ v [MOD wheel L] := by
      unfold k r Nat.ModEq
      rw [Nat.add_mul_mod_self_left, Nat.mod_mod]
    rw [Nat.mul_comm]
    exact (hkv.mul_left b).trans h1
  have hsmall (p : ℕ) (hp : p.Prime) (hpl : p ≤ L) : ¬ p ∣ k := by
    intro hd
    exact hp.not_dvd_one (((hres p hp hpl).dvd_iff (dvd_refl _)).mp (dvd_mul_of_dvd_left hd _))
  have hk : 0 < k := Nat.pos_of_ne_zero (fun he => hsmall 2 Nat.prime_two hL (he ▸ dvd_zero _))
  refine ⟨k,hk,?_,?_,hres⟩
  · have hh := Nat.mul_le_mul_left (wheel L) (show i+1 ≤ N from Finset.mem_range.mp hi)
    have hr : r < wheel L := Nat.mod_lt v (wheel_pos L)
    rw [Nat.mul_succ] at hh
    unfold k; omega
  · intro p hp hd j hj hjs hjd
    have hlt : L < p := lt_of_not_ge (fun he => hsmall p hp he hd)
    have ht : 1 < 2^j := Nat.one_lt_pow (by omega) (by decide)
    have hle : p ≤ 2^s := (Nat.le_of_dvd (by omega : 0 < 2^j-1) hjd).trans
      ((Nat.sub_le _ _).trans (Nat.pow_le_pow_right (by decide) hjs))
    have hm : p ∈ bad L s := Finset.mem_filter.mpr ⟨Nat.mem_primesLE.mpr ⟨hle,hp⟩,
      hlt, j, Finset.mem_Icc.mpr ⟨hj,hjs⟩, hjd⟩
    exact hu (Finset.mem_biUnion.mpr ⟨p,hm,Finset.mem_filter.mpr ⟨hi,hd⟩⟩)

theorem cutoff_failure (hL : 2 ≤ L) (hLM : L ≤ M) (hs : 1 ≤ s)
    (hsize : 2^s*(2^s*(wheel L * N)) ≤ M)
    (hcount : ∑ p ∈ bad L s, (N/p+1) < N)
    (hb : b.Prime) (hbm : M < b) (hbM : b ≤ 2^s*M) :
    CutMiss L M s b := by
  obtain ⟨k,hk,hl,hsafe,hres⟩ := find_safe hL hb (hLM.trans_lt hbm) hcount
  exact bridge hLM (hL.trans hLM) hs hb hbm hbM hk
    ((Nat.mul_lt_mul_of_pos_left (Nat.mul_lt_mul_of_pos_left hl (Nat.two_pow_pos s))
      (Nat.two_pow_pos s)).trans_le hsize) hsafe hres

#print axioms cutoff_failure

-- All terminal primes in this interval work, possibly with different multipliers.
theorem example32 (b : ℕ) (hb : b.Prime) (hl : 2^32 < b) (hu : b ≤ 2^8 * 2^32) :
    CutMiss 11 (2^32) 8 b := by
  exact cutoff_failure (N := 28) (by decide) (by decide) (by decide)
    (by decide +kernel) (by decide +kernel) hb hl hu

#print axioms example32
end OrbitChain.Bridge
