import OrbitBalance

/- Removing the dyadic window from the pure obstruction. -/
namespace OrbitChain.Balance

def Ladder (n L : ℕ) : Prop := ∀ j ≤ L, (1+2^j*n).Prime

def NoPure (k C : ℕ) : Prop :=
  ∃ m₀ : ℕ, ∀ m ≥ m₀, ∀ L y : ℕ, m ≤ k*L+C → ¬ Pure m L y

def Growth (k C : ℕ) : Prop :=
  ∃ L₀ : ℕ, ∀ L ≥ L₀, ∀ n : ℕ, Ladder n L → 2^((2*k-1)*L+2*C) ≤ n

variable {k C L n m y : ℕ}

theorem pure_small (hk : 4 ≤ k) (hm : m ≤ k*L+C) (hp : Pure m L y) :
    Ladder (y-1) L ∧ y-1 < 2^((2*k-1)*L+2*C) := by
  refine ⟨fun j hj => (hp.2 j hj).2.2,?_⟩
  have ht := (hp.2 L le_rfl).2.1
  have hx : m*2 ≤ L + ((2*k-1)*L+2*C) := by
    have := congrArg (· * L) (show 2*k-1+1=2*k by omega)
    nlinarith
  have hh := Nat.pow_le_pow_right (by decide : 0 < 2) hx
  rw [pow_mul,pow_add _ L] at hh
  exact lt_of_not_ge (fun h => by have := Nat.mul_le_mul_left (2^L) h; omega)

