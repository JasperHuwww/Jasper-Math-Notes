import OrbitDisplacement
import Mathlib.Data.Finset.Powerset

/- Dense divisor sequences and exact replication of slow starts. -/
namespace OrbitChain.Divisor
open OrbitChain.Centers

variable {a b d x y z n s i k m K B : ℕ}

/-- A certificate that the divisors have successive ratios at most two. -/
inductive Dense : ℕ → Prop where
  | one : Dense 1
  | extend {a b : ℕ} : Dense a → 0 < b → b ≤ 2*a → Dense (a*b)

theorem Dense.pos (ha : Dense a) : 0 < a := by
  induction ha with
  | one => exact Nat.one_pos
  | extend _ hb _ ih => exact Nat.mul_pos ih hb

theorem Dense.twos (n : ℕ) : Dense (2^n) := by
  induction n with
  | zero => rw [pow_zero];exact .one
  | succ n ih =>
    rw [pow_succ]
    exact .extend ih (by decide) (by have := ih.pos;omega)

theorem Dense.lift (ha : Dense a) (h : 2*side x^2 < x)
    (hd : a*z ∣ x) (hz : z ≤ side x) : a*z ≤ side x := by
  induction ha generalizing z with
  | one => simpa
  | @extend a b ha hb hl ih =>
    have hh := ih (z := z) ((by rw [Nat.mul_right_comm];exact dvd_mul_right _ _ :
      a*z ∣ a*b*z).trans hd) hz
    rw [Nat.mul_assoc] at hd ⊢
    apply ih hd
    apply small_dvd h ((dvd_mul_left _ _).trans hd)
    exact (Nat.mul_le_mul_right z hl).trans (by rw [Nat.mul_assoc];exact Nat.mul_le_mul_left _ hh)

theorem Dense.divides (ha : Dense a) (h : 2*side x^2 < x)
    (hd : a ∣ x) : a ∣ side x := by
  have hx : 0 < x := by omega
  have hl := Nat.lcm_dvd hd (side_spec hx).1
  obtain ⟨z,hz⟩ := Nat.dvd_lcm_left a (side x)
  have he : z ≤ side x := by
    apply Nat.le_of_mul_le_mul_left _ ha.pos
    rw [← hz]
    exact Nat.le_of_dvd (Nat.mul_pos ha.pos (side_pos hx))
      (Nat.lcm_dvd (dvd_mul_right _ _) (dvd_mul_left _ _))
  have hl' : a*z ∣ x := hz ▸ hl
  have ht := ha.lift h hl' he
  rw [← hz] at ht
  have heq := Nat.le_antisymm ht (Nat.le_of_dvd (Nat.pos_of_dvd_of_pos hl hx)
    (Nat.dvd_lcm_right a (side x)))
  exact heq ▸ Nat.dvd_lcm_left a (side x)


