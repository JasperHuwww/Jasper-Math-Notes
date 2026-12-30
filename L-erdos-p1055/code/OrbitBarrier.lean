import OrbitChain
import Mathlib.Data.Nat.ChineseRemainder
import Mathlib.NumberTheory.LSeries.PrimesInAP
import Mathlib.Data.Nat.Log
import Mathlib.Tactic.NormNum

/- A fixed prime cutoff cannot replace M in p1055_orbit_product_cover.
   No claim is made about failure with the original cutoff M. -/
namespace OrbitChain.Barrier

def coeff (i : ℕ) := if i%2 = 0 then 122 else 2
def up (b : ℕ) : ℕ → ℕ
  | 0 => b
  | i+1 => coeff i * up b i - 1

theorem coeff_cases (i : ℕ) : coeff i = 122 ∨ coeff i = 2 := by unfold coeff; split <;> simp
theorem up_ge {b : ℕ} (hb : 1 ≤ b) (i : ℕ) : b ≤ up b i := by
  induction i with
  | zero => exact le_rfl
  | succ i ih => rw [up]; rcases coeff_cases i with h|h <;> rw [h] <;> omega

theorem up_eq {b : ℕ} (hb : 1 ≤ b) (i : ℕ) :
    up b (i+1) + 1 = coeff i * up b i := by
  rw [up]
  have := up_ge hb i
  rcases coeff_cases i with h|h <;> rw [h] <;> omega

def State (p x : ℕ) : Prop :=
  if p = 3 then x % 3 = 1
  else if p = 41 then ((x%41 + 1)^20)%41 = 40
  else 81*x ≡ 1 [MOD p]

theorem local_seed {p : ℕ} (hp : p.Prime) : ∃ a : ℕ, ∀ b : ℕ, b ≡ a [MOD p] → State p b := by
  by_cases h : p = 3
  · subst p
    exact ⟨1, fun b hb => (show b%3 = 1 from hb)⟩
  by_cases h' : p = 41
  · subst p
    refine ⟨2, fun b hb => ?_⟩
    change ((b%41 + 1)^20)%41 = 40
    rw [show b%41 = 2 from hb]
    decide
  have hc : p.Coprime 81 := by
    refine hp.coprime_iff_not_dvd.mpr fun hd => ?_
    have h3 := hp.dvd_of_dvd_pow (show p ∣ 3^4 from hd)
    exact h ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_three).mp h3)
  obtain ⟨k, hk, hk'⟩ := Nat.chineseRemainder hc 1 0
  obtain ⟨a, rfl⟩ := Nat.modEq_zero_iff_dvd.mp hk'
  refine ⟨a, fun b hb => ?_⟩
  simpa [State, h, h'] using (hb.mul_left 81).trans hk

theorem state_nonzero {p x : ℕ} (hp : p.Prime) (hs : State p x) : ¬ p ∣ x := by
  unfold State at hs
  split at hs
  · subst p; omega
  split at hs
  · subst p
    intro hd
    rw [Nat.dvd_iff_mod_eq_zero.mp hd] at hs
    revert hs
    decide
  · intro hd
    exact hp.not_dvd_one (Nat.modEq_zero_iff_dvd.mp
      (hs.symm.trans (Nat.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_right hd _))))

