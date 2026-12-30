import OrbitFlankData
import OrbitFlankGrid
namespace OrbitChain.Spacing.ReturnCost.Flank
open OrbitChain.Contact

variable {i j k n w : ℕ} {L X x : ℕ → ℕ} {E : ℕ → ℕ → ℕ}

/-- The new endpoint windows handle 2, 4 and 5..7. The earlier
    return graphs handle 8, 9..11 and 12..15. -/
theorem join_bound (hp : Clip i n L X E) (hij : i < j) (hj : j ≤ n)
    (hr : j-i ≤ w) (hw : w ≤ 647) (he : E i j < 2^(w+1))
    (hpath : Across (1+2^(L i)*(X i-1)) (j-i+inner L i j) (E i j) (X j))
    (h8 : 11 ≤ min (L i) (L j) → 540 ≤ E i j)
    (h9 : 17 ≤ min (L i) (L j) → 5400 ≤ E i j)
    (h12 : 27 ≤ min (L i) (L j) → 92160 ≤ E i j)
    (ht : inner L i j ≤ I w) :
    min (L i) (L j) ≤ H w := by
  refine bound_pair hp.left (hp.rest j hij hj).2 (by omega) hr hw he hpath ?_ ht
  intro hlt
  have cap (m : ℕ) (hm : w ≤ m) : E i j < 2^(m+1) :=
    he.trans_le (Nat.pow_le_pow_right (by decide) (by omega))
  by_cases h2 : w=2
  · have hh : H w = 1 := by rw [h2];decide +kernel
    by_contra! hbad
    have := charge win105 hp hij hj (by omega)
    have := cap 2 (by omega)
    omega
  by_cases h3 : w ≤ 3
  · have hh : I w = 0 ∧ H w = FiniteCost.H w := by
      interval_cases w <;> first | contradiction | decide +kernel
    rw [hh.2]
    exact FiniteCost.bound_pair hp.left (hp.rest j hij hj).2 (by omega) hr (by omega : w ≤ 255)
      he hpath (ht.trans (hh.1.le.trans (Nat.zero_le _)))
  by_contra! hbad
  by_cases h4 : w=4
  · have hh : H w = 7 := by rw [h4];decide +kernel
    have := charge win165 hp hij hj (by omega)
    have := cap 4 (by omega)
    omega
  by_cases h7 : w ≤ 7
  · have := (mono (by omega : 5 ≤ w) hw).2
    have hh : H 5 = 9 := by decide +kernel
    have := charge win2145 hp hij hj (by omega)
    have := cap 7 h7
    omega
  by_cases he8 : w=8
  · have hh : H w = 10 := by rw [he8];decide +kernel
    have := h8 (by omega)
    have := cap 8 (by omega)
    omega
  by_cases h11 : w ≤ 11
  · have := (mono (by omega : 9 ≤ w) hw).2
    have hh : H 9 = 16 := by decide +kernel
    have := h9 (by omega)
    have := cap 11 h11
    omega
  have := (mono (by omega : 12 ≤ w) hw).2
  have hh : H 12 = 26 := by decide +kernel
  have := h12 (by omega)
  have := cap 15 (by omega)
  omega

theorem rules_of_supply (h : Runs n L x E) (hw : Nat.log 2 (E 0 n) ≤ 647) :
    Rules n L (fun i j => Nat.log 2 (E i j)) := by
  constructor
  · intro i j hij hj;exact (subcost h hij hj).trans hw
  · intro i j hij hj;exact le_trans (by omega) (budget h hij hj)
  · intro i k j hik hkj hj
    have h1 := (affine (by omega) (connect h hik (by omega))).2.1
    have h2 := (affine (by omega) (connect h hkj hj)).2.1
    rw [h.mult i k j hik hkj hj]
    exact Tree.log_prod (by omega) (by omega)
  · intro i j hij hj ht
    exact join_bound (real h (by omega)) hij hj (budget h hij hj) ((subcost h hij hj).trans hw)
      (Nat.lt_pow_succ_log_self (by decide) _) (connect h hij hj)
      (cost2145 h hij hj) (cost40755 h hij hj) (Meet.run29 h hij hj) ht

theorem narrow (h : Marked n L X E) (hb : 29 < X 1)
    (hw : Nat.log 2 (E 0 n) ≤ 647) : Rules n L (fun i j => Nat.log 2 (E i j)) := by
  constructor
  · intro i j hij hj;exact (marked_subcost h hij hj).trans hw
  · intro i j hij hj;exact le_trans (by omega) (marked_budget h hij hj)
  · exact fun _ _ _ => Wide.splitCost h
  · intro i j hij hj ht
    have hh : 19 < X 1 := by omega
    exact join_bound (virtual h hh (by omega)) hij hj (marked_budget h hij hj)
      ((marked_subcost h hij hj).trans hw) (Nat.lt_pow_succ_log_self (by decide) _)
      (marked_connect h hij hj) (Wide.initial2145 h hh hij hj) (Wide.initial40755 h hh hij hj)
      (Meet.mark29 h hb hij hj) ht

