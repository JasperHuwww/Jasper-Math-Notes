import OrbitMeetCost

namespace OrbitChain.Spacing.ReturnCost.Meet
open OrbitChain.Contact

variable {i j k n : ℕ} {L X : ℕ → ℕ} {E : ℕ → ℕ → ℕ}

theorem restrict (h : Marked n L X E) (hb : 29 < X 1) (hij : i < j) (hj : j ≤ n)
    (hw : Nat.log 2 (E i j) ≤ 599) (ht : inner L i j ≤ I (Nat.log 2 (E i j))) :
    min (L i) (L j) ≤ H (Nat.log 2 (E i j)) := by
  have left : X i = 1 ∨ Pure (L i) (X i) := by
    by_cases hi : i=0
    · exact Or.inl (hi.symm ▸ h.first)
    exact Or.inr (h.pure i (by omega) (by omega))
  refine bound_pair left (h.pure j (by omega) hj) (by omega) (marked_budget h hij hj)
    hw (Nat.lt_pow_succ_log_self (by decide) _) (marked_connect h hij hj) ?_ ht
  intro hlt
  let w := Nat.log 2 (E i j)
  change min _ _ ≤ H w
  have hw : w < 16 := hlt
  by_cases h12 : 12 ≤ w
  · have hh := (mono h12 (by omega : w ≤ 599)).2
    have hh' : H 12 = 26 := by decide +kernel
    have he := (Nat.lt_pow_succ_log_self (by decide : 1 < 2) (E i j)).trans_le
      (Nat.pow_le_pow_right (by decide) (by change w+1 ≤ 16;omega))
    by_contra! hbad
    have := mark29 h hb hij hj (by omega)
    omega
  have hm : H w = ReturnCost.H w ∧ I w = ReturnCost.I w := by
    interval_cases w <;> decide +kernel
  rw [hm.1]
  apply Wide.restrict h (by omega) hij hj (by change w ≤ 344;omega)
  change inner L i j ≤ ReturnCost.I w
  rwa [← hm.2]

theorem narrow (h : Marked n L X E) (hb : 29 < X 1)
    (hw : Nat.log 2 (E 0 n) ≤ 599) : Rules n L (fun i j => Nat.log 2 (E i j)) := by
  constructor
  · intro i j hij hj;exact (marked_subcost h hij hj).trans hw
  · intro i j hij hj;exact le_trans (by omega) (marked_budget h hij hj)
  · exact fun _ _ _ => Wide.splitCost h
  · exact fun _ _ hij hj => restrict h hb hij hj ((marked_subcost h hij hj).trans hw)

variable {v y s e : ℕ}

