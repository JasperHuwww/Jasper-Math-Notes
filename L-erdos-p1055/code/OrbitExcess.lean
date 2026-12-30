import OrbitSweepTable
import OrbitGrowth

/- A direct application to the original uncovered-orbit predicate.
   All proofs here use the kernel certificate, including the spacing input. -/
namespace OrbitChain.Spacing

variable {b y m s D A e K L : ℕ}

theorem almost_pure (h : Up b y s e) (hw : e < 2^145) :
    ∃ l v : ℕ, l ≤ s ∧ s ≤ l+62352 ∧ Balance.Ladder (v-1) l ∧
      2^l*v ≤ b*(2^s*e) := by
  obtain ⟨n,L,u,E,hr,_,he',_,hlen,hk⟩ := pack h
  have hh : Nat.log 2 (E 0 n) ≤ 144 := by
    rw [he']
    have := Nat.log_lt_of_lt_pow (by have := (basic h).1;omega : e ≠ 0) hw
    omega
  have hm : ∃ k ≤ n, s ≤ L k + 62352 := by
    by_cases hn : 0 < n
    · obtain ⟨k,hk₀,ht⟩ := all_but_one supply_144 hr hh hn
      have hb := budget hr hn le_rfl
      have hs := Nat.pow_le_pow_left hh 2
      rw [size_split L hn] at hlen
      exact ⟨k,by omega,by omega⟩
    · have hn' : n=0 := by omega
      refine ⟨0,Nat.zero_le _,?_⟩
      simp [hn',totals] at hlen
      omega
  obtain ⟨k,hkn,hkm⟩ := hm
  obtain ⟨hl,hu⟩ := hk _ hkn
  refine ⟨L k,u k,hl,hkm,(hr.pure k hkn).2,(Nat.mul_le_mul_left _ hu).trans ?_⟩
  rw [← Nat.mul_assoc,Nat.mul_left_comm,← pow_add,Nat.add_sub_of_le hl,Nat.mul_assoc]

theorem miss_ladder (hm : 2 ≤ m) (hD : D < 2^(s+145))
    (h : Uncovered (2^m) (2^m) s b D A) :
    ∃ l n : ℕ, l ≤ s ∧ s ≤ l+62352 ∧ Balance.Ladder n l ∧ 2^l*n < 2^(2*m+1) := by
  obtain ⟨_,hs,ha,hend,hcard,_,hnest,_,hp,hb,hb',ht,hmiss⟩ := h
  obtain ⟨u,a,hu0,hub,hu,hw,_⟩ := chain_of_miss_at (by omega) hs ha hp hb hb' ht
    hend hcard (fun x hx y hy hxy => (hnest _ hx _ hy hxy).1) hmiss
  have hd : Global.Descent u s := by
    refine ⟨fun i hi => (hu i hi).2.2,?_⟩
    intro i hi
    obtain ⟨_,h1,h2⟩ := hw i hi
    rw [h2]
    exact ⟨dvd_mul_left _ _,Nat.mul_le_mul_right _ h1⟩
  have h4 := Nat.pow_le_pow_right (by decide : 0 < 2) hm
  obtain ⟨e,he⟩ := to_up hd (fun i hi => by have := (hu i hi).1;omega)
  rw [hub] at he
  have hlim : 2^s*e ≤ D := by
    have hu' : u 0 ≤ D*b := hu0.le.trans ((Nat.div_le_self _ _).trans (Nat.sub_le _ _))
    have h1 := (basic he).2.2.2.2.2.2.2
    rw [Nat.mul_right_comm] at h1
    have h2 := Nat.le_mul_of_pos_left D (Nat.two_pow_pos s)
    by_contra! hlt
    have ht' := Nat.mul_le_mul_right (b-1) hlt
    rw [Nat.mul_sub,Nat.mul_one,Nat.succ_mul,Nat.mul_sub,Nat.mul_one] at ht'
    rw [Nat.mul_sub,Nat.mul_one] at h1
    omega
  have he' : e < 2^145 := by
    rw [pow_add] at hD
    exact Nat.lt_of_mul_lt_mul_left (hlim.trans_lt hD)
  obtain ⟨l,v,hl,hls,hv,hlv⟩ := almost_pure he he'
  refine ⟨l,v-1,hl,hls,hv,?_⟩
  have h1 := hlv.trans (Nat.mul_le_mul_left b hlim)
  rw [Nat.mul_comm b] at h1
  have h2 : (2:ℕ)^m ≤ (2^m)^2 := Nat.le_self_pow (by decide) _
  apply lt_of_le_of_lt ((Nat.mul_le_mul_left (2^l) (Nat.sub_le v 1)).trans h1)
  rw [pow_succ,Nat.mul_comm 2 m,pow_mul]
  omega

/-- The node restricted to at most 144 extra binary logarithm units in D. -/
def BoundedCover : Prop :=
  ∀ K : ℕ, 1 ≤ K → ∃ N : ℕ, ∀ m ≥ N, ∀ s b D A : ℕ, 2 ≤ s →
    m ≤ 4*K*s → D < 2^(s+145) → ¬ Uncovered (2^m) (2^m) s b D A

theorem bounded_of_growth (hk : 1 ≤ K)
    (hg : Balance.Growth (4*K) (4*K*62352+1)) :
    ∃ N : ℕ, ∀ m ≥ N, ∀ s b D A : ℕ, 2 ≤ s → m ≤ 4*K*s → D < 2^(s+145) →
      ¬ Uncovered (2^m) (2^m) s b D A := by
  obtain ⟨N,hN⟩ := hg
  refine ⟨4*K*(N+62352)+2,?_⟩
  intro m hm s b D A _ hms hD h
  obtain ⟨l,n,_,hl,hp,hn⟩ := miss_ladder (by omega) hD h
  have hh := hms.trans (Nat.mul_le_mul_left (4*K) hl)
  have hl' : N ≤ l := by
    by_contra! hlt
    have := Nat.mul_le_mul_left (4*K) (by omega : l+62352 ≤ N+62352)
    omega
  have h1 := Nat.mul_le_mul_left (2^l) (hN l hl' n hp)
  rw [← pow_add] at h1
  have ht := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp (h1.trans_lt hn)
  have he := congrArg (· * l) (show 2*(4*K)-1+1=2*(4*K) by omega)
  nlinarith

theorem pure_exact (h : Balance.Pure m s b) :
    ∃ A, Uncovered (2^m) (2^m) s b (2^s) A := by
  let v (i : ℕ) := 1+2^(s-i)*(b-1)
  have hv (i : ℕ) (hi : i ≤ s) : 2^m < v i ∧ v i < (2^m)^2 ∧ (v i).Prime :=
    h.2 _ (Nat.sub_le _ _)
  have he : v s = b := by
    have hh := (h.2 0 (Nat.zero_le _)).1
    have := Nat.two_pow_pos m
    simp only [v,Nat.sub_self,pow_zero,one_mul] at *
    omega
  have hb := hv s le_rfl
  rw [he] at hb
  have ha (j : ℕ) (hj : j < s) : 2 ∣ 2 ∧ 2 ≤ 2 ∧ v j + 1 = 2*v (j+1) := by
    refine ⟨dvd_refl 2,le_rfl,?_⟩
    unfold v
    rw [show s-j=s-(j+1)+1 by omega,pow_succ',Nat.mul_assoc]
    omega
  have hD : (∏ _j ∈ Finset.range s, (2:ℕ)) = 2^s := by simp
  have hlim : 2^s * (∏ _j ∈ Finset.range s, (2:ℕ)) < 2^m := by
    rw [hD,← pow_add]
    exact Nat.pow_lt_pow_right (by decide) (by have := h.1;omega)
  have hcop (i : ℕ) (hi : i ≤ s) : (v i).Coprime (∏ _j ∈ Finset.range s, (2:ℕ)) := by
    apply (hv i hi).2.2.coprime_iff_not_dvd.mpr
    rw [hD]
    have hl := Nat.pow_le_pow_right (by decide : 0 < 2) (by have := h.1;omega : s ≤ m)
    exact fun hd => ((hv i hi).1).not_ge ((Nat.le_of_dvd (Nat.two_pow_pos _) hd).trans hl)
  have hr (i : ℕ) (hi : i ≤ s) := rough_of_prime (hv i hi).1 (hv i hi).2.2
  have ht := (exact_of_rough v v (fun _ => 2) he hb.2.2 hb.1 (hv 0 (Nat.zero_le _)).2.1
    ha hlim hcop hr (fun i hi => (ha i hi).2.2) hr).2
  rw [hD] at ht
  exact ⟨_,ht⟩

theorem bounded_iff_pure : BoundedCover ↔
    ∀ k : ℕ, 4 ≤ k → ∀ C : ℕ, Balance.Growth k C := by
  constructor
  · intro hb k hk C
    apply (Balance.noPure_iff_growth hk).mp
    obtain ⟨N,hn⟩ := hb (k+C) (by omega)
    refine ⟨max N (k+C+1),?_⟩
    intro m hm l y hl h
    have h2 : 2 ≤ l := by
      by_contra! hh
      have := Nat.mul_le_mul_left k (show l ≤ 1 by omega)
      omega
    have he : m ≤ 4*(k+C)*l := by
      have := Nat.le_mul_of_pos_right C (show 0 < l by omega)
      nlinarith
    obtain ⟨A,hA⟩ := pure_exact h
    exact hn m (by omega) l y _ A h2 he (Nat.pow_lt_pow_right (by decide) (by omega)) hA
  · intro hg K hk
    exact bounded_of_growth hk (hg _ (by omega) _)

theorem reduced {M : ℕ} (h : Chain M s b) :
    ∃ D A, 2^s ∣ D ∧ Nat.gcd D A = 1 ∧ Uncovered M M s b D A := by
  obtain ⟨u,a,hub,hu,ha,hbudget⟩ := h
  have hb := hu s le_rfl
  rw [hub] at hb
  have hr (i : ℕ) (hi : i ≤ s) := rough_of_prime (hu i hi).1 (hu i hi).2.2
  have hp : 0 < ∏ j ∈ Finset.range s, a j :=
    Finset.prod_pos fun j hj => lt_of_lt_of_le (by decide : 0 < 2) (ha j (Finset.mem_range.mp hj)).2.1
  have hg (i : ℕ) (hi : i ≤ s) : (u i).Coprime (∏ j ∈ Finset.range s, a j) := by
    apply (hu i hi).2.2.coprime_iff_not_dvd.mpr
    intro hd
    exact (hu i hi).1.not_ge ((Nat.le_of_dvd hp hd).trans
      ((Nat.le_mul_of_pos_left _ (Nat.two_pow_pos s)).trans hbudget.le))
  have hd : 2^s ∣ (∏ j ∈ Finset.range s, a j) := by
    have hh (i : ℕ) (hi : i ≤ s) : 2^i ∣ (∏ j ∈ Finset.range i, a j) := by
      induction i with
      | zero => simp
      | succ i ih =>
        rw [Finset.prod_range_succ,pow_succ]
        exact Nat.mul_dvd_mul (ih (by omega)) (ha i hi).1
    exact hh s le_rfl
  exact ⟨_,_,hd,exact_of_rough u u a hub hb.2.2 hb.1 (hu 0 (Nat.zero_le _)).2.1
    ha hbudget hg hr (fun i hi => (ha i hi).2.2) hr⟩

def LargeExcess : Prop :=
  ∀ K : ℕ, 1 ≤ K → ∃ N : ℕ, ∀ m ≥ N, ∀ s b D A : ℕ, 2 ≤ s →
    m ≤ 4*K*s → 2*s+145 < m → 2^s ∣ D → Nat.gcd D A = 1 → 2^(s+145) ≤ D →
      ¬ Uncovered (2^m) (2^m) s b D A

theorem cover_iff_two : OrbitCover ↔
    (∀ k : ℕ, 4 ≤ k → ∀ C : ℕ, Balance.Growth k C) ∧ LargeExcess := by
  rw [← bounded_iff_pure,orbit_cover_iff_exclusion]
  constructor
  · intro h
    constructor
    · intro K hk
      obtain ⟨N,hN⟩ := h K hk
      exact ⟨N,fun m hm s b D A hs hms _ hh =>
        hN m hm s b hs hms ((miss_iff_chain).mp ⟨D,A,hh⟩)⟩
    · intro K hk
      obtain ⟨N,hN⟩ := h K hk
      exact ⟨N,fun m hm s b D A hs hms _ _ _ _ hh =>
        hN m hm s b hs hms ((miss_iff_chain).mp ⟨D,A,hh⟩)⟩
  · rintro ⟨h1,h2⟩ K hk
    obtain ⟨N,hN⟩ := h1 K hk
    obtain ⟨M,hM⟩ := h2 K hk
    refine ⟨max N M,?_⟩
    intro m hm s b hs hms h
    obtain ⟨D,A,hdiv,hcop,hh⟩ := reduced h
    rcases lt_or_ge D (2^(s+145)) with hd|hd
    · exact hN m (by omega) s b D A hs hms hd hh
    · have hsize := (Nat.mul_le_mul_left (2^s) hd).trans_lt hh.2.1
      rw [← pow_add] at hsize
      have := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp hsize
      exact hM m (by omega) s b D A hs hms (by omega) hdiv hcop hd hh

#print axioms almost_pure
#print axioms miss_ladder
#print axioms bounded_of_growth
#print axioms pure_exact
#print axioms bounded_iff_pure
#print axioms reduced
#print axioms cover_iff_two

end OrbitChain.Spacing
