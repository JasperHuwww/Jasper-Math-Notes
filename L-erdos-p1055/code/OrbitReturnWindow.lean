import OrbitReturnGrowth
import OrbitSingleJump
import Mathlib.NumberTheory.Primorial

/- Arbitrary nonempty words between long doubling runs,
   a growing sieve cutoff, and short intervals of admissible starts. -/
namespace OrbitChain.Spacing.ReturnWindow
open OrbitChain.Contact OrbitChain.Spacing.ReturnGrowth
open OrbitChain.Contact.SingleJump

def UnitsRun (Q L t : ℕ) := ∀ i ≤ L, Nat.Coprime (1 + 2^i*t) Q

def FullGrowth (Y : ℕ → ℕ) : Prop :=
  ∀ B : ℕ, ∃ N : ℕ, ∀ L ≥ N, ∀ n e y : ℕ,
    UnitsRun (primorial (Y L)) L n →
    Journey (primorial (Y L)) (1+2^L*n) e y →
    UnitsRun (primorial (Y L)) L (y-1) → B ≤ e

def WindowGrowth (Y M : ℕ → ℕ) : Prop :=
  ∀ B : ℕ, ∃ N : ℕ, ∀ L ≥ N, ∀ n e y : ℕ,
    M L ≤ n → n < M L + primorial (Y L) →
    UnitsRun (primorial (Y L)) L n →
    Journey (primorial (Y L)) (1+2^L*n) e y →
    UnitsRun (primorial (Y L)) L (y-1) → B ≤ e

def Cofinal (Y : ℕ → ℕ) := ∀ i, ∃ N, ∀ L ≥ N, i ≤ Y L

variable {Y M : ℕ → ℕ}

open scoped Classical in
noncomputable def F (i : ℕ) :=
  (Finset.range (i+1)).filter (fun p => p.Prime ∧ Sweep p)
theorem memF {i p : ℕ} : p ∈ F i ↔ p ≤ i ∧ p.Prime ∧ Sweep p := by simp [F]

theorem sufficient (hf : Unbounded) (hY : Cofinal Y) : FullGrowth Y := by
  let q (i : ℕ) := ∏ p ∈ F i, p
  have hq (i : ℕ) : 1 ≤ q i := Finset.prod_pos fun p hp => (memF.mp hp).2.1.pos
  have hdiv (i j : ℕ) (hij : i ≤ j) : q i ∣ q j := by
    apply Finset.prod_dvd_prod_of_subset _ _ id
    intro p hp
    obtain ⟨hpi,hs⟩ := memF.mp hp
    exact memF.mpr ⟨hpi.trans hij,hs⟩
  have hforce (i : ℕ) : Forced (q i) (i+3) := by
    apply forced_of_sweep (F i) _ rfl
    intro p hp
    obtain ⟨hpi,hp,hfull⟩ := memF.mp hp
    exact ⟨hp,by omega,hfull⟩
  have hub (M : ℕ) : ∃ i, M ≤ q i := by
    obtain ⟨p,hp,hl,hfull⟩ := hf (M+2)
    have hd : p ∣ q p := Finset.dvd_prod_of_mem id (memF.mpr ⟨le_rfl,hp,hfull⟩)
    exact ⟨p,le_trans (by omega : M ≤ p) (Nat.le_of_dvd (hq p) hd)⟩
  intro B
  obtain ⟨i,hb⟩ := (unbounded_iff q hq hdiv (fun i => ⟨i+3,by omega,hforce i⟩)).mpr hub B

  obtain ⟨N,hN⟩ := hY i
  refine ⟨max N (i+1),?_⟩
  intro L hl n e y hu hj hv
  have hd : q i ∣ primorial (Y L) := by
    apply Finset.prod_primes_dvd
    · exact fun p hp => Nat.prime_iff.mp (memF.mp hp).2.1
    intro p hp
    obtain ⟨hi,hp,_⟩ := memF.mp hp
    exact hp.dvd_primorial_iff.mpr (hi.trans (hN L (by omega)))
  apply hb _ _ _ (by omega) _ _ (ReturnGrowth.projection hj hd)
  · rw [Nat.add_sub_cancel_left]
    exact dvd_mul_of_dvd_right (hforce i _ (fun j hj => (hu j (by omega)).of_dvd_right hd)) _
  · exact hforce i _ (fun j hj => (hv j (by omega)).of_dvd_right hd)

