import OrbitTree
import OrbitCenters

/- A single iteration using only divisors. No prime predicate, scaling
   parameter or prescribed factorization occurs in the escape criterion. -/
namespace OrbitChain.Divisor
open OrbitChain.Tree OrbitChain.Centers

variable {x n s m d p k K i : ℕ}

def side (x : ℕ) := Nat.findGreatest (fun d => d ∣ x ∧ d^2 ≤ x) x
def next (x : ℕ) := x + side x
def gap (x s : ℕ) := next^[s] x - x

theorem side_spec (hx : 0 < x) : side x ∣ x ∧ side x ^2 ≤ x :=
  Nat.findGreatest_spec (P := fun d => d ∣ x ∧ d^2 ≤ x) (show 1 ≤ x by omega)
    ⟨one_dvd x,by simp; omega⟩

theorem side_max (hx : 0 < x) (hd : d ∣ x) (hl : d^2 ≤ x) : d ≤ side x :=
  Nat.le_findGreatest (Nat.le_of_dvd hx hd) ⟨hd,hl⟩

theorem side_pos (hx : 0 < x) : 0 < side x :=
  side_max hx (one_dvd x) (by simp; omega)

theorem large_factor (hd : 0 < d) (hp : p.Prime) (hl : d < p) :
    side (d*p) = d := by
  have hx := Nat.mul_pos hd hp.pos
  have hm := side_max hx (dvd_mul_right _ _) (by rw [sq]; exact Nat.mul_le_mul_left _ hl.le)
  obtain ⟨hv,hs⟩ := side_spec hx
  have hh : side (d*p) < p := by
    by_contra! h
    have := (Nat.pow_le_pow_left h 2).trans hs
    rw [sq] at this
    exact hl.not_ge (Nat.le_of_mul_le_mul_right this hp.pos)
  have hc : p.Coprime (side (d*p)) := hp.coprime_iff_not_dvd.mpr
    (fun h => hh.not_ge (Nat.le_of_dvd (side_pos hx) h))
  exact Nat.le_antisymm (Nat.le_of_dvd hd (hc.symm.dvd_of_dvd_mul_right hv)) hm

/-- If the short side of the closest rectangle is below the cube root,
    its other side is prime. The strict comparison matters for p^3. -/
