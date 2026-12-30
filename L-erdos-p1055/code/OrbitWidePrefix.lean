import OrbitWideMark

namespace OrbitChain.Spacing.ReturnCost.Wide
variable {i j k n : ℕ} {L X : ℕ → ℕ} {E : ℕ → ℕ → ℕ}

theorem splitCost (h : Marked n L X E) (hik : i < k) (hkj : k < j) (hj : j ≤ n) :
    Nat.log 2 (E i k) + Nat.log 2 (E k j) ≤ Nat.log 2 (E i j) := by
  have h1 := (affine (by omega) (marked_connect h hik (by omega))).2.1
  have h2 := (affine (by omega) (marked_connect h hkj hj)).2.1
  rw [h.mult i k j hik hkj hj]
  exact Tree.log_prod (by omega) (by omega)

/-- For a weight above the graph threshold one may still bound the
    inner sum. A return bound for the whole interval is not required. -/
theorem wide (h : Marked n L X E) (hb : 19 < X 1)
    (hij : i < j) (hj : j ≤ n) (hw : Nat.log 2 (E i j) ≤ 591)
    (hmax : ∀ k, i < k → k < j → L k ≤ min (L i) (L j)) :
    inner L i j ≤ J (Nat.log 2 (E i j)) := by
  induction d : j-i using Nat.strong_induction_on generalizing i j with
  | ind d ih =>
    by_cases hi : i+1 < j
    · obtain ⟨k,hik,hkj,hm⟩ := pivot L hi
      have he := hmax k hik hkj
      have hc := splitCost h hik hkj hj
      have h1 := ih (k-i) (by omega) hik (hkj.le.trans hj) (by omega)
        (fun t ht ht' => by have := hm t ht (by omega);omega) rfl
      have h2 := ih (j-k) (by omega) hkj hj (by omega)
        (fun t ht ht' => by have := hm t (by omega) ht';omega) rfl
      have h3 : L k ≤ H (min (Nat.log 2 (E i k)) (Nat.log 2 (E k j))) := by
        rcases le_total (Nat.log 2 (E i k)) (Nat.log 2 (E k j)) with hle|hle
        · have ha : Nat.log 2 (E i k) ≤ 344 := by omega
          rw [min_eq_left hle]
          rw [small ha] at h1
          have := restrict h hb hik (by omega) ha h1
          omega
        · have ha : Nat.log 2 (E k j) ≤ 344 := by omega
          rw [min_eq_right hle]
          rw [small ha] at h2
          have := restrict h hb hkj hj ha h2
          omega
      have := joinJ hc hw
      rw [split L hik hkj]
      omega
    · have he : Finset.Ioo i j = ∅ := by ext t; simp; omega
      simp [inner,he]

theorem narrow (h : Marked n L X E) (hb : 19 < X 1)
    (hw : Nat.log 2 (E 0 n) ≤ 344) : ReturnCost.Rules n L (fun i j => Nat.log 2 (E i j)) := by
  constructor
  · intro i j hij hj;exact (marked_subcost h hij hj).trans hw
  · intro i j hij hj;exact le_trans (by omega) (marked_budget h hij hj)
  · exact fun _ _ _ => splitCost h
  · exact fun _ _ hij hj => restrict h hb hij hj ((marked_subcost h hij hj).trans hw)

variable {v y s e : ℕ}

theorem shortMarked (h : Up v y s e) (hv : 19 < v)
    (hw : Nat.log 2 ((v+1)/2*e) ≤ 344) : s+1 ≤ 63232 := by
  obtain ⟨n,L,x,E,hr,h0,he',hx,hlen,hk⟩ := pack h
  have h2 := (basic h).2.2.1.eq_two_or_odd
  let a := (v+1)/2
  have ha : 2 ≤ a := by unfold a;omega
  have hx0 : x 0 = 2*a-1 := by unfold a;omega
  have hm := mark hr ha hx0 h0 s
  have hc : Nat.log 2 (extend a E 0 (n+1)) ≤ 344 := by
    simpa [extend,he',a] using hw
  have hb : 19 < front 1 x 1 := by change 19 < x 0;omega
  have ht := marked_budget hm (Nat.zero_lt_succ n) le_rfl
  have hm' (i : ℕ) (_ : 0 ≤ i) (hi : i ≤ n+1) : front s L i ≤ s := by
    cases i with
    | zero => exact le_rfl
    | succ i => exact (hk i (by omega)).1
  have hh := except_one (narrow hm hb hc) (Nat.zero_lt_succ n) le_rfl hm'
  rw [← size_split _ (Nat.zero_lt_succ n)] at hh
  have he : totals (front s L) (n+1) = totals L n + s := by
    unfold totals
    rw [Finset.sum_range_succ']
    rfl
  change totals (front s L) (n+1) ≤ s + T (Nat.log 2 (extend a E 0 (n+1))) at hh
  change n+1-0 ≤ Nat.log 2 (extend a E 0 (n+1)) at ht
  rw [he] at hh
  have := monoT hc le_rfl
  have hT : T 344 = 62888 := by decide +kernel
  omega

set_option exponentiation.threshold 65536 in
theorem longMarked (h : Up v y s e) (hv : 19 < v)
    (hw : Nat.log 2 ((v+1)/2*e) ≤ 591) : s+1 ≤ 2^65363 := by
  obtain ⟨n,L,x,E,hr,h0,he',hx,hlen,hk⟩ := pack h
  have h2 := (basic h).2.2.1.eq_two_or_odd
  let a := (v+1)/2
  have ha : 2 ≤ a := by unfold a;omega
  have hx0 : x 0 = 2*a-1 := by unfold a;omega
  have hm := mark hr ha hx0 h0 s
  have hc : Nat.log 2 (extend a E 0 (n+1)) ≤ 591 := by
    simpa [extend,he',a] using hw
  have hb : 19 < front 1 x 1 := by change 19 < x 0;omega
  have ht := marked_budget hm (Nat.zero_lt_succ n) le_rfl
  have hn : n+1 ≤ 591 := (Nat.sub_zero _).symm.le.trans (ht.trans hc)
  obtain ⟨k,hkn,hmax⟩ := Finset.exists_max_image (Finset.Iic n) L
    ⟨n,Finset.mem_Iic.mpr le_rfl⟩
  have hk' := Finset.mem_Iic.mp hkn
  have hk1 : k+1 ≤ n+1 := by omega
  have hw' := (marked_subcost hm (Nat.zero_lt_succ k) hk1).trans hc
  have hin := wide hm hb (Nat.zero_lt_succ k) hk1 hw' (by
    rintro (_|t) ht ht'
    · omega
    change L t ≤ min s (L k)
    exact le_min (hk t (by omega)).1 (hmax t (Finset.mem_Iic.mpr (by omega))))
  have hlen' : k+1-0 + inner (front s L) 0 (k+1) ≤ 591+64169 := by
    have hu := hin.trans (monoJ hw' le_rfl)
    rw [j591] at hu
    change inner (front s L) 0 (k+1) ≤ 64169 at hu
    omega
  change Nat.log 2 (extend a E 0 (k+1)) ≤ 591 at hw'
  have hprod : extend a E 0 (k+1) < 2^592 :=
    (Nat.lt_pow_succ_log_self (by decide : 1 < 2) _).trans_le
      (Nat.pow_le_pow_right (by decide) (by omega))
  have hpath := marked_connect hm (Nat.zero_lt_succ k) hk1
  simp only [front,Nat.sub_self,mul_zero,add_zero] at hpath
  obtain ⟨_,_,u,_,hlt,_,hu⟩ := affine le_rfl hpath
  rw [Nat.sub_self,mul_zero,zero_add] at hu
  have hfer := fermat (hr.pure k hk')
  have hub : L k + 1 ≤ 2^65352 := by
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
    _ ≤ 2^11 * 2^65352 := Nat.mul_le_mul (by omega) hub
    _ = _ := by rw [← pow_add]

#print axioms splitCost
#print axioms wide
#print axioms narrow
#print axioms shortMarked
#print axioms longMarked

end OrbitChain.Spacing.ReturnCost.Wide