theorem one_jump {j n N K : ℕ} (hj : 2 ≤ j)
    (hn : ∀ p : ℕ, p.Prime → p ≤ K →
      SingleJump.Clear (n : ZMod p) ∧ SingleJump.Clear (SingleJump.jump j N (n : ZMod p))) :
    ∃ y, UnitsRun (primorial K) N n ∧ Journey (primorial K) (1+2^N*n) j y ∧
         UnitsRun (primorial K) N (y-1) := by
  let S := Nat.primesLE K
  have hS (p : ℕ) (hp : p ∈ S) := Nat.prime_of_mem_primesLE hp
  let Q := ∏ p ∈ S, p
  let x := 1+2^N*n
  let y := 2*j*x-1
  have hl : UnitsRun Q N n := by
    intro i _
    apply Nat.Coprime.prod_right
    intro p hp
    apply Nat.coprime_comm.mpr ((hS p hp).coprime_iff_not_dvd.mpr ?_)
    rw [← ZMod.natCast_eq_zero_iff]
    simpa using (hn p (hS p hp) (Nat.mem_primesLE.mp hp).1).1 i
  have hy : 2 ≤ 2*j*x := by
    have := Nat.le_mul_of_pos_right (2*j) (by unfold x;omega : 0 < x)
    omega
  have hr : UnitsRun Q N (y-1) := by
    intro i _
    apply Nat.Coprime.prod_right
    intro p hp
    apply Nat.coprime_comm.mpr ((hS p hp).coprime_iff_not_dvd.mpr ?_)
    rw [← ZMod.natCast_eq_zero_iff]
    have he : ((y-1 : ℕ) : ZMod p) = SingleJump.jump j N (n : ZMod p) := by
      unfold y
      rw [Nat.cast_sub (by omega),Nat.cast_sub (by omega)]
      simp only [x,SingleJump.jump,Nat.cast_mul,Nat.cast_add,Nat.cast_one,Nat.cast_pow,Nat.cast_ofNat]
      ring
    rw [Nat.cast_add,Nat.cast_one,Nat.cast_mul,Nat.cast_pow,Nat.cast_ofNat,he]
    exact (hn p (hS p hp) (Nat.mem_primesLE.mp hp).1).2 i
  have hc : Nat.Coprime y Q := by
    have h0 := hr 0 (Nat.zero_le _)
    have h1 : 1+(y-1)=y := by unfold y;omega
    simpa [h1] using h0
  exact ⟨y,hl,.one hj hc,hr⟩


theorem in_interval {j L K W : ℕ} (h : Simultaneous K j L) :
    ∃ n : ℕ, W ≤ n ∧ n < W + primorial K ∧
      ∀ p : ℕ, p.Prime → p ≤ K →
        SingleJump.Clear (n : ZMod p) ∧ SingleJump.Clear (SingleJump.jump j L (n : ZMod p)) := by
  obtain ⟨t,ht⟩ := h
  let Q := primorial K
  have hQ : 1 ≤ Q := primorial_pos K
  have hh : W ≤ t + W*Q := by have := Nat.le_mul_of_pos_right W hQ;omega
  let a := t+W*Q
  refine ⟨W+(a-W)%Q,Nat.le_add_right _ _,Nat.add_lt_add_left (Nat.mod_lt _ hQ) _,?_⟩
  intro p hp hle
  have hd : p ∣ Q := hp.dvd_primorial_iff.mpr hle
  have he := ((Nat.mod_modEq (a-W) Q).of_dvd hd).add_left W
  rw [Nat.add_sub_of_le hh] at he
  rw [(ZMod.natCast_eq_natCast_iff _ _ p).mpr he]
  rw [Nat.cast_add,Nat.cast_mul,(ZMod.natCast_eq_zero_iff Q p).mpr hd,mul_zero,add_zero]
  exact ht p hp hle

theorem necessary (h : WindowGrowth Y M) : Unbounded := by
  apply single_jump_iff.mp
  intro z hz
  obtain ⟨N,hN⟩ := h (2^z+1)
  refine ⟨Y N,fun a ha => ?_⟩
  have ht := (dyadic (Y N) N z).mpr ((dyadic (Y N) a z).mp ha)
  obtain ⟨n,hlo,hhi,hn⟩ := in_interval (W:=M N) ht
  obtain ⟨y,hl,he,hr⟩ := one_jump (Nat.pow_le_pow_right (by decide : 0 < 2) hz) hn
  have := hN N le_rfl n _ y hlo hhi hl he hr
  omega

theorem window_iff (hY : Cofinal Y) :
    WindowGrowth Y M ↔
      (∀ n : ℕ, ∃ p : ℕ, p.Prime ∧ n < p ∧ orderOf (2 : ZMod p) = p-1) := by
  rw [← finite_iff_order, finite_iff]
  refine ⟨necessary,?_⟩
  intro hu B
  obtain ⟨N,hN⟩ := sufficient hu hY B
  exact ⟨N,fun L hl n e y _ _ => hN L hl n e y⟩

#print axioms memF
#print axioms sufficient
#print axioms one_jump
#print axioms in_interval
#print axioms necessary
#print axioms window_iff

end OrbitChain.Spacing.ReturnWindow
