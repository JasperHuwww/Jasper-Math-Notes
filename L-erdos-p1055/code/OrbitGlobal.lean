import OrbitChain

/- A global formulation using every descending path, with no restriction
   on the relative sizes of its two endpoints and no prescribed window. -/
namespace OrbitChain.Global

def Descent (u : ℕ → ℕ) (s : ℕ) : Prop :=
  (∀ i ≤ s, (u i).Prime) ∧
  ∀ i < s, u (i+1) ∣ u i + 1 ∧ 2*u (i+1) ≤ u i + 1

def Growth : Prop :=
  ∀ k : ℕ, 1 ≤ k → ∃ s₀ : ℕ, ∀ s ≥ s₀, ∀ u : ℕ → ℕ, Descent u s → 2^(k*s) ≤ u 0

variable {u : ℕ → ℕ} {s k i m : ℕ}

theorem size (h : Descent u s) (hi : i ≤ s) : 2^(s-i)+1 ≤ u i := by
  suffices hh : ∀ j ≤ s, 2^j+1 ≤ u (s-j) by
    simpa [Nat.sub_sub_self hi] using hh (s-i) (Nat.sub_le _ _)
  intro j hj
  induction j with
  | zero => simpa using (h.1 s le_rfl).two_le
  | succ j ih =>
    have hh := (h.2 (s-(j+1)) (by omega)).2
    rw [show s-(j+1)+1=s-j by omega] at hh
    have := ih (by omega)
    rw [pow_succ]
    omega

theorem decreasing (h : Descent u s) {d : ℕ} (hi : i+d ≤ s) : u (i+d) ≤ u i := by
  induction d with
  | zero => exact le_rfl
  | succ d ih =>
    have := (h.2 (i+d) (by omega)).2
    have := ih (by omega)
    rw [← Nat.add_assoc]
    omega

/-- A low top forces a long interval inside one dyadic window.
    Minimize bit length plus a linear penalty to choose its first vertex. -/
theorem localize (hk : 1 ≤ k) (hs : 32*k ≤ s) (h : Descent u s)
    (htop : u 0 < 2^(k*s)) :
    ∃ m d : ℕ, ∃ v : ℕ → ℕ, s ≤ 4*m ∧ m ≤ (8*k)*d ∧ Path (2^m) d v := by
  let f (i : ℕ) := Nat.log 2 (u i) + 2*k*i
  obtain ⟨i,hi,hmin⟩ := Finset.exists_min_image (Finset.Iic s) f
    ⟨0,Finset.mem_Iic.mpr (Nat.zero_le _)⟩
  have hi' := Finset.mem_Iic.mp hi
  let t := Nat.log 2 (u i)
  have ht : t + 2*k*i < k*s := by
    have hh := hmin 0 (Finset.mem_Iic.mpr (Nat.zero_le _))
    simp only [f,Nat.mul_zero,Nat.add_zero] at hh
    exact hh.trans_lt (Nat.log_lt_of_lt_pow (h.1 0 (Nat.zero_le _)).ne_zero htop)
  have hy : 2*i ≤ s := by
    by_contra! h'
    have := Nat.mul_lt_mul_of_pos_left h' (show 0 < k by omega)
    nlinarith
  have hz : s-i ≤ t := Nat.le_log_of_pow_le (by decide)
    (Nat.le_of_succ_le (size h hi'))
  let m := t/2+1
  let d := t/(8*k)
  have hd : 8*k*d ≤ t := by
    rw [Nat.mul_comm]
    exact Nat.div_mul_le_self _ _
  have hx : t < 8*k*d+8*k := by
    have := Nat.div_add_mod t (8*k)
    have := Nat.mod_lt t (by omega : 0 < 8*k)
    unfold d
    omega
  have hdi : i+d ≤ s := by
    by_contra! h'
    have := Nat.mul_lt_mul_of_pos_left h' (show 0 < k by omega)
    nlinarith
  refine ⟨m,d,fun j => u (i+j),by omega,by omega,?_,?_⟩
  · intro j hj
    have hji : i+j ≤ s := by omega
    have hp := h.1 _ hji
    have ht' : m < Nat.log 2 (u (i+j)) := by
      have hh := hmin (i+j) (Finset.mem_Iic.mpr hji)
      unfold f at hh
      rw [Nat.mul_add] at hh
      have hle := Nat.mul_le_mul_left (2*k) hj
      have hbd : 4*(2*k*d) ≤ t := by nlinarith only [hd]
      omega
    have hbot := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mpr ht'
    refine ⟨hbot.trans_le (Nat.pow_log_le_self _ hp.ne_zero),?_,hp⟩
    rw [← pow_mul]
    exact lt_of_le_of_lt (decreasing h hji)
      ((Nat.lt_pow_succ_log_self (by decide : 1 < 2) (u i)).trans_le
        (Nat.pow_le_pow_right (by decide) (by omega)))
  · intro j hj
    exact (h.2 (i+j) (by omega)).1

/-- No shell, product condition or common ratio is imposed here. -/
theorem orbit_cover_iff_growth : OrbitCover ↔ Growth := by
  constructor
  · intro ho k hk
    obtain ⟨m₀,he⟩ := orbit_cover_iff_sublinear.mp ho (8*k) (by omega)
    refine ⟨max (32*k) (4*m₀),?_⟩
    intro s hs u hu
    by_contra! hsmall
    obtain ⟨m,d,v,h1,h2,h3⟩ := localize hk (by omega) hu hsmall
    exact h2.not_gt (he m (by omega) d v h3)
  · intro hg
    apply orbit_cover_iff_exclusion.mpr
    intro K hK
    obtain ⟨s₀,he⟩ := hg (8*K) (by omega)
    refine ⟨4*K*s₀,?_⟩
    rintro m hm s b _ hk ⟨u,a,_,hu,ha,_⟩
    have hs : s₀ ≤ s := by
      by_contra! hh
      have := Nat.mul_lt_mul_of_pos_left hh (by omega : 0 < 4*K)
      omega
    have hd : Descent u s := by
      refine ⟨fun i hi => (hu i hi).2.2,?_⟩
      intro i hi
      obtain ⟨_,hl,ht⟩ := ha i hi
      rw [ht]
      exact ⟨dvd_mul_left _ _,Nat.mul_le_mul_right _ hl⟩
    have hlow := he s hs u hd
    have hhi := (hu 0 (Nat.zero_le _)).2.1
    rw [← pow_mul] at hhi
    have := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp (hlow.trans_lt hhi)
    nlinarith

#print axioms size
#print axioms decreasing
#print axioms localize
#print axioms orbit_cover_iff_growth
end OrbitChain.Global
