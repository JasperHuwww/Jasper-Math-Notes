import OrbitJumpProfile
import OrbitDurationGain

/- A flexible block estimate for the actual orbit product. -/
namespace OrbitChain.Spacing.ReturnCost.Duration
open OrbitChain.Spacing.ReturnCost.Flank.Plans

variable {m s t d b P A w W r R x y e i : ℕ}

def Forces (d t W : ℕ) : Prop :=
  ∀ {m s x y e : ℕ}, Up x y s e → t ≤ s → e < 2^W →
    2^m < x → y < (2^m)^2 → 2*d < m → ∃ v, Balance.Pure m d v

theorem block (d : ℕ) (hw : w ≤ 763) : Forces d (d+T w) (w+1) := by
  intro m s x y e h hs he hx hy hd
  obtain ⟨n,L,X,E,hr,_,he',_,hlen,hk⟩ := pack_range h
  have hh : Nat.log 2 (E 0 n) ≤ w := by
    rw [he']
    have := Nat.log_lt_of_lt_pow (by have := (basic h).1;omega : e ≠ 0) he
    omega
  have hm : ∃ k ≤ n, d ≤ L k := by
    by_cases hn : 0 < n
    · obtain ⟨k,hk₀,hb⟩ := all_but_one hr (hh.trans hw) hn
      unfold span at hb
      have := monoT hh hw
      rw [size_split L hn] at hlen
      exact ⟨k,by omega,by omega⟩
    · have hn' : n=0 := by omega
      refine ⟨0,Nat.zero_le _,?_⟩
      simp [hn',totals] at hlen
      omega
  obtain ⟨k,hkn,hkm⟩ := hm
  refine ⟨X k,hd,?_⟩
  intro j hj
  have hI := hk k hkn j (hj.trans hkm)
  exact ⟨hx.trans_le hI.1,hI.2.trans_lt hy,(hr.pure k hkn).2 j (hj.trans hkm)⟩

theorem previous (h : Plan d t W) : Forces d t W :=
  fun h' ht he hx hy hd => extract h h' ht he hx hy hd

theorem combine (h₁ : Forces d t W) (h₂ : Forces d r R) :
    Forces d (t+r) (W+R) := by
  intro m s x y e h hs he hx hy hd
  obtain ⟨z,f,g,hf,hg,hprod⟩ := split_at h (show t ≤ s by omega)
  have h1 := (basic hf).2.2.2.2.2.1
  have h2 := (basic hg).2.2.2.2.2.1
  by_cases hlt : f < 2^W
  · exact h₁ hf le_rfl hlt hx (by omega) hd
  apply h₂ hg (by omega) _ (by omega) hy hd
  by_contra! hge
  rw [← hprod,pow_add] at he
  exact he.not_ge (Nat.mul_le_mul (by omega) hge)

theorem multiple (h : Forces d t W) (q : ℕ) : Forces d (t*q) (W*q) := by
  induction q with
  | zero =>
    simp only [Nat.mul_zero]
    exact previous Plan.nil
  | succ q ih =>
    rw [Nat.mul_succ,Nat.mul_succ]
    exact combine ih h

theorem interval {u : ℕ → ℕ} (H : Forces d t W)
    (hm : 2 ≤ m) (hd : 2*d < m) (h : Path (2^m) s u) (hi : i+r ≤ s)
    (ht : t ≤ r) (hc : ∀ v, ¬ Balance.Pure m d v) :
    2^(r+W)*(u (i+r)-1) ≤ u i-1 := by
  obtain ⟨e,he⟩ := interval_up hm h hi
  have hw : 2^W ≤ e := by
    by_contra! hsmall
    obtain ⟨v,hv⟩ := H he ht hsmall (h.1 _ hi).1 (h.1 i (by omega)).2.1 hd
    exact hc v hv
  have hg := (basic he).2.2.2.2.2.2.2
  rw [pow_add,Nat.mul_right_comm]
  exact (Nat.mul_le_mul_left _ hw).trans hg

theorem exact_miss (H : Forces d t W) (hm : 2 ≤ m) (hd : d ≤ s) (ht : t ≤ s)
    (hP : P < Nat.gcd P A * 2^(s+W)) (h : Uncovered (2^m) (2^m) s b P A) :
    ∃ v A', Uncovered (2^m) (2^m) d v (2^d) A' := by
  obtain ⟨hpow,hs,ha,hend,hcard,_,hnest,_,hp,hb,hb',htop,hmiss⟩ := h
  obtain ⟨u,a,hu0,hub,hu,hw,_⟩ := chain_of_miss_at (by omega) hs ha hp hb hb' htop
    hend hcard (fun x hx y hy hxy => (hnest _ hx _ hy hxy).1) hmiss
  have path : Path (2^m) s u := by
    refine ⟨hu,?_⟩
    intro i hi
    rw [(hw i hi).2.2]
    exact dvd_mul_left _ _
  obtain ⟨e,he⟩ := interval_up hm path (by simp : 0+s ≤ s)
  rw [zero_add,hub] at he
  have hpb := ((Nat.le_mul_of_pos_left P (Nat.two_pow_pos s)).trans_lt hs).trans hb
  have heq := JumpProfile.exact_budget he ha hpb hu0
  have he' : e < 2^W := by
    rw [pow_add] at hP
    exact Nat.lt_of_mul_lt_mul_left (Nat.lt_of_mul_lt_mul_left (heq.trans_lt hP))
  have hms : 2*s < m := by
    apply (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
    rw [two_mul,pow_add]
    exact (Nat.mul_le_mul_left _ hpow).trans_lt hs
  obtain ⟨v,hv⟩ := H he ht he' hb (hu 0 (Nat.zero_le _)).2.1 (by omega)
  exact ⟨v,pure_exact hv⟩

theorem force764 (d q : ℕ) : Forces d ((d+185573)*q) (764*q) := by
  rw [← values.2.2]
  exact multiple (block d (le_refl 763)) q

theorem same_scale764 {q : ℕ} (hm : 2 ≤ m) (hq : 1 ≤ q) (ht : (d+185573)*q ≤ s)
    (hP : P < Nat.gcd P A * 2^(s+764*q)) (h : Uncovered (2^m) (2^m) s b P A) :
    ∃ v A', Uncovered (2^m) (2^m) d v (2^d) A' := by
  have := Nat.le_mul_of_pos_right (d+185573) hq
  exact exact_miss (force764 d q) hm (by omega) ht hP h

#print axioms block
#print axioms previous
#print axioms combine
#print axioms multiple
#print axioms interval
#print axioms exact_miss
#print axioms force764
#print axioms same_scale764

end OrbitChain.Spacing.ReturnCost.Duration
