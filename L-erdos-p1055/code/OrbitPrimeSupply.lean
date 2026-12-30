import OrbitJumpMiss

/- A conditional interface for a prime-terminal estimate at variable cutoff.
   The analytic input is isolated in PrimeSupply. -/
namespace OrbitChain.Contact.SingleJump

def Survives (L a c z t : ℕ) : Prop :=
  ∀ p : ℕ, p.Prime → p ≤ L →
    (∀ i ≤ a, 1 + 2^i*(t : ZMod p) ≠ 0) ∧
    (∀ i ≤ c, 1 + 2^i*jump (2^z) a (t : ZMod p) ≠ 0)

def CutExample (L l z : ℕ) : Prop :=
  ∃ b : ℕ, b ≤ 2*height l ∧
    Uncovered L (height l) (l+1+l) b (scale l l z) (center l l z-1)

def Compatible (z : ℕ) : Prop :=
  ∀ p : ℕ, p.Prime → 2 < p → orderOf (2 : ZMod p) = p-1 → p ∣ 2^z-1

def PrimeSupply (Y : ℕ → ℕ) : Prop :=
  ∀ z : ℕ, 1 ≤ z → Compatible z → ∀ N : ℕ, ∃ l t : ℕ,
    N ≤ l ∧ (t+1).Prime ∧ height l < t+1 ∧ t+1 ≤ 2*height l ∧
    Survives (Y l) l l z t

variable {L l z t : ℕ}

theorem compatible_projects (hc : Compatible z) (M a c : ℕ) :
    Projects M a c z := by
  obtain ⟨v,hv⟩ := (dyadic M a z).mpr
    (fun p hp ho _ hs => hc p hp ho ((sweep_iff_order hp ho).mp hs))
  exact (projects_iff _ _ _ _).mpr
    ⟨v,fun p hp hl => ⟨fun i _ => (hv p hp hl).1 i,fun i _ => (hv p hp hl).2 i⟩⟩

theorem cut_of_prime (hz : z ≤ l) (hc : Compatible z)
    (hp : (t+1).Prime) (hb : height l < t+1) (hu : t+1 ≤ 2*height l)
    (hs : Survives L l l z t) : CutExample L l z := by
  have hM : 2 ≤ height l := Nat.pow_le_pow_right (n := 2) (by decide)
    (show 1 ≤ 4*(l+1+l) by omega)
  have hsize : 2^(l+1+l)*scale l l z < height l := by
    rw [scale_eq,← pow_add]
    exact Nat.pow_lt_pow_right (by decide) (by omega)
  obtain ⟨v,hv⟩ := (projects_iff _ _ _ _).mp (compatible_projects hc (height l) l l)
  have hr : 2 ∣ t := by have := hp.eq_two_or_odd; omega
  have htop : path l l z t 0 < (height l)^2 := by
    have hh := Nat.pow_le_pow_right (by decide : 0 < 2) (show 1 ≤ l+1+l by omega)
    have h2 := (Nat.mul_le_mul_right (scale l l z) hh).trans_lt hsize
    rw [pow_one] at h2
    have ht := Nat.mul_lt_mul_of_pos_right h2 (by omega : 0 < height l)
    have h1 := Nat.mul_le_mul_left (scale l l z) hu
    rw [← Nat.mul_assoc,Nat.mul_comm (scale l l z) 2] at h1
    have := path_start l l z t
    rw [pow_two]
    omega
  have hcop (i : ℕ) (hi : i ≤ l+1+l) :
      Nat.Coprime (path l l z t i) (∏ k ∈ Finset.range (l+1+l), ratios l z k) := by
    rw [total,scale_eq]
    exact (Nat.prime_two.coprime_iff_not_dvd.mpr
      (odd_rough hr hi 2 Nat.prime_two le_rfl)).symm.pow_right _
  have hx := (exact_of_rough (L := L) (path l l z t) (path l l z v) (ratios l z)
    (path_end _ _ _ _) hp hb htop (fun _ hi => steps hi)
    (by rw [total]; exact hsize) hcop (fun _ hi => path_rough hs hi)
    (fun _ hi => raw_step hi) (fun _ hi => path_rough hv hi)).2
  rw [total,← path_start l l z t,Nat.add_sub_cancel_left] at hx
  exact ⟨t+1,hu,hx⟩

theorem balanced_cut_iff {Y : ℕ → ℕ} (hs : PrimeSupply Y) :
    (∀ z : ℕ, 1 ≤ z → ∃ N : ℕ, ∀ l ≥ N, ¬ CutExample (Y l) l z) ↔
    (∀ n : ℕ, ∃ p : ℕ, p.Prime ∧ n < p ∧ orderOf (2 : ZMod p) = p-1) := by
  constructor
  · intro h
    rw [← finite_iff_order,finite_iff,← single_jump_iff]
    intro z hz
    by_contra hn
    push Not at hn
    have hc : Compatible z := by
      intro p hp ho hf
      obtain ⟨a,ha⟩ := hn p
      exact (dyadic p a z).mp ha p hp ho le_rfl ((sweep_iff_order hp ho).mpr hf)
    obtain ⟨N,hN⟩ := h z hz
    obtain ⟨l,t,hl,hp,hb,hu,hv⟩ := hs z hz hc (max N z)
    exact hN l (by omega) (cut_of_prime (by omega) hc hp hb hu hv)
  · intro h z hz
    obtain ⟨N,hN⟩ := projection_barrier.mpr h z hz
    refine ⟨N,?_⟩
    rintro l hl ⟨b,_,hmiss⟩
    have hh : N ≤ height l := (show N ≤ 4*(l+1+l) by omega).trans
      (Nat.lt_two_pow_self (n := 4*(l+1+l))).le
    exact hN l l _ hl hl hh (projects_of_miss hmiss)

#print axioms compatible_projects
#print axioms cut_of_prime
#print axioms balanced_cut_iff

end OrbitChain.Contact.SingleJump