theorem prime_other (hx : 0 < x) (hh : side x ^3 < x) :
    ∃ p : ℕ, p.Prime ∧ (side x)^2 < p ∧ x = side x * p := by
  let d := side x
  have hd : 0 < d := side_pos hx
  obtain ⟨p,hp⟩ := (side_spec hx).1
  have he : x = d*p := hp
  have hbig : d^2 < p := by
    apply Nat.lt_of_mul_lt_mul_left (a := d)
    rw [← he, ← pow_succ']
    exact hh
  have hp1 : 1 < p := lt_of_le_of_lt (by exact Nat.one_le_pow _ _ hd) hbig
  refine ⟨p,?_,hbig,he⟩
  by_contra hn
  let a := p.minFac
  have ha : 1 < a := (Nat.minFac_prime hp1.ne').one_lt
  have hs : a^2 ≤ p := Nat.minFac_sq_le_self (by omega) hn
  obtain ⟨b,hb⟩ := Nat.minFac_dvd p
  have hpb : p = a*b := hb
  have hb' : a ≤ b := by
    rw [hpb,sq] at hs
    exact Nat.le_of_mul_le_mul_left hs (by omega)
  have hlt : d < b := by
    by_contra! h
    have := Nat.mul_le_mul (hb'.trans h) h
    rw [sq] at hbig
    omega
  have hxab : x = (d*a)*b := by rw [he,hpb,Nat.mul_assoc]
  rcases le_total (d*a) b with h|h
  · have h1 := side_max hx (show d*a ∣ x by rw [hxab]; exact dvd_mul_right _ _)
      (by rw [hxab,sq]; exact Nat.mul_le_mul_left _ h)
    have h2 := Nat.mul_lt_mul_of_pos_left ha hd
    change d*a ≤ d at h1
    omega
  · have h1 := side_max hx (show b ∣ x by rw [hxab]; exact dvd_mul_left _ _)
      (by rw [hxab,sq]; exact Nat.mul_le_mul_right _ h)
    exact hlt.not_ge h1

theorem iter_ge (x s : ℕ) : x ≤ next^[s] x := by
  induction s with
  | zero => exact le_rfl
  | succ s ih =>
    rw [Function.iterate_succ_apply',next]
    exact ih.trans (Nat.le_add_right _ _)

theorem iter_mono (x : ℕ) (hi : i ≤ s) : next^[i] x ≤ next^[s] x := by
  simpa only [Function.iterate_add_apply,Nat.sub_add_cancel hi] using
    (show next^[i] x ≤ next^[(s-i)+i] x by
      rw [Function.iterate_add_apply]
      exact iter_ge _ _)

theorem gap_succ (x s : ℕ) : gap x (s+1) = gap x s + side (next^[s] x) := by
  unfold gap
  rw [Function.iterate_succ_apply',next]
  have := iter_ge x s
  omega

theorem gap_ge (hx : 0 < x) (s : ℕ) : s ≤ gap x s := by
  induction s with
  | zero => exact Nat.zero_le _
  | succ s ih =>
    rw [gap_succ]
    have := side_pos (hx.trans_le (iter_ge x s))
    omega

theorem side_small (hi : i < s) : side (next^[i] x) ≤ gap x s := by
  have hm := iter_mono x hi
  rw [Function.iterate_succ_apply',next] at hm
  have := iter_ge x i
  unfold gap
  omega

theorem large_four (hx : 36 < x) (hh : d^3 < x) : (2*d)^2 ≤ x := by
  by_cases h : 4 ≤ d
  · have := Nat.mul_le_mul_right (d^2) h
    nlinarith
  · have := Nat.pow_le_pow_left (by omega : 2*d ≤ 6) 2
    omega

theorem doubled (hx : 36 < x) (hh : side x ^3 < x) :
    2 * side x ≤ side (next x) := by
  have hx0 : 0 < x := by omega
  obtain ⟨p,hp,hl,he⟩ := prime_other hx0 hh
  have h2 : 2 < p := by
    have := hp.two_le
    by_contra! h
    rw [show p = 2 by omega] at hl he
    nlinarith
  have hd : 2 ∣ p+1 := by have := hp.eq_two_or_odd; omega
  have hn : next x = side x * (p+1) := by unfold next; rw [Nat.mul_add,mul_one,← he]
  have hm : x ≤ next x := Nat.le_add_right _ _
  apply side_max (hx0.trans_le hm) _ ((large_four hx hh).trans hm)
  rw [hn,Nat.mul_comm 2]
  exact Nat.mul_dvd_mul_left _ hd

theorem geometric (hs : 4 ≤ s) (hh : gap x s ^3 < x) (hi : i ≤ s) :
    2^i ≤ side (next^[i] x) := by
  have hx : 0 < x := by omega
  have h4 := Nat.pow_le_pow_left (hs.trans (gap_ge hx s)) 3
  induction i with
  | zero => exact side_pos hx
  | succ i ih =>
    have h1 := (Nat.pow_le_pow_left (side_small (x := x) hi) 3).trans_lt hh
    have h2 := iter_ge x i
    rw [pow_succ',Function.iterate_succ_apply']
    exact (Nat.mul_le_mul_left 2 (ih (by omega))).trans (doubled (by omega) (h1.trans_le h2))

theorem slow_lower (hs : 4 ≤ s) (hh : gap x s ^3 < x) : 2^(3*(s-1)) < x := by
  have h := (geometric hs hh (show s-1 ≤ s by omega)).trans (side_small (s := s) (by omega))
  rw [Nat.mul_comm, pow_mul]
  exact (Nat.pow_le_pow_left h 3).trans_lt hh

theorem slow_moves (hs : 4 ≤ s) (hh : gap x s ^3 < x) :
    Moves (2^s) s (fun i => next^[i] x) := by
  intro i hi
  let y := next^[i] x
  have hxy : x ≤ y := iter_ge _ _
  have hx : 0 < y := by omega
  have h1 := (Nat.pow_le_pow_left (side_small (x := x) hi) 3).trans_lt hh
  obtain ⟨p,hp,hl,he⟩ := prime_other hx (h1.trans_le hxy)
  have hd := side_pos hx
  have hd' : side y < p := by nlinarith
  have h2 := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : s*2 ≤ 3*(s-1))
  rw [pow_mul] at h2
  have ht := ((h2.trans_lt (slow_lower hs hh)).trans_le hxy)
  have hlt : 2^s < p := by
    by_contra! h
    have := (Nat.mul_le_mul hd'.le le_rfl).trans (Nat.mul_le_mul h h)
    rw [sq] at ht
    omega
  exact ⟨side y,p,hd,hp,hlt,he, Function.iterate_succ_apply' next i x⟩

def Escape : Prop :=
  ∀ K : ℕ, 1 ≤ K → ∃ N : ℕ, ∀ s ≥ N, ∀ x : ℕ, 0 < x → x < 2^(K*s) → x ≤ gap x s ^3

theorem escape_of_fast (hf : Fast) : Escape := by
  intro K hK
  obtain ⟨N,hN⟩ := hf K hK
  refine ⟨max N 4,?_⟩
  intro s hs x _ hx
  by_contra! hh
  exact hx.not_ge (hN s (by omega) _ (slow_moves (by omega) hh))

/-- Along a short path the accumulated multiplier is exactly the closest
    divisor below the square root, so no search choices remain. -/
theorem follows {M : ℕ} {u a : ℕ → ℕ} (h : Path M s u)
    (ha : ∀ i < s, 2 ∣ a i ∧ 2 ≤ a i ∧ u i + 1 = a i * u (i+1))
    (hsmall : (∏ i ∈ Finset.range s, a i)^3 < M) :
    gap (u 0) s < ∏ i ∈ Finset.range s, a i := by
  let P := fun j => ∏ i ∈ Finset.range j, a i
  have hp (i : ℕ) (hi : i ≤ s) : 0 < P i := by
    refine Finset.prod_pos ?_
    intro j hj
    exact lt_of_lt_of_le (by decide : 0 < 2) (ha _ ((Finset.mem_range.mp hj).trans_le hi)).2.1
  have hg (i : ℕ) (hi : i < s) : 2*P i ≤ P (i+1) := by
    rw [show P (i+1) = P i * a i from Finset.prod_range_succ _ _,Nat.mul_comm 2]
    exact Nat.mul_le_mul_left _ (ha i hi).2.1
  have hm (i : ℕ) (hi : i ≤ s) : P i ≤ P s := by
    induction hi using Nat.decreasingInduction with
    | self => exact le_rfl
    | of_succ j hj ih =>
      have := hg j hj
      omega
  have hu (i : ℕ) (hi : i ≤ s) : P i < u i := by
    have hh : P s ≤ P s ^3 := Nat.le_self_pow (by decide) _
    exact ((hm i hi).trans hh).trans_lt (hsmall.trans (h.1 i hi).1)
  have he (i : ℕ) (hi : i ≤ s) :
      next^[i] (u 0) = P i * u i ∧ gap (u 0) i < P i := by
    induction i with
    | zero => simp [P,gap]
    | succ i ih =>
      obtain ⟨he,hg'⟩ := ih (by omega)
      have hd := large_factor (hp i (by omega)) (h.1 i (by omega)).2.2 (hu i (by omega))
      constructor
      · rw [Function.iterate_succ_apply',next,he,hd,
          show P (i+1) = P i * a i from Finset.prod_range_succ _ _,Nat.mul_assoc,
          ← (ha i hi).2.2,Nat.mul_add,mul_one]
      · rw [gap_succ,he,hd]
        have := hg i hi
        omega
  exact (he s le_rfl).2

theorem exclude_center (he : Escape) (hk : 1 ≤ K) :
    ∃ N : ℕ, ∀ n ≥ N, ∀ b : ℕ, ¬ Center K n b := by
  obtain ⟨N,hN⟩ := he (192*K) (by omega)
  refine ⟨16*(K*3)*(N+1),?_⟩
  intro n hn b hc
  let d := radius (K*3) n
  have hd : N+1 ≤ d := (Nat.le_div_iff_mul_le (by omega : 0 < 16*(K*3))).mpr
    (by rwa [Nat.mul_comm])
  have hn' := Nat.le_mul_of_pos_right (16*(K*3)) (Nat.succ_pos N)
  have hn0 : 1 ≤ n := (show 1 ≤ 16*(K*3) by omega).trans (hn'.trans hn)
  obtain ⟨hd0,hl,hr⟩ := radius_fits (by omega : 1 ≤ K*3) (hn'.trans hn)
  change 16*(K*3)*d ≤ n at hl
  change n ≤ 32*(K*3)*d at hr
  obtain ⟨u,h,_,ht⟩ := incoming hk (by decide : 1 ≤ 3) hc hd0 (by nlinarith)
  change u 0 < 2^(n+8*K*d+1) at ht
  rw [Nat.add_assoc n] at ht
  obtain ⟨a,ha,hp⟩ := product_control hn0 h ht
  have h1 := Nat.le_mul_of_pos_left d hk
  have h2 : (8*K*d+1)*3 ≤ n := by nlinarith
  have h3 := Nat.pow_lt_pow_left hp (by decide : 3 ≠ 0)
  rw [← pow_mul] at h3
  have h4 := h3.trans_le (Nat.pow_le_pow_right (by decide) h2)
  have hgap := follows h ha h4
  have hx := (h.1 0 (Nat.zero_le _)).2.1
  rw [← pow_mul] at hx
  have hx' := hx.trans_le (Nat.pow_le_pow_right (by decide) (by nlinarith : n*2 ≤ 192*K*d))
  have hh := hN d (by omega) _ (h.1 0 (Nat.zero_le _)).2.2.pos hx'
  exact (h.1 0 (Nat.zero_le _)).1.not_ge
    ((hh.trans (Nat.pow_le_pow_left hgap.le 3)).trans h4.le)

theorem orbit_cover_iff_escape : OrbitCover ↔ Escape := by
  refine ⟨fun ho => escape_of_fast (orbit_cover_iff_fast.mp ho),fun he => ?_⟩
  apply orbit_cover_iff_sparse.mpr
  intro L hL
  obtain ⟨N,h⟩ := exclude_center he hL
  refine ⟨L,1,N,le_rfl,le_rfl,?_⟩
  intro m hm T hT
  have ht : T = ∅ := by
    apply Finset.eq_empty_iff_forall_notMem.mpr
    intro n hn
    obtain ⟨hl,_,b,hc,_⟩ := hT n hn
    exact h n (by omega) b hc
  simp [ht]

#print axioms side_spec
#print axioms side_max
#print axioms side_pos
#print axioms large_factor
#print axioms prime_other
#print axioms iter_ge
#print axioms iter_mono
#print axioms gap_succ
#print axioms gap_ge
#print axioms side_small
#print axioms large_four
#print axioms doubled
#print axioms geometric
#print axioms slow_lower
#print axioms slow_moves
#print axioms escape_of_fast
#print axioms follows
#print axioms exclude_center
#print axioms orbit_cover_iff_escape

end OrbitChain.Divisor