theorem window (hk : 4 ≤ k) (hl : 8 ≤ L) (hp : Ladder n L)
    (hs : n < 2^((2*k-1)*L+2*C)) :
    ∃ m r y, L < 2*m ∧ m ≤ k*r+C ∧ Pure m r y := by
  have hn := (hp 0 (Nat.zero_le _)).two_le
  simp only [pow_zero,one_mul] at hn
  let t := Nat.log 2 (2^L*n)
  have hlo : 2^t ≤ 2^L*n := Nat.pow_log_le_self _ (by have := Nat.two_pow_pos L; exact Nat.mul_ne_zero (by omega) (by omega))
  have hhi : 2^L*n < 2^(t+1) := Nat.lt_pow_succ_log_self (by decide) _
  have ht : L ≤ t := by
    have := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
      (lt_of_le_of_lt (Nat.le_mul_of_pos_right _ (by omega : 0 < n)) hhi)
    omega
  have ht' : t < 2*(k*L+C) := by
    apply (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
    have hh := Nat.mul_lt_mul_of_pos_left hs (Nat.two_pow_pos L)
    rw [← pow_add] at hh
    rw [show 2*(k*L+C) = L + ((2*k-1)*L+2*C) by
      have := congrArg (· * L) (show 2*k-1+1=2*k by omega)
      nlinarith]
    exact hlo.trans_lt hh
  let m := t/2+1
  let r := min L ((m-1)/2)
  have hr : r ≤ L := min_le_left _ _
  have ha : m ≤ k*r+C := by
    by_cases h : L ≤ (m-1)/2
    · dsimp [r]; rw [min_eq_left h]; omega
    · have h' : r = (m-1)/2 := min_eq_right (by omega)
      have := Nat.mul_le_mul_right r hk
      omega
  let w := 2^(L-r)*n
  have hw : 2^r*w = 2^L*n := by
    unfold w
    rw [← Nat.mul_assoc,← pow_add,Nat.add_sub_of_le hr]
  have hw' : 2^m ≤ w := by
    apply Nat.le_of_mul_le_mul_left _ (Nat.two_pow_pos r)
    rw [hw,← pow_add]
    exact (Nat.pow_le_pow_right (by decide) (by omega : r+m ≤ t)).trans hlo
  have htop : 1+2^L*n < (2^m)^2 := by
    have hd : 2 ∣ 2^L*n := dvd_mul_of_dvd_left
      (by simpa using Nat.pow_dvd_pow 2 (show 1 ≤ L by omega)) _
    rw [pow_succ] at hhi
    rw [← pow_mul]
    apply lt_of_lt_of_le _ (Nat.pow_le_pow_right (by decide) (show t+1 ≤ m*2 by omega))
    rw [pow_succ]
    omega
  refine ⟨m,r,w+1,by omega,ha,by omega,?_⟩
  intro j hj
  rw [Nat.add_sub_cancel]
  have hlow := hw'.trans (Nat.le_mul_of_pos_left w (Nat.two_pow_pos j))
  have hu := Nat.mul_le_mul_right w (Nat.pow_le_pow_right (by decide : 0 < 2) hj)
  rw [hw] at hu
  refine ⟨by omega,by omega,?_⟩
  unfold w
  rw [← Nat.mul_assoc,← pow_add]
  exact hp _ (by omega)

theorem noPure_iff_growth (hk : 4 ≤ k) : NoPure k C ↔ Growth k C := by
  constructor
  · rintro ⟨m₀,he⟩
    refine ⟨2*m₀+8,?_⟩
    intro L hL n hp
    by_contra! hsmall
    obtain ⟨m,r,y,hL',ha,hp'⟩ := window hk (by omega) hp hsmall
    exact he m (by omega) r y ha hp'
  · rintro ⟨L₀,hg⟩
    refine ⟨k*L₀+C+1,?_⟩
    intro m hm L y ha hp
    have hl : L₀ ≤ L := by
      by_contra! h
      have := Nat.mul_le_mul_left k h.le
      omega
    obtain ⟨hlad,hs⟩ := pure_small hk ha hp
    exact hs.not_ge (hg L hl _ hlad)

theorem necessary (ho : OrbitCover) (hk : 4 ≤ k) (C : ℕ) : Growth k C := by
  apply (noPure_iff_growth hk).mp
  obtain ⟨m₀,h⟩ := orbit_cover_iff_exclusion.mp ho (k+C) (by omega)
  refine ⟨max m₀ (k+C+1),?_⟩
  intro m hm L y ha hp
  have hl : 2 ≤ L := by
    by_contra! hh
    have := Nat.mul_le_mul_left k (show L ≤ 1 by omega)
    omega
  have hx : m ≤ 4*(k+C)*L := by
    have := Nat.le_mul_of_pos_right C (show 0 < L by omega)
    nlinarith
  exact h m (by omega) L y hl hx (pure_chain hp)

/-- Conditional cover for the two alternatives of the finite test.
    The hypothesis on ladders does not mention shells or the orbit. -/
theorem cover_of_growth (hg : Growth 4 184) :
    ∃ m₀ : ℕ, ∀ m ≥ m₀, ∀ s D A y : ℕ,
    66015 ≤ s → m ≤ 4*s → 2^s ≤ D → 2^s*D < 2^m → A < D →
    y.Prime → 2^m < y → D*y < (2^m)^2+2^m → D*y-A < (2^m)^2 →
    let X := fun j : ℕ => (fun x => x - Nat.gcd D x)^[j] A
    let V := (Finset.Iic s).image X
    let w := fun j : ℕ => Nat.gcd D (X (j+1)) / Nat.gcd D (X j)
    X s = 0 → V.card = s+1 →
    (∀ x ∈ V, ∀ z ∈ V, x < z → 2*Nat.gcd D z ∣ Nat.gcd D x) →
    Alternatives w s 161 63 → Covered D (2^m) y V := by
  obtain ⟨m₀,h⟩ := (noPure_iff_growth (by decide : 4 ≤ 4)).mpr hg
  refine ⟨max m₀ 3,?_⟩
  intro m hm s D A y hs hk hd hsize hA hy hy' hb ht
  have hm' : 7 ≤ 2^m := le_trans (by decide : 7 ≤ 2^3)
    (Nat.pow_le_pow_right (by decide) (by omega))
  exact cover_of_pure (c := 161) (H := 63) hm' hk (by decide) hs hd hsize hA hy hy' hb ht
    (fun L z _ hL => h m (by omega) L z hL)

#print axioms pure_small
#print axioms window
#print axioms noPure_iff_growth
#print axioms necessary
#print axioms cover_of_growth
end OrbitChain.Balance