theorem state_step {p x y z : ℕ} (hp : p.Prime) (hs : State p x)
    (hy : y+1 = 122*x) (hz : z+1 = 2*y) : ¬p ∣ y ∧ State p z := by
  have he : z+3 = 244*x := by omega
  unfold State at *
  split at hs
  · subst p
    change ¬3 ∣ y ∧ z%3 = 1
    omega
  rename_i hp3
  rw [ite_eq_right hp3]
  split at hs
  · subst p
    have hc : ∀ r : Fin 41, ((r.val+1)^20)%41 = 40 →
        (122*r.val+40)%41 ≠ 0 ∧ (((244*r.val+38)%41+1)^20)%41 = 40 := by decide +kernel
    have h := hc ⟨x%41, Nat.mod_lt _ (by decide)⟩ hs
    change (122*(x%41)+40)%41 ≠ 0 ∧ (((244*(x%41)+38)%41+1)^20)%41 = 40 at h
    have hy' : y ≡ 122*(x%41)+40 [MOD 41] := by
      exact (show y ≡ 122*x+40 [MOD 41] from
        (Nat.modEq_iff_dvd' (by omega)).mpr (by omega)).trans
        (((Nat.mod_modEq x 41).symm.mul_left 122).add_right 40)
    have hz' : z ≡ 244*(x%41)+38 [MOD 41] := by
      exact (show z ≡ 244*x+38 [MOD 41] from
        (Nat.modEq_iff_dvd' (by omega)).mpr (by omega)).trans
        (((Nat.mod_modEq x 41).symm.mul_left 244).add_right 38)
    change ¬41 ∣ y ∧ ((z%41 + 1)^20)%41 = 40
    rw [Nat.dvd_iff_mod_eq_zero, show y%41 = _ from hy', show z%41 = _ from hz']
    exact h
  · rename_i hp41
    rw [ite_eq_right hp41]
    have hy' : 81*y ≡ 41 [MOD p] := by
      apply Nat.ModEq.add_right_cancel (Nat.ModEq.refl 81)
      rw [show 81*y+81 = 122*(81*x) by omega]
      exact hs.mul_left 122
    constructor
    · intro hd
      have hh := Nat.modEq_zero_iff_dvd.mp
        (hy'.symm.trans (Nat.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_right hd _)))
      exact hp41 ((Nat.prime_dvd_prime_iff_eq hp (by decide : Nat.Prime 41)).mp hh)
    · apply Nat.ModEq.add_right_cancel (Nat.ModEq.refl 81)
      rw [show 81*z+81 = 2*(81*y) by omega]
      exact hy'.mul_left 2

theorem rough {p b : ℕ} (hp : p.Prime) (hs : State p b) (hb : 1 ≤ b) (i : ℕ) :
    ¬p ∣ up b i := by
  have pairs (n : ℕ) : State p (up b (2*n)) ∧ ¬ p ∣ up b (2*n+1) := by
    induction n with
    | zero =>
      have h := state_step hp hs (show up b 1 + 1 = 122*b from up_eq hb 0)
        (show up b 2 + 1 = 2*up b 1 from up_eq hb 1)
      exact ⟨hs, h.1⟩
    | succ n ih =>
      have step (j : ℕ) (h : State p (up b (2*j))) :=
        state_step hp h
          (show up b (2*j+1)+1 = 122*up b (2*j) by rw [up_eq hb, coeff, ite_eq_left (by omega)])
          (show up b (2*j+1+1)+1 = 2*up b (2*j+1) by rw [up_eq hb, coeff, ite_eq_right (by omega)])
      have h : State p (up b (2*(n+1))) := by
        rw [show 2*(n+1)=2*n+1+1 by omega]
        exact (step n ih.1).2
      exact ⟨h, (step (n+1) h).1⟩
  rcases show i = 2*(i/2) ∨ i = 2*(i/2)+1 by omega with hi|hi
  · exact hi.symm ▸ state_nonzero hp (pairs (i/2)).1
  · exact hi.symm ▸ (pairs (i/2)).2

theorem arbitrarily_rough (L N : ℕ) :
    ∃ b > N, b.Prime ∧ ∀ i p : ℕ, p.Prime → p ≤ L → ¬p ∣ up b i := by
  let S := Nat.primesLE L
  have hpr (p : ℕ) (hp : p ∈ S) := (Nat.mem_primesLE.mp hp).2
  have hs : ∀ p : ℕ, ∃ a : ℕ, ∀ b : ℕ, p.Prime → b ≡ a [MOD p] → State p b := by
    intro p
    by_cases h : p.Prime
    · obtain ⟨a, ha⟩ := local_seed h
      exact ⟨a, fun b _ => ha b⟩
    · exact ⟨1, fun _ hp _ => (h hp).elim⟩
  choose seed hseed using hs
  obtain ⟨r, hr⟩ := Nat.chineseRemainderOfFinset seed id S (fun p hp => (hpr p hp).ne_zero)
    (fun p hp q hq hne => (Nat.coprime_primes (hpr p hp) (hpr q hq)).mpr hne)
  have hc : r.Coprime (∏ p ∈ S, p) := Nat.Coprime.prod_right fun p hp =>
    ((hpr p hp).coprime_iff_not_dvd.mpr
      (state_nonzero (hpr p hp) (hseed p r (hpr p hp) (hr p hp)))).symm
  obtain ⟨b, hb, hbp, hbr⟩ := Nat.forall_exists_prime_gt_and_modEq N
    (Finset.prod_ne_zero_iff.mpr (fun p hp => (hpr p hp).ne_zero)) hc
  refine ⟨b, hb, hbp, fun i p hp hpl => ?_⟩
  have hm : p ∈ S := Nat.mem_primesLE.mpr ⟨hpl, hp⟩
  exact rough hp (hseed p b hp ((hbr.of_dvd (Finset.dvd_prod_of_mem id hm)).trans (hr p hm)))
    hbp.pos i

def ratio (i : ℕ) := if i%2 = 0 then 2 else 122

theorem down_eq {b : ℕ} (hb : 1 ≤ b) (n i : ℕ) (hi : i < 2*n) :
    up b (2*n-i) + 1 = ratio i * up b (2*n-(i+1)) := by
  have he := up_eq hb (2*n-(i+1))
  rw [show 2*n-(i+1)+1 = 2*n-i by omega] at he
  rw [he]
  have hc : coeff (2*n-(i+1)) = ratio i := by
    unfold coeff ratio
    split <;> split <;> omega
  rw [hc]

theorem ratio_product (n : ℕ) : (∏ i ∈ Finset.range (2*n), ratio i) = 244^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [show 2*(n+1)=2*n+1+1 by omega, Finset.prod_range_succ, Finset.prod_range_succ,
      ih, pow_succ, show ratio (2*n)=2 by unfold ratio; rw [ite_eq_left (by omega)],
      show ratio (2*n+1)=122 by unfold ratio; rw [ite_eq_right (by omega)]]
    ring

theorem up_bound {b : ℕ} (hb : 1 ≤ b) (n : ℕ) : up b (2*n) ≤ 244^n * b := by
  induction n with
  | zero => simp [up]
  | succ n ih =>
    have h1 := up_eq hb (2*n)
    have h2 := up_eq hb (2*n+1)
    rw [coeff, ite_eq_left (by omega)] at h1
    rw [coeff, ite_eq_right (by omega)] at h2
    rw [show 2*(n+1)=2*n+1+1 by omega, pow_succ, Nat.mul_comm (244^n), Nat.mul_assoc]
    omega

-- A prime seed above the indicated threshold produces a miss at scale
-- m = floor(log_2 b)-1. The target cutoff may grow with the seed.
theorem cutMiss_of_seed {L b : ℕ} (hbp : b.Prime)
    (hr : ∀ i p : ℕ, p.Prime → p ≤ L+244 → ¬ p ∣ up b i)
    (hm0 : 39 ≤ Nat.log 2 b - 1) :
    let m := Nat.log 2 b - 1
    let s := 2 * (m/16+1)
    2 ≤ s ∧ m ≤ 4*2*s ∧ CutMiss L (2^m) s b := by
  let m := Nat.log 2 b - 1
  let M := 2^m
  let n := m/16 + 1
  have hml : 39 ≤ m := hm0
  have hm : 0 < M := Nat.two_pow_pos _
  have hbM : M < b := by
    have h := Nat.pow_log_le_self 2 hbp.ne_zero
    rw [show Nat.log 2 b = m+1 by unfold m; omega, pow_succ] at h
    change M*2 ≤ b at h
    omega
  have hu : b < 4*M := by
    have h := Nat.lt_pow_succ_log_self (by decide : 1 < 2) b
    rw [show (Nat.log 2 b).succ = m+2 by unfold m; omega, pow_add, Nat.mul_comm] at h
    exact h
  have hsize : 2^(2*n) * 244^n < M := by
    have h : 244^n ≤ (2^8)^n := Nat.pow_le_pow_left (by decide) _
    refine lt_of_le_of_lt (Nat.mul_le_mul_left (2^(2*n)) h) ?_
    rw [← pow_mul, ← pow_add]
    exact Nat.pow_lt_pow_right (by decide) (by unfold n; omega)
  have ht : up b (2*n) < M^2 := by
    have h4 : 4 ≤ 2^(2*n) := Nat.pow_le_pow_right (n := 2) (by decide)
      (show 2 ≤ 2*n by unfold n; omega)
    have hmul := lt_of_le_of_lt (Nat.mul_le_mul_right (244^n) h4) hsize
    apply lt_of_le_of_lt (up_bound hbp.pos n)
    calc
      _ ≤ 244^n * (4*M) := Nat.mul_le_mul_left _ hu.le
      _ = (4*244^n)*M := by ring
      _ < M^2 := by rw [pow_two]; exact Nat.mul_lt_mul_of_pos_right hmul hm
  obtain ⟨z, hz, hzp, hv⟩ := arbitrarily_rough M 1
  change 2 ≤ 2*n ∧ m ≤ 4*2*(2*n) ∧ CutMiss L M (2*n) b
  refine ⟨by unfold n; omega, by unfold n; omega, ?_⟩
  apply cutMiss_of_rough (fun i => up b (2*n-i)) (fun i => up z (2*n-i)) ratio
  · simp [up]
  · exact hbp
  · exact hbM
  · simpa using ht
  · intro i hi
    refine ⟨?_, ?_, down_eq hbp.pos n i hi⟩ <;> unfold ratio <;> split <;> decide
  · rw [ratio_product]
    exact hsize
  · intro i _
    rw [ratio_product]
    apply Nat.coprime_of_dvd
    intro p hp hpd hpD
    have hp244 := hp.dvd_of_dvd_pow hpD
    have := Nat.le_of_dvd (by decide : 0 < 244) hp244
    exact hr _ p hp (by omega) hpd
  · exact fun i _ p hp hpl => hr _ p hp (by omega)
  · exact fun i hi => down_eq hzp.pos n i hi
  · exact fun i _ p hp hpl => hv _ p hp hpl

-- K=2. All projections are still required up to M. Only the final
-- covering prime is restricted to the fixed interval [2,L].
theorem fixed_cutoff_fails (L N : ℕ) :
    ∃ m ≥ N, ∃ s b : ℕ, 2 ≤ s ∧ m ≤ 4*2*s ∧ L < 2^m ∧ CutMiss L (2^m) s b := by
  let k := N+L+40
  obtain ⟨b, hb, hbp, hr⟩ := arbitrarily_rough (L+244) (2^k)
  let m := Nat.log 2 b - 1
  have hlog := Nat.log_mono_right (b := 2) hb.le
  rw [Nat.log_pow (by decide : 1 < 2)] at hlog
  have hml : N+L+39 ≤ m := by unfold k at hlog; unfold m; omega
  have hl : L < 2^m := lt_trans (show L < m by omega) Nat.lt_two_pow_self
  obtain ⟨hs, hms, hmiss⟩ := cutMiss_of_seed (L := L) hbp hr (show 39 ≤ m by omega)
  exact ⟨m, by omega, 2*(m/16+1), b, hs, hms, hl, hmiss⟩

#print axioms arbitrarily_rough
#print axioms fixed_cutoff_fails
end OrbitChain.Barrier
