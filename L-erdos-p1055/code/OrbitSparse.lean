import OrbitExponentLift
import OrbitPhases

/- A test on the odd part of b-1 allowing three signed powers. -/
namespace OrbitChain.Contact

variable {b v w L d u z m s K D A : ℕ}

def Sparse (w : ℕ) : Prop :=
  w = 1 ∨ (∃ i : ℕ, w = 2^i+1) ∨ (∃ i j : ℕ, w = 2^i+2^j+1) ∨
    (∃ d u z : ℕ, 0 < d ∧ Signed w d u z)

theorem sparse_solid (k : ℕ) (hk : 0 < k) : Sparse (2^k-1) := by
  refine Or.inr (Or.inr (Or.inr ⟨k,0,1,hk,Or.inl ?_⟩))
  rw [pow_one,pow_zero,one_mul]
  have := Nat.two_pow_pos k
  omega

theorem fifteen (hb : b-1 = 2^v*w)
    (hp : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hbl : 37 < b) (hL : 35 ≤ L) : 15 ∣ w := by
  have hd : 15 ∣ b-1 := dvd_trans (by decide : 15 ∣ 87460230) (terminal35 hbl hL hp)
  rw [hb] at hd
  exact ((by decide : Nat.Coprime 15 2).pow_right v).dvd_of_dvd_mul_left hd

theorem sparse_signed (hw : Sparse w) (h15 : 15 ∣ w) :
    ∃ d u z : ℕ, 0 < d ∧ Signed w d u z := by
  rw [Nat.dvd_iff_mod_eq_zero] at h15
  rcases hw with e|⟨i,e⟩|⟨i,j,e⟩|h
  · omega
  · have hi := Phases.power i
    unfold Phases.Letter at hi
    omega
  · have hi := Phases.power i
    have hj := Phases.power j
    unfold Phases.Letter at hi hj
    omega
  · exact h

theorem signed_length (hb : b-1 = 2^v*w)
    (hp : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hw : Signed w d u z) (hd : 0 < d)
    (hl : 2^(L+1)+1 < b) (hL : 2129 ≤ L) :
    13611498349616877384675*(L+1) < 2*d := by
  have hh := Nat.lt_two_pow_self (n := L+1)
  have he := (force_signed hb hp hw (by omega) hL).1
  have hdiv : 13611498349616877384675 ∣ d :=
    dvd_trans (by decide : 13611498349616877384675 ∣ 54445993398467509538700) he
  obtain ⟨t,ht⟩ := hdiv
  have h := signed_deep hb hl hp hd hw t 13611498349616877384675
    (Nat.odd_iff.mpr (by decide)) (by omega)
  omega

theorem sparse_bound (hb : b-1 = 2^v*w)
    (hp : ∀ j ≤ L, (1+2^j*(b-1)).Prime)
    (hw : Sparse w) (hl : 2^(L+1)+1 < b) (hL : 2129 ≤ L)
    (htop : b < 2^(2*m)) :
    13611498349616877384675*(L+1) < 4*m := by
  have hh := Nat.lt_two_pow_self (n := L+1)
  have h15 := fifteen hb hp (by omega) (by omega)
  obtain ⟨d,u,z,hd,hs⟩ := sparse_signed hw h15
  have hn : w ≠ 2^u := by
    have h := Phases.power u
    unfold Phases.Letter at h
    rw [Nat.dvd_iff_mod_eq_zero] at h15
    omega
  have hdw := signed_size hs hd hn
  have hwb := Nat.le_mul_of_pos_left w (Nat.two_pow_pos v)
  have he : d < 2*m+1 := by
    apply (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
    rw [pow_succ]
    omega
  have := signed_length hb hp hs hd hl hL
  omega

#print axioms sparse_bound

theorem cover_sparse (hpow : 2^s ≤ D) (hsize : 2^s*D < 2^m) (hA : A < D)
    (hb : b.Prime) (hbM : 2^m < b)
    (hbound : D*b < (2^m)^2+2^m) (htop : D*b-A < (2^m)^2)
    (hbw : b-1 = 2^v*w) (hw : Sparse w) :
    let X := fun i : ℕ => (fun x => x - Nat.gcd D x)^[i] A
    let R := (Finset.Iic s).image X
    let c := fun i : ℕ => Nat.gcd D (X (i+1)) / Nat.gcd D (X i)
    let L := run c s
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    2129 ≤ L → 4*m ≤ 13611498349616877384675*(L+1) →
    Covered D (2^m) b R := by
  intro X R c L hend hcard hnest hL hcost
  by_contra miss
  obtain ⟨u,a,he,_,hb',hu,ha,_⟩ :=
    chain_of_miss_ratios (by omega) hsize hA hb hbM hbound htop hend hcard hnest miss
  change a = c at he
  rw [he] at ha
  have hs : 2*s < m := by
    apply (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
    rw [two_mul,pow_add]
    exact lt_of_le_of_lt (Nat.mul_le_mul_left _ hpow) hsize
  have hls : L ≤ s := run_le c s
  have hM : 7 ≤ 2^m := by have := Nat.lt_two_pow_self (n := m); omega
  have hp (i : ℕ) (hi : i ≤ s) : 7 < u i ∧ (u i).Prime :=
    ⟨hM.trans_lt (hu i hi).1,(hu i hi).2.2⟩
  have hprime (j : ℕ) (hj : j ≤ L) : (1 + 2^j*(b-1)).Prime := by
    rw [← hb', ← run_value hp ha j hj]
    exact (hu _ (Nat.sub_le _ _)).2.2
  have htop' : b < 2^(2*m) := by
    rw [Nat.mul_comm 2 m,pow_mul,← hb']
    exact (hu s le_rfl).2.1
  have hl : 2^(L+1)+1 < b := by
    have := Nat.pow_lt_pow_right (by decide : 1 < 2) (by omega : L+1 < m)
    omega
  exact (sparse_bound hbw hprime hw hl hL htop').not_ge hcost

theorem pure_sparse (hK : K ≤ 850718646851054836542) (hm : m ≤ 4*K*s)
    (hs : 2129 ≤ s) (hpow : 2^s ≤ D) (hsize : 2^s*D < 2^m) (hA : A < D)
    (hb : b.Prime) (hbM : 2^m < b)
    (hbound : D*b < (2^m)^2+2^m) (htop : D*b-A < (2^m)^2)
    (hbw : b-1 = 2^v*w) (hw : Sparse w) :
    let X := fun i : ℕ => (fun x => x - Nat.gcd D x)^[i] A
    let R := (Finset.Iic s).image X
    let c := fun i : ℕ => Nat.gcd D (X (i+1)) / Nat.gcd D (X i)
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    (∀ i < s, c i = 2) → Covered D (2^m) b R := by
  intro X R c hend hcard hnest hall
  have hr (i : ℕ) (hi : i ≤ s) : run c i = i := by
    induction i with
    | zero => rfl
    | succ i ih => rw [run,ite_eq_left (hall i hi),ih (by omega)]
  apply cover_sparse hpow hsize hA hb hbM hbound htop hbw hw hend hcard hnest
  · change 2129 ≤ run c s
    rwa [hr s le_rfl]
  · change 4*m ≤ 13611498349616877384675*(run c s+1)
    rw [hr s le_rfl]
    have := Nat.mul_le_mul_right s (show 4*K ≤ 3402874587404219346168 by omega)
    omega

#print axioms sparse_solid
#print axioms signed_length
#print axioms cover_sparse
#print axioms pure_sparse
end OrbitChain.Contact
