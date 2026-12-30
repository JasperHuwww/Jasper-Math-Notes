import OrbitExcess
import OrbitFlankRules

/- Budget a path in disjoint intervals of independently chosen lengths.
   All costs are in bits above the mandatory factor two per edge. -/
namespace OrbitChain.Spacing.ReturnCost.Flank.Plans

variable {b x y z d s m w e f q W D A : ℕ}

theorem split_at (h : Up x y s e) (hds : d ≤ s) :
    ∃ z f g, Up x z d f ∧ Up z y (s-d) g ∧ f*g=e := by
  induction d generalizing x y s e with
  | zero =>
    exact ⟨x,1,e,.nil (basic h).2.1 (basic h).2.2.1,h,one_mul _⟩
  | succ d ih =>
    cases h with
    | nil => omega
    | @cons a v y n j u ha hp hj hv tail =>
      obtain ⟨z,f,g,hf,hg,hprod⟩ := ih tail (by omega)
      exact ⟨z,j*f,g,.cons ha hp hj hv hf,by simpa using hg,by rw [Nat.mul_assoc,hprod]⟩


/-- Track the whole interval of each pure run, including both endpoints. -/
theorem pack_range (h : Up x y s e) :
    ∃ (n : ℕ) (L u : ℕ → ℕ) (E : ℕ → ℕ → ℕ), Runs n L u E ∧
      E 0 0 = 1 ∧ E 0 n = e ∧ u 0 = x ∧ s = n + totals L n ∧
      ∀ k ≤ n, ∀ j ≤ L k, x ≤ 1+2^j*(u k-1) ∧ 1+2^j*(u k-1) ≤ y := by
  induction h with
  | @nil t hx hp =>
    refine ⟨0,fun _ => 0,fun _ => t,fun _ _ => 1,⟨?_,by simp,by simp⟩,
      rfl,rfl,rfl,by simp [totals],?_⟩
    · intro i hi
      refine ⟨hx,?_⟩
      intro j hj
      simpa [show j=0 by omega,show 1+(t-1)=t by omega] using hp
    · intro k hk j hj
      change j ≤ 0 at hj
      simp [show j=0 by omega,show 1+(t-1)=t by omega]
  | @cons x y z s d e hx hp hd he hrest ih =>
    obtain ⟨n,L,u,E,hr,h0,he',hu,hs,hk⟩ := ih
    have hxy : x ≤ y := by have := Nat.mul_le_mul_right x (show 2 ≤ 2*d by omega);omega
    have hxz : x ≤ z := by have := (basic hrest).2.2.2.2.2.1;omega
    have hold (i : ℕ) (hi : i ≤ n) (j : ℕ) (hj : j ≤ L i) :
        x ≤ 1+2^j*(u i-1) ∧ 1+2^j*(u i-1) ≤ z :=
      ⟨hxy.trans (hk i hi j hj).1,(hk i hi j hj).2⟩
    rcases hd.eq_or_lt with rfl|hd'
    · refine ⟨n,_,_,E,head_run hr hx hp (by omega),h0,by simpa, rfl,?_,?_⟩
      · unfold totals at *
        rw [Finset.sum_range_succ'] at hs ⊢
        simp only [front]
        omega
      · intro i hi j hj
        cases i with
        | succ i => exact hold _ hi j hj
        | zero =>
          change j ≤ L 0+1 at hj
          simp only [front]
          cases j with
          | zero => simp [show 1+(x-1)=x by omega,hxz]
          | succ j =>
            rw [pow_succ,Nat.mul_assoc,show 2*(x-1)=u 0-1 by omega]
            exact hold 0 (Nat.zero_le _) j (by omega)
    · refine ⟨n+1,_,_,_,new_run hr hx hp (by omega) hd' h0,rfl,by simp [extend,he'],rfl,?_,?_⟩
      · unfold totals at *
        rw [Finset.sum_range_succ']
        simp only [front]
        omega
      · intro i hi j hj
        cases i with
        | zero =>
          change j ≤ 0 at hj
          simp [front,show j=0 by omega,show 1+(x-1)=x by omega,hxz]
        | succ i => exact hold i (by omega) j hj

def loss (w : ℕ) := w + T w

theorem segment (h : Up x y s e) (hw : w ≤ 647) (he : e < 2^(w+1))
    (hs : d+loss w ≤ s)
    (hx : 2^m < x) (hy : y < (2^m)^2) (hd : 2*d < m) : ∃ v, Balance.Pure m d v := by
  obtain ⟨n,L,u,E,hr,_,he',_,hlen,hk⟩ := pack_range h
  have hh : Nat.log 2 (E 0 n) ≤ w := by
    rw [he']
    have := Nat.log_lt_of_lt_pow (by have := (basic h).1;omega : e ≠ 0) he
    omega
  have hm : ∃ k ≤ n, d ≤ L k := by
    unfold loss at hs
    by_cases hn : 0 < n
    · obtain ⟨k,hk₀,ht⟩ := all_but_one hr (hh.trans hw) hn
      have hb := budget hr hn le_rfl
      have ht' := monoT hh hw
      rw [size_split L hn] at hlen
      exact ⟨k,by omega,by omega⟩
    · have hn' : n=0 := by omega
      refine ⟨0,Nat.zero_le _,?_⟩
      simp [hn',totals] at hlen
      omega
  obtain ⟨k,hkn,hkm⟩ := hm
  refine ⟨u k,hd,?_⟩
  intro j hj
  have hh := hk k hkn j (hj.trans hkm)
  exact ⟨hx.trans_le hh.1,hh.2.trans_lt hy,(hr.pure k hkn).2 j (hj.trans hkm)⟩

/-- Plan d s w budgets s edges to force at least w excess bits in
    the absence of a ladder of length d. -/
inductive Plan (d : ℕ) : ℕ → ℕ → Prop where
  | nil : Plan d 0 0
  | cons {s W w : ℕ} (hw : w ≤ 647) (rest : Plan d s W) :
      Plan d (d+loss w+s) (w+1+W)

theorem extract {t : ℕ} (P : Plan d t W) (h : Up x y s e)
    (ht : t ≤ s) (he : e < 2^W)
    (hx : 2^m < x) (hy : y < (2^m)^2) (hd : 2*d < m) : ∃ v, Balance.Pure m d v := by
  induction P generalizing x y s e with
  | nil => simp only [pow_zero] at he; have := (basic h).1; omega
  | @cons a u w hw rest ih =>
    obtain ⟨z,f,g,hf,hg,hprod⟩ := split_at h (show d+loss w ≤ s by omega)
    have h1 := (basic hf).2.2.2.2.2.1
    have h2 := (basic hg).2.2.2.2.2.1
    by_cases hlt : f < 2^(w+1)
    · exact segment hf hw hlt le_rfl hx (by omega) hd
    have hg' : g < 2^u := by
      by_contra! hge
      rw [← hprod,pow_add] at he
      exact he.not_ge (Nat.mul_le_mul (by omega) hge)
    exact ih hg (by omega) hg' (by omega) hy

theorem repeat_plan (d q : ℕ) (hw : w ≤ 647) :
    Plan d ((d+loss w)*q) ((w+1)*q) := by
  induction q with
  | zero => simp only [Nat.mul_zero]; exact .nil
  | succ q ih =>
    rw [Nat.mul_succ,Nat.add_comm, Nat.mul_succ,Nat.add_comm _ (w+1)]
    exact .cons hw ih

theorem miss {t : ℕ} (hm : 2 ≤ m) (P : Plan d t W) (ht : t ≤ s)
    (hD : D < 2^(s+W)) (h : Uncovered (2^m) (2^m) s b D A) :
    ∃ v, Balance.Pure m d v := by
  obtain ⟨hpow,hs,ha,hend,hcard,_,hnest,_,hp,hb,hb',htop,hmiss⟩ := h
  obtain ⟨u,a,hu0,hub,hu,hw,_⟩ := chain_of_miss_at (by omega) hs ha hp hb hb' htop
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
  have he' : e < 2^W := by
    rw [pow_add] at hD
    exact Nat.lt_of_mul_lt_mul_left (hlim.trans_lt hD)
  have hs2 : 2*s < m := by
    apply (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
    rw [two_mul,pow_add]
    exact (Nat.mul_le_mul_left _ hpow).trans_lt hs
  have hd : d ≤ s := by
    cases P with
    | nil => simp at he'; have := (basic he).1;omega
    | cons => omega
  exact extract P he ht he' hb (hu 0 (Nat.zero_le _)).2.1 (by omega)

theorem same_scale {t : ℕ} (hm : 2 ≤ m) (P : Plan d t W) (ht : t ≤ s)
    (hD : D < 2^(s+W)) (h : Uncovered (2^m) (2^m) s b D A) :
    ∃ v A', Uncovered (2^m) (2^m) d v (2^d) A' := by
  obtain ⟨v,hv⟩ := miss hm P ht hD h
  exact ⟨v,pure_exact hv⟩

/-- The extra exponent q can be chosen arbitrarily, independently of m. -/
def Escape : Prop :=
  ∀ K : ℕ, 1 ≤ K → ∀ q : ℕ, ∃ m₀ : ℕ, ∀ m ≥ m₀, ∀ s b D A : ℕ, 2 ≤ s →
    m ≤ 4*K*s → Uncovered (2^m) (2^m) s b D A → 2^(s+q) ≤ D

theorem escape_iff : Escape ↔ ∀ k : ℕ, 4 ≤ k → ∀ C : ℕ, Balance.Growth k C := by
  constructor
  · intro h
    apply Spacing.bounded_iff_pure.mp
    intro K hk
    obtain ⟨N,hN⟩ := h K hk 145
    exact ⟨N,fun m hm s b D A hs hms hD h => hD.not_ge (hN m hm s b D A hs hms h)⟩
  · intro hg K hk q
    let Q := q+1
    let k := 4*K*Q
    have hQ : 1 ≤ Q := by unfold Q;omega
    have hk' : 4 ≤ k := by unfold k; nlinarith
    obtain ⟨N,hN⟩ := hg k hk' (k+1)
    refine ⟨k*(N+1)+2,?_⟩
    intro m hm s b D A hs hms h
    by_contra! hsmall
    let d := s/Q
    have hds : d*Q ≤ s := Nat.div_mul_le_self s Q
    have htop : m ≤ k*(d+1) := by
      have hlt : s < (d+1)*Q := (Nat.div_lt_iff_lt_mul hQ).mp (by unfold d;omega)
      unfold k
      nlinarith
    have hdn : N ≤ d := by
      by_contra! hlt
      have := Nat.mul_le_mul_left k (by omega : d+1 ≤ N+1)
      omega
    have P := repeat_plan d Q (show 0 ≤ 647 by decide)
    have h0 : loss 0 = 0 := by decide +kernel
    rw [h0,Nat.add_zero,zero_add,one_mul] at P
    obtain ⟨v,hv⟩ := miss (by omega : 2 ≤ m) P hds
      (hsmall.trans_le (Nat.pow_le_pow_right (by decide) (by unfold Q;omega))) h
    obtain ⟨hp,hn⟩ := Balance.pure_small hk' (htop.trans (by nlinarith : k*(d+1) ≤ k*d+(k+1))) hv
    exact hn.not_ge (hN d hdn (v-1) hp)

/-- Excluding pure misses at exactly the same scale suffices. -/
def Ceiling (m d : ℕ) : Prop :=
  ∀ v A, ¬ Uncovered (2^m) (2^m) d v (2^d) A

theorem charge {t : ℕ} (hm : 2 ≤ m) (P : Plan d t W) (ht : t ≤ s)
    (hc : Ceiling m d) (h : Uncovered (2^m) (2^m) s b D A) : 2^(s+W) ≤ D := by
  by_contra! hD
  obtain ⟨v,A',hv⟩ := same_scale hm P ht hD h
  exact hc v A' hv

theorem repeated (hm : 2 ≤ m) (hw : w ≤ 647) (hc : Ceiling m d)
    (h : Uncovered (2^m) (2^m) s b D A) :
    2^(s+(w+1)*(s/(d+loss w))) ≤ D :=
  charge hm (repeat_plan d _ hw) (Nat.mul_div_le s _) hc h

theorem loss_values : loss 0 = 0 ∧ loss 15 = 62 ∧ loss 255 = 30241 ∧
    loss 344 = 51876 ∧ loss 599 = 176961 ∧ loss 647 = 186357 := by decide +kernel

theorem block648 (hm : 2 ≤ m) (hq : (d+186357)*q ≤ s)
    (hD : D < 2^(s+648*q)) (h : Uncovered (2^m) (2^m) s b D A) :
    ∃ v A', Uncovered (2^m) (2^m) d v (2^d) A' := by
  have P := repeat_plan d q (show 647 ≤ 647 by decide)
  rw [loss_values.2.2.2.2.2] at P
  exact same_scale hm P hq hD h

theorem block16 (hm : 2 ≤ m) (hq : (d+62)*q ≤ s)
    (hD : D < 2^(s+16*q)) (h : Uncovered (2^m) (2^m) s b D A) :
    ∃ v A', Uncovered (2^m) (2^m) d v (2^d) A' := by
  have P := repeat_plan d q (show 15 ≤ 647 by decide)
  rw [loss_values.2.1] at P
  exact same_scale hm P hq hD h

theorem step_bound (hm : 2 ≤ m) (hc : Ceiling m d)
    (h : Uncovered (2^m) (2^m) s b D A) : 2^(s+s/d) ≤ D := by
  simpa only [loss_values.1,Nat.add_zero,zero_add,one_mul] using
    repeated hm (show 0 ≤ 647 by decide) hc h

#print axioms split_at
#print axioms pack_range
#print axioms segment
#print axioms extract
#print axioms repeat_plan
#print axioms miss
#print axioms same_scale
#print axioms escape_iff
#print axioms charge
#print axioms repeated
#print axioms loss_values
#print axioms block648
#print axioms block16
#print axioms step_bound

end OrbitChain.Spacing.ReturnCost.Flank.Plans