theorem shortMarked (h : Up v y s e) (hv : 29 < v)
    (hw : Nat.log 2 ((v+1)/2*e) ≤ 382) : s+1 ≤ 64936 := by
  obtain ⟨n,L,x,E,hr,h0,he',hx,hlen,hk⟩ := pack h
  have h2 := (basic h).2.2.1.eq_two_or_odd
  let a := (v+1)/2
  have ha : 2 ≤ a := by unfold a;omega
  have hx0 : x 0 = 2*a-1 := by unfold a;omega
  have hm := mark hr ha hx0 h0 s
  have hc : Nat.log 2 (extend a E 0 (n+1)) ≤ 382 := by
    simpa [extend,he',a] using hw
  have hb : 29 < front 1 x 1 := by change 29 < x 0;omega
  have ht := marked_budget hm (Nat.zero_lt_succ n) le_rfl
  have hm' (i : ℕ) (_ : 0 ≤ i) (hi : i ≤ n+1) : front s L i ≤ s := by
    cases i with
    | zero => exact le_rfl
    | succ i => exact (hk i (by omega)).1
  have hh := except_one (narrow hm hb (hc.trans (by decide))) (Nat.zero_lt_succ n) le_rfl hm'
  rw [← size_split _ (Nat.zero_lt_succ n)] at hh
  have he : totals (front s L) (n+1) = totals L n + s := by
    unfold totals
    rw [Finset.sum_range_succ']
    rfl
  change totals (front s L) (n+1) ≤ s + T (Nat.log 2 (extend a E 0 (n+1))) at hh
  change n+1-0 ≤ Nat.log 2 (extend a E 0 (n+1)) at ht
  rw [he] at hh
  have := monoT hc (by decide)
  have hT : T 382 = 64554 := by decide +kernel
  omega

set_option exponentiation.threshold 65536 in
theorem longMarked (h : Up v y s e) (hv : 29 < v)
    (hw : Nat.log 2 ((v+1)/2*e) ≤ 599) : s+1 ≤ 2^65407 := by
  obtain ⟨n,L,x,E,hr,h0,he',hx,hlen,hk⟩ := pack h
  have h2 := (basic h).2.2.1.eq_two_or_odd
  let a := (v+1)/2
  have ha : 2 ≤ a := by unfold a;omega
  have hx0 : x 0 = 2*a-1 := by unfold a;omega
  have hm := mark hr ha hx0 h0 s
  have hc : Nat.log 2 (extend a E 0 (n+1)) ≤ 599 := by
    simpa [extend,he',a] using hw
  have hb : 29 < front 1 x 1 := by change 29 < x 0;omega
  have ht := marked_budget hm (Nat.zero_lt_succ n) le_rfl
  have hn : n+1 ≤ 599 := (Nat.sub_zero _).symm.le.trans (ht.trans hc)
  obtain ⟨k,hkn,hmax⟩ := Finset.exists_max_image (Finset.Iic n) L
    ⟨n,Finset.mem_Iic.mpr le_rfl⟩
  have hk' := Finset.mem_Iic.mp hkn
  have hk1 : k+1 ≤ n+1 := by omega
  have hw' := (marked_subcost hm (Nat.zero_lt_succ k) hk1).trans hc
  have hin := bounded (narrow hm hb hc) (Nat.zero_lt_succ k) hk1 (by
    rintro (_|t) ht ht'
    · omega
    change L t ≤ min s (L k)
    exact le_min (hk t (by omega)).1 (hmax t (Finset.mem_Iic.mpr (by omega))))
  have hlen' : k+1-0 + inner (front s L) 0 (k+1) ≤ 599+64197 := by
    have hu := hin.1.trans (mono hw' le_rfl).1
    rw [show I 599 = 64197 by decide +kernel] at hu
    change inner (front s L) 0 (k+1) ≤ 64197 at hu
    omega
  change Nat.log 2 (extend a E 0 (k+1)) ≤ 599 at hw'
  have hprod : extend a E 0 (k+1) < 2^600 :=
    (Nat.lt_pow_succ_log_self (by decide : 1 < 2) _).trans_le
      (Nat.pow_le_pow_right (by decide) (by omega))
  have hpath := marked_connect hm (Nat.zero_lt_succ k) hk1
  simp only [front,Nat.sub_self,mul_zero,add_zero] at hpath
  obtain ⟨_,_,u,_,hlt,_,hu⟩ := affine le_rfl hpath
  rw [Nat.sub_self,mul_zero,zero_add] at hu
  have hfer := fermat (hr.pure k hk')
  have hub : L k + 1 ≤ 2^65396 := by
    have hpow := Nat.pow_le_pow_right (by decide : 0<2) hlen'
    have hlim := hlt.trans_le (Nat.mul_le_mul hpow hprod.le)
    rw [← pow_add] at hlim
    omega
  have hd : totals L n ≤ (n+1)*L k := by
    unfold totals
    calc
      _ ≤ ∑ _ ∈ Finset.range (n+1), L k :=
        Finset.sum_le_sum (fun t h => hmax t (Finset.mem_Iic.mpr (by have := Finset.mem_range.mp h;omega)))
      _ = _ := by simp
  calc
    _ ≤ (n+1)*(L k+1) := by rw [Nat.mul_add,Nat.mul_one];omega
    _ ≤ 2^11 * 2^65396 := Nat.mul_le_mul (by omega) hub
    _ = _ := by rw [← pow_add]

#print axioms restrict
#print axioms narrow
#print axioms shortMarked
#print axioms longMarked

end OrbitChain.Spacing.ReturnCost.Meet
