import OrbitSparse
import OrbitSection

/- Detect signed binary weight at most three directly at any endpoint
   of a sufficiently long doubling run, without factoring the endpoint. -/
namespace OrbitChain.Contact
open OrbitChain.Period

def ThreePowers (n : ℕ) : Prop :=
  (∃ a : ℕ, n = 2^a) ∨
  (∃ a b : ℕ, n = 2^a + 2^b ∨ n + 2^a = 2^b) ∨
  (∃ a b c : ℕ, n = 2^a + 2^b + 2^c ∨
    n + 2^c = 2^a + 2^b ∨ n + (2^a+2^b) = 2^c)

variable {n a b c L s m i D A : ℕ}

theorem positive_terms (h : 15 ∣ n) (i j k : ℕ) :
    n ≠ 2^i ∧ n ≠ 2^i+2^j ∧ n ≠ 2^i+2^j+2^k := by
  have hi := Phases.power i
  have hj := Phases.power j
  have hk := Phases.power k
  unfold Phases.Letter at hi hj hk
  rw [Nat.dvd_iff_mod_eq_zero] at h
  omega

theorem two_signed (hn : 0 < n) (he : n+2^a=2^b) : Sparse n := by
  have hab : a < b := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp (by omega)
  refine Or.inr (Or.inr (Or.inr ⟨b-a,a,a+1,by omega,Or.inl ?_⟩))
  rw [Nat.mul_add,← pow_add, Nat.add_sub_of_le hab.le,mul_one,pow_succ]
  omega

theorem distinct_pair (hab : a ≠ b) :
    ∃ d u : ℕ, 0 < d ∧ 2^a+2^b = 2^u*(2^d+1) := by
  rcases lt_or_gt_of_ne hab with ht|ht
  · exact ⟨b-a,a,by omega,by rw [Nat.mul_add,← pow_add,Nat.add_sub_of_le ht.le,mul_one,add_comm]⟩
  · exact ⟨a-b,b,by omega,by rw [Nat.mul_add,← pow_add,Nat.add_sub_of_le ht.le,mul_one]⟩

theorem three_sparse (hn : 0 < n) (h15 : 15 ∣ n) (h : ThreePowers n) : Sparse n := by
  rcases h with ⟨i,hi⟩|⟨i,j,hij⟩|⟨i,j,k,hijk⟩
  · exact ((positive_terms h15 i 0 0).1 hi).elim
  · exact two_signed hn (hij.resolve_left (positive_terms h15 i j 0).2.1)
  have he := hijk.resolve_left (positive_terms h15 i j k).2.2
  by_cases hij : i = j
  · rw [hij,← mul_two,← pow_succ] at he
    exact he.elim (two_signed hn) (two_signed hn)
  obtain ⟨d,u,hd,hp⟩ := distinct_pair hij
  rw [hp] at he
  exact Or.inr (Or.inr (Or.inr ⟨d,u,k,hd,he⟩))

theorem three_bound (hbig : 2^(L+1)+1 < b) (hL : 2129 ≤ L)
    (htop : b < 2^(2*m))
    (hprime : ∀ j ≤ L, (1 + 2^j*(b-1)).Prime) (h : ThreePowers (b-1)) :
    13611498349616877384675*(L+1) < 4*m := by
  have hh := Nat.lt_two_pow_self (n := L+1)
  have he : b-1 = 2^0*(b-1) := by simp
  have h15 := fifteen he hprime (by omega) (by omega)
  exact sparse_bound he hprime (three_sparse (by omega) h15 h) hbig hL htop

#print axioms three_bound

theorem cover_at_run (hi : i ≤ s)
    (hpow : 2^s ≤ D) (hsize : 2^s*D < 2^m) (hA : A < D)
    (hb : b.Prime) (hbM : 2^m < b)
    (hbound : D*b < (2^m)^2+2^m) (htop : D*b-A < (2^m)^2) :
    let X := fun j : ℕ => (fun x => x - Nat.gcd D x)^[j] A
    let R := (Finset.Iic s).image X
    let w := fun j : ℕ => Nat.gcd D (X (j+1)) / Nat.gcd D (X j)
    let L := run w i
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    2129 ≤ L → 4*m ≤ 13611498349616877384675*(L+1) →
    ThreePowers (productAt w i (s-i) * b - offsetAt w i (s-i) - 1) →
    Covered D (2^m) b R := by
  intro X R w L hend hcard hnest hL hcost hthree
  by_contra miss
  obtain ⟨u,a,he,_,hb',hu,ha,_⟩ :=
    chain_of_miss_ratios (by omega) hsize hA hb hbM hbound htop hend hcard hnest miss
  change a = w at he
  rw [he] at ha
  have hs : 2*s < m := by
    apply (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
    rw [two_mul,pow_add]
    exact lt_of_le_of_lt (Nat.mul_le_mul_left _ hpow) hsize
  have hli : L ≤ i := run_le w i
  have hM : 7 ≤ 2^m := by have := Nat.lt_two_pow_self (n := m); omega
  have hp (j : ℕ) (hj : j ≤ i) : 7 < u j ∧ (u j).Prime :=
    ⟨hM.trans_lt (hu j (hj.trans hi)).1,(hu j (hj.trans hi)).2.2⟩
  have hprime (j : ℕ) (hj : j ≤ L) : (1 + 2^j*(u i - 1)).Prime := by
    rw [← run_value hp (fun t ht => ha t (ht.trans_le hi)) j hj]
    exact (hp _ (Nat.sub_le _ _)).2
  have htop' : u i < 2^(2*m) := by
    rw [Nat.mul_comm 2 m,pow_mul]
    exact (hu i hi).2.1
  have hl : 2^(L+1)+1 < u i := by
    have := Nat.pow_lt_pow_right (by decide : 1 < 2) (by omega : L+1 < m)
    have := (hu i hi).1
    omega
  have hsec := section_eq (fun j hj => (ha j hj).2.2)
    (i := i) (t := s-i) (by omega)
  rw [Nat.add_sub_of_le hi, hb'] at hsec
  rw [← hsec,Nat.add_sub_cancel] at hthree
  exact (three_bound hl hL htop' hprime hthree).not_ge hcost

#print axioms cover_at_run
end OrbitChain.Contact