theorem scale_side (ha : 0 < a) (hy : a*side y^2 < y) : side (a*y) = a*side y := by
  have hy' : 0 < y := by omega
  have hx := Nat.mul_pos ha hy'
  have hl : a*side y ≤ side (a*y) := by
    refine side_max hx (Nat.mul_dvd_mul_left a (side_spec hy').1) ?_
    rw [mul_pow,sq a,Nat.mul_assoc]
    exact Nat.mul_le_mul_left _ hy.le
  obtain ⟨hd,hs⟩ := side_spec hx
  obtain ⟨b,c,hb,hc,he⟩ := Nat.dvd_mul.mp hd
  have hc' : c ≤ side y := by
    by_contra! h
    obtain ⟨d,rfl⟩ := hc
    have hh := hole hy' rfl h
    have hc2 : c^2 ≤ a*(c*d) := by
      exact (Nat.pow_le_pow_left (show c ≤ side (a*(c*d)) by
        rw [← he];exact Nat.le_mul_of_pos_left _ (Nat.pos_of_dvd_of_pos hb ha)) _).trans hs
    have hc3 : c ≤ a*d := Nat.le_of_mul_le_mul_left
      (by rw [Nat.mul_left_comm c a d]; simpa [sq] using hc2 : c*c ≤ c*(a*d))
      (Nat.pos_of_mul_pos_right hy')
    have : c*d ≤ a*side (c*d)^2 :=
      (Nat.mul_le_mul_right d hc3).trans (by
        rw [Nat.mul_assoc,← sq];exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hh _))
    omega
  exact Nat.le_antisymm (he.ge.trans (Nat.mul_le_mul (Nat.le_of_dvd ha hb) hc')) hl

theorem Dense.unscale_side (ha : Dense a) (h : 2*side (a*y)^2 < a*y) :
    side (a*y) = a*side y := by
  have hx : 0 < a*y := by omega
  have hy := Nat.pos_of_mul_pos_left hx
  have hh : side y ≤ side (a*y) := side_max hx
    ((side_spec hy).1.trans (dvd_mul_left _ _))
    ((side_spec hy).2.trans (Nat.le_mul_of_pos_left _ ha.pos))
  have hl := ha.lift h (Nat.mul_dvd_mul_left a (side_spec hy).1) hh
  have ht := (Nat.pow_le_pow_left hl 2).trans_lt (by omega : side (a*y)^2 < a*y)
  rw [mul_pow,sq a,Nat.mul_assoc] at ht
  exact scale_side ha.pos (Nat.lt_of_mul_lt_mul_left ht)


theorem scale_gap (ha : 0 < a) (hy : a*gap y s^2 < y) :
    gap (a*y) s = a*gap y s := by
  induction s with
  | zero => simp [gap]
  | succ s ih =>
    rw [gap_succ] at hy
    have hh := ih ((Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (Nat.le_add_right _ _) 2)).trans_lt hy)
    have ht := ((Nat.mul_le_mul_left a
      (Nat.pow_le_pow_left (Nat.le_add_left (side (next^[s] y)) (gap y s)) 2)).trans_lt hy).trans_le
      (iter_ge y s)
    have he : next^[s] (a*y) = a*next^[s] y := by
      have h1 := iter_ge (a*y) s
      have h2 := iter_ge y s
      unfold gap at hh
      rw [Nat.mul_sub] at hh
      have := Nat.mul_le_mul_left a h2
      omega
    rw [gap_succ,gap_succ,he,scale_side ha ht,hh,Nat.mul_add]

theorem Dense.unscale_gap (ha : Dense a) (h : Slow (a*y) s) :
    gap (a*y) s = a*gap y s := by
  induction s with
  | zero => simp [gap]
  | succ s ih =>
    have hh := ih (by
      unfold Slow at *
      rw [gap_succ] at h
      exact (Nat.mul_le_mul_left 2 (Nat.pow_le_pow_left (Nat.le_add_right _ _) 2)).trans_lt h)
    have he : next^[s] (a*y) = a*next^[s] y := by
      have h1 := iter_ge (a*y) s
      have h2 := iter_ge y s
      unfold gap at hh
      rw [Nat.mul_sub] at hh
      have := Nat.mul_le_mul_left a h2
      omega
    have ht := h.wide_gap (Nat.lt_succ_self s)
    rw [he] at ht
    rw [gap_succ,gap_succ,he,ha.unscale_side ht,hh,Nat.mul_add]


/-- A start defined solely by the divisor iteration. -/
def Exceptional (s x : ℕ) : Prop :=
  Slow x s ∧ Dense (side x) ∧ gap x s^3 < side x^2*x

theorem Exceptional.normalize (h : Exceptional s x) :
    0 < other x ∧ other x ≤ x ∧ gap (other x) s^3 < other x := by
  obtain ⟨hs,hd,hg⟩ := h
  have hx : 0 < x := by unfold Slow at hs;omega
  have he := sides hx
  have ht := hd.unscale_gap (y := other x) (s := s) (by rwa [he])
  rw [he] at ht
  refine ⟨Nat.pos_of_mul_pos_left (he.symm ▸ hx),Nat.div_le_self _ _,?_⟩
  apply Nat.lt_of_mul_lt_mul_left (a := side x^3)
  rw [← mul_pow,← ht, pow_succ (side x), Nat.mul_assoc,he]
  exact hg

theorem replicate (ha : Dense a) (hp : y.Prime) (hg : gap y s^3 < y)
    (hy : 2*a*gap y s^2 < y) (hay : a < y) : Exceptional s (a*y) := by
  have hl : a*gap y s^2 < y :=
    (Nat.mul_le_mul_right _ (show a ≤ 2*a by omega)).trans_lt hy
  unfold Exceptional Slow
  rw [large_factor ha.pos hp hay,scale_gap ha.pos hl,mul_pow,mul_pow]
  refine ⟨?_,ha,?_⟩
  · rw [show 2*(a^2*gap y s^2) = a*(2*a*gap y s^2) by ring]
    exact Nat.mul_lt_mul_of_pos_left hy ha.pos
  · rw [← Nat.mul_assoc,← pow_succ]
    exact Nat.mul_lt_mul_of_pos_left hg (by have := ha.pos;positivity)

/-- An explicit finite family of multipliers. -/
def pad (B : ℕ) (S : Finset ℕ) := 2^B * ∏ p ∈ S, p

theorem pad_dense {S : Finset ℕ} (h : S ⊆ Nat.primesLE (2^B)) : Dense (pad B S) := by
  induction S using Finset.induction_on with
  | empty => simpa [pad] using Dense.twos B
  | @insert p S hp ih =>
    have hh := Nat.mem_primesLE.mp (h (Finset.mem_insert_self p S))
    have ht := ih (fun _ hx => h (Finset.mem_insert_of_mem hx))
    have he : pad B (insert p S) = pad B S * p := by
      unfold pad
      rw [Finset.prod_insert hp]
      ac_rfl
    rw [he]
    apply Dense.extend ht hh.2.pos
    have hu := ht.pos
    unfold pad at hu ⊢
    have := Nat.le_mul_of_pos_right (2^B) (Nat.pos_of_mul_pos_left hu)
    omega

theorem pad_le {S : Finset ℕ} (h : S ⊆ Nat.primesLE (2^B)) :
    pad B S ≤ 2^((S.card+1)*B) := by
  unfold pad
  rw [Nat.succ_mul, Nat.add_comm _ B,pow_add,Nat.mul_comm S.card, pow_mul]
  exact Nat.mul_le_mul_left _ (Finset.prod_le_pow_card S (fun p => p) _
    (fun p hp => (Nat.mem_primesLE.mp (h hp)).1))

theorem pad_subset {S T : Finset ℕ} (hs : S ⊆ Nat.primesLE (2^B))
    (ht : T ⊆ Nat.primesLE (2^B)) (he : pad B S = pad B T) : S ⊆ T := by
  intro p hp
  have hpp := (Nat.mem_primesLE.mp (hs hp)).2
  have hd : p ∣ ∏ t ∈ T, t := by
    rw [← Nat.mul_left_cancel (Nat.two_pow_pos B) he]
    exact Finset.dvd_prod_of_mem _ hp
  clear he
  induction T using Finset.induction_on with
  | empty =>
    simp only [Finset.prod_empty] at hd
    exact (hpp.not_dvd_one hd).elim
  | @insert t T ht' ih =>
    rw [Finset.prod_insert ht'] at hd
    rcases hpp.dvd_mul.mp hd with h|h
    · have htp := (Nat.mem_primesLE.mp (ht (Finset.mem_insert_self t T))).2
      have := (Nat.dvd_prime htp).mp h
      exact Finset.mem_insert.mpr (Or.inl (this.resolve_left hpp.ne_one))
    exact Finset.mem_insert_of_mem (ih (fun _ hx => ht (Finset.mem_insert_of_mem hx)) h)


/-- The factor left after normalizing any exceptional x is prime. -/
theorem Exceptional.prime (hs : 1 ≤ s) (h : Exceptional s x) : (other x).Prime := by
  have hx : 0 < x := by have := h.1;unfold Slow at this;omega
  have hh := h.1.wide_gap (show 0 < s by omega)
  rw [Function.iterate_zero_apply] at hh
  have hw := wide hh
  have hp := side_pos hx
  have ht := h.2.1.unscale_side (y := other x) (by rwa [sides hx])
  rw [sides hx] at ht
  have ho : side (other x) = 1 := Nat.mul_left_cancel hp
    (ht.symm.trans (Nat.mul_one _).symm)
  obtain ⟨p,hp',_,he⟩ := prime_other h.normalize.1 (by rw [ho];simp;omega)
  rwa [he,ho,one_mul]

/-- Exact enumeration by the initial short side and a single prime. -/
theorem exceptional_iff (hs : 1 ≤ s) (ha : Dense a) :
    Exceptional s (a*y) ∧ side (a*y) = a ↔
      y.Prime ∧ gap y s^3 < y ∧ 2*a*gap y s^2 < y := by
  constructor
  · rintro ⟨h,he⟩
    have hh : other (a*y) = y := by
      unfold other
      rw [he,Nat.mul_div_cancel_left _ ha.pos]
    have h1 := h.prime hs
    have h2 := h.normalize.2.2
    rw [hh] at h1 h2
    refine ⟨h1,h2,?_⟩
    have h3 := h.1
    unfold Slow at h3
    rw [ha.unscale_gap h.1,mul_pow,show 2*(a^2*gap y s^2) = a*(2*a*gap y s^2)
      by ring] at h3
    exact Nat.lt_of_mul_lt_mul_left h3
  · rintro ⟨hp,hg,hy⟩
    have hl := gap_ge hp.pos s
    have hl' : 0 < gap y s := by omega
    have h1 := Nat.le_mul_of_pos_right (2*a) (by positivity : 0 < gap y s^2)
    have h2 : a < y := by omega
    exact ⟨replicate ha hp hg hy h2,large_factor ha.pos hp h2⟩


def cutoff (k n : ℕ) := n/(k+4)
def trials (k n : ℕ) := (Nat.primesLE (2^(cutoff k n))).card.choose k

def Crowded (K k n : ℕ) : Prop :=
  ∃ S : Finset ℕ, trials k n < S.card ∧
    ∀ x ∈ S, 2^n < x ∧ x < 2^(2*n) ∧ Exceptional (radius (K*(k+4)) n) x

theorem many (hB : 0 < cutoff k n) (hy : 0 < y)
    (h : ∀ a : ℕ, Dense a → a ≤ 2^((k+1)*cutoff k n) →
      2^n < a*y ∧ a*y < 2^(2*n) ∧ Exceptional (radius (K*(k+4)) n) (a*y)) :
    Crowded K k n := by
  let B := cutoff k n
  let T := (Nat.primesLE (2^B)).powersetCard k
  let f := fun S : Finset ℕ => pad B S*y
  have hi : Set.InjOn f ↑T := by
    intro S hS U hU he
    have hs := (Finset.mem_powersetCard.mp hS).1
    have hu := (Finset.mem_powersetCard.mp hU).1
    have hh : pad B S = pad B U := Nat.mul_right_cancel hy he
    exact Finset.Subset.antisymm (pad_subset hs hu hh) (pad_subset hu hs hh.symm)
  have hn : y ∉ T.image f := by
    intro hmem
    obtain ⟨S,hS,he⟩ := Finset.mem_image.mp hmem
    have hd := (pad_dense (Finset.mem_powersetCard.mp hS).1).pos
    have h1 : pad B S = 1 := Nat.mul_right_cancel hy (he.trans (one_mul y).symm)
    have h2 : 1 < 2^B := Nat.one_lt_two_pow (by unfold B;omega)
    unfold pad at hd h1
    have := Nat.le_mul_of_pos_right (2^B) (Nat.pos_of_mul_pos_left hd)
    omega
  refine ⟨insert y (T.image f),?_,?_⟩
  · rw [Finset.card_insert_of_notMem hn,Finset.card_image_of_injOn hi]
    unfold T
    rw [Finset.card_powersetCard]
    exact Nat.lt_succ_self _
  intro x hx
  rcases Finset.mem_insert.mp hx with rfl|hx
  · simpa only [one_mul] using h 1 .one (Nat.two_pow_pos _)
  obtain ⟨S,hS,rfl⟩ := Finset.mem_image.mp hx
  obtain ⟨hs,hcard⟩ := Finset.mem_powersetCard.mp hS
  exact h _ (pad_dense hs) (by simpa only [hcard] using pad_le hs)

theorem at_height (hB : (k+4)*B ≤ n) (hb : 1 ≤ B)
    (hy : 2^n < y) (hy' : y < 2^(n+B)) (hp : y.Prime) (hg : gap y s < 2^B)
    (ha : Dense a) (hl : a ≤ 2^((k+1)*B)) :
    2^n < a*y ∧ a*y < 2^(2*n) ∧ Exceptional s (a*y) := by
  have hu : (k+1)*B+3*B ≤ n := by nlinarith
  refine ⟨hy.trans_le (Nat.le_mul_of_pos_left _ ha.pos),?_,replicate ha hp ?_ ?_ ?_⟩
  · have hh := Nat.mul_lt_mul_of_le_of_lt hl hy' (Nat.two_pow_pos _)
    rw [← pow_add] at hh
    exact hh.trans_le (Nat.pow_le_pow_right (by decide) (by omega))
  · have hh := Nat.pow_lt_pow_left hg (by decide : 3 ≠ 0)
    rw [← pow_mul] at hh
    exact hh.trans ((Nat.pow_le_pow_right (by decide) (show B*3 ≤ n by omega)).trans_lt hy)
  · have hh := Nat.mul_le_mul (Nat.mul_le_mul_left 2 hl) (Nat.pow_le_pow_left hg.le 2)
    rw [← pow_succ',← pow_mul,← pow_add] at hh
    exact hh.trans_lt ((Nat.pow_le_pow_right (by decide) (by omega)).trans_lt hy)
  exact hl.trans_lt ((Nat.pow_le_pow_right (by decide) (by omega)).trans_lt hy)


theorem crowded_of_center (hk : 1 ≤ K) (hn : 16*(K*(k+4)) ≤ n) (hc : Center K n b) :
    Crowded K k n := by
  let d := radius (K*(k+4)) n
  let B := cutoff k n
  have hk' : 1 ≤ K*(k+4) := by nlinarith
  obtain ⟨hd,h1,_⟩ := radius_fits hk' hn
  change 1 ≤ d at hd
  change 16*(K*(k+4))*d ≤ n at h1
  have hB : (k+4)*B ≤ n := Nat.mul_div_le _ _
  have hb : 8*K*d+1 ≤ B := by
    apply (Nat.le_div_iff_mul_le (by omega : 0 < k+4)).mpr
    have := Nat.mul_le_mul_right (k+4) (show 8*K*d+1 ≤ 16*K*d by nlinarith)
    exact this.trans (by convert h1 using 1;ring)
  obtain ⟨u,h,_,ht⟩ := incoming hk (by omega : 1 ≤ k+4) hc hd
    (by convert h1 using 1;ring)
  have hn' : 1 ≤ n := by omega
  rw [Nat.add_assoc n] at ht
  have ht' := ht.trans_le (Nat.pow_le_pow_right (by decide : 0 < 2)
    (Nat.add_le_add_left hb n))
  obtain ⟨a,ha,hp⟩ := product_control hn' h ht'
  have h3 := Nat.pow_lt_pow_left hp (by decide : 3 ≠ 0)
  rw [← pow_mul] at h3
  have h4 := h3.trans_le (Nat.pow_le_pow_right (by decide) (by nlinarith : B*3 ≤ n))
  obtain ⟨h0,_,hprime⟩ := h.1 0 (Nat.zero_le _)
  have hgap := (follows h ha h4).trans hp
  exact many (by change 0<B;omega) hprime.pos
    (fun _ => at_height hB (by omega) h0 ht' hprime hgap)

theorem eventually_empty (ho : OrbitCover) (hk : 1 ≤ K) (k : ℕ) :
    ∃ N : ℕ, ∀ n ≥ N, ∀ x < 2^(2*n), ¬ Exceptional (radius (K*(k+4)) n) x := by
  let J := K*(k+4)
  have hj : 1 ≤ J := by unfold J;nlinarith
  obtain ⟨N,hN⟩ := orbit_cover_iff_escape.mp ho (64*J) (by omega)
  refine ⟨16*J*(N+1),?_⟩
  intro n hn x hx he
  have h1 := (Nat.le_mul_of_pos_right (16*J) (Nat.succ_pos N)).trans hn
  have h2 := (radius_fits hj h1).2.2
  have h3 : N+1 ≤ radius J n :=
    (Nat.le_div_iff_mul_le (by omega : 0 < 16*J)).mpr (by rwa [Nat.mul_comm])
  obtain ⟨hp,hl,hg⟩ := he.normalize
  exact hg.not_ge (hN _ (by omega : N ≤ radius J n) _ hp
    (hl.trans_lt (hx.trans_le (Nat.pow_le_pow_right (by decide) (by nlinarith)))))

/-- It suffices to beat a binomial threshold on most scales.
    The parameter k is freely selectable above any prescribed lower bound. -/
def Few : Prop :=
  ∀ L : ℕ, 1 ≤ L → ∀ R : ℕ, ∃ K k N : ℕ, L ≤ K ∧ R ≤ k ∧
    ∀ m ≥ N, ∀ T : Finset ℕ, (∀ n ∈ T, m ≤ n ∧ n < 2*m ∧ Crowded K k n) →
      2*L*T.card ≤ m

theorem orbit_cover_iff_few : OrbitCover ↔ Few := by
  constructor
  · intro ho L hL R
    obtain ⟨N,hN⟩ := eventually_empty ho hL R
    refine ⟨L,R,N,le_rfl,le_rfl,?_⟩
    intro m hm T hT
    have ht : T = ∅ := by
      apply Finset.eq_empty_iff_forall_notMem.mpr
      intro n hn
      obtain ⟨hl,_,S,hcard,hS⟩ := hT n hn
      obtain ⟨x,hx⟩ := Finset.card_pos.mp (by omega : 0 < S.card)
      exact hN n (by omega) x (hS x hx).2.1 (hS x hx).2.2
    simp [ht]
  · intro hs
    apply orbit_cover_iff_sparse.mpr
    intro L hL
    obtain ⟨K,k,N,hk,_,ht⟩ := hs L hL 1
    refine ⟨K,1,max N (16*(K*(k+4))),hk,le_rfl,?_⟩
    intro m hm T hT
    apply ht m (by omega) T
    intro n hn
    obtain ⟨hl,hu,b,hc,_⟩ := hT n hn
    exact ⟨hl,hu,crowded_of_center (by omega) (by omega) hc⟩

#print axioms Dense.pos
#print axioms Dense.twos
#print axioms Dense.lift
#print axioms Dense.divides
#print axioms scale_side
#print axioms Dense.unscale_side
#print axioms scale_gap
#print axioms Dense.unscale_gap
#print axioms Exceptional.normalize
#print axioms replicate
#print axioms pad_dense
#print axioms pad_le
#print axioms pad_subset
#print axioms Exceptional.prime
#print axioms exceptional_iff
#print axioms many
#print axioms at_height
#print axioms crowded_of_center
#print axioms eventually_empty
#print axioms orbit_cover_iff_few

end OrbitChain.Divisor