theorem all_but_one (h : Runs n L x E)
    (hw : Nat.log 2 (E 0 n) ≤ 647) (hn : 0 < n) :
    ∃ k ≤ n, L 0 + inner L 0 n + L n ≤ L k + T (Nat.log 2 (E 0 n)) := by
  obtain ⟨k,hk,hmax⟩ := Finset.exists_max_image (Finset.Iic n) L
    ⟨n,Finset.mem_Iic.mpr le_rfl⟩
  exact ⟨k,Finset.mem_Iic.mp hk,except_one (rules_of_supply h hw) hn le_rfl
    (fun t _ ht => hmax t (Finset.mem_Iic.mpr ht))⟩


section
variable {v y s e W : ℕ}

theorem monoT (h : i ≤ j) (hh : j ≤ 647) : T i ≤ T j := Nat.add_le_add (mono h hh).1 (mono h hh).2

end

section
variable {x y z s d m n e f k r W A C b : ℕ}

def speed (W : ℕ) := 2^(T (W-1)+2*W+3)

theorem short_segment {s z m l : ℕ} (h : Pure l z) (hx : 1 ≤ x)
    (hlen : s ≤ l+m) (hm : m ≤ T (W-1)+W)
    (hz : z ≤ x*2^m*2^W) : s ≤ speed W*x := by
  let v := T (W-1)+2*W
  have h1 := fermat h
  have h2 := Nat.pow_le_pow_right (by decide : 0 < 2) (by unfold v;omega : m+W ≤ v)
  have h3 := Nat.mul_le_mul_left x h2
  rw [pow_add,← Nat.mul_assoc] at h3
  have h4 := Nat.lt_two_pow_self (n := v)
  have h5 := Nat.le_mul_of_pos_left (2^v) hx
  have h6 : m ≤ v := by unfold v;omega
  change s ≤ 2^(v+3)*x
  rw [pow_add,Nat.mul_comm _ x,← Nat.mul_assoc]
  omega

theorem speed_conditions (hw : 1 ≤ W) :
    2 ≤ speed W ∧ 2 ≤ 2^W ∧ 2^W ≤ 2^(speed W-1) := by
  have h1 := Nat.lt_two_pow_self (n := T (W-1)+2*W+3)
  unfold speed
  refine ⟨by omega,?_,Nat.pow_le_pow_right (by decide) (by omega)⟩
  simpa using Nat.pow_le_pow_right (by decide : 0 < 2) hw

theorem short (hs : W ≤ 648) (h : Up x y s e) (he : e < 2^W) :
    s ≤ speed W*x := by
  obtain ⟨n,L,u,E,hr,_,he',_,hlen,hk⟩ := pack h
  have hw : Nat.log 2 (E 0 n) ≤ W-1 := by
    rw [he']
    have := Nat.log_lt_of_lt_pow (by have := (basic h).1;omega) he
    omega
  have hm : ∃ k ≤ n, s ≤ L k + (T (W-1)+W) := by
    by_cases hn : 0 < n
    · obtain ⟨k,hk,hb⟩ := all_but_one hr (by omega) hn
      have ht := budget hr hn le_rfl
      have hh := monoT hw (by omega)
      rw [size_split L hn] at hlen
      exact ⟨k,hk,by omega⟩
    · have hn' : n=0 := by omega
      refine ⟨0,Nat.zero_le _,?_⟩
      simp [hn',totals] at hlen
      omega
  obtain ⟨k,hkn,hkm⟩ := hm
  obtain ⟨hl,hu⟩ := hk _ hkn
  exact short_segment (hr.pure k hkn) (by have := (basic h).2.1;omega)
    (by omega : s ≤ L k + (s-L k)) (by omega) (hu.trans (Nat.mul_le_mul_left _ he.le))

/-- The open prefix accumulates factors until the next edge reaches the
    block threshold. r includes the original start and any omitted tail. -/
theorem greedy (hs : W ≤ 648) (hw : 1 ≤ W)
    (pref : Up x y m e) (he : e < 2^W) (rest : Up y z s f) (hr : r ≤ x+m+s) :
    ∃ k, Blocks (2^W) (speed W) x (e*f) k r := by
  induction rest generalizing x m e with
  | @nil y hy hp =>
    have ht := short hs pref he
    have hc := (speed_conditions hw).1
    have := Nat.le_mul_of_pos_left x (show 0 < speed W by omega)
    rw [mul_one]
    exact ⟨0,Blocks.last (basic pref).1 (by nlinarith)⟩
  | @cons y v z s d f hy hp hd hv hn ih =>
    obtain ⟨_,hv',hp',_⟩ := basic hn
    have step := snoc pref hd hv hp'
    rw [← Nat.mul_assoc]
    by_cases hlt : e*d < 2^W
    · exact ih step hlt (by omega)
    have h1 := (speed_conditions hw).2.1
    obtain ⟨k,hk⟩ := ih (Up.nil hv' hp') (by omega) (by have := (basic step).2.2.2.2.2.1;omega)
    rw [one_mul] at hk
    have ht := short hs pref he
    have hb := (basic step).2.2.2.2.2.2.1
    exact ⟨k+1,Blocks.step (by omega) (by omega)
      (hb.trans (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide)
        (Nat.succ_le_succ ht)))) hk⟩

end

#print axioms join_bound
#print axioms rules_of_supply
#print axioms narrow
#print axioms all_but_one
#print axioms monoT
#print axioms short_segment
#print axioms speed_conditions
#print axioms short
#print axioms greedy

end OrbitChain.Spacing.ReturnCost.Flank
