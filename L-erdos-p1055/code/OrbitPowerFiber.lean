import OrbitJumpProfile

/- A bound uniform in the base of a perfect power, also valid for
   ratios of products in lowest terms or with common factors. -/
namespace OrbitChain.Spacing.PowerFiber
open OrbitChain.Contact

variable {l p g r t z : ℕ} {S : Finset ℕ}

def bits (n : ℕ) := Nat.log 2 n + 1
def index (z p : ℕ) := Nat.gcd z (p-1)

theorem shrink (hp : p.Prime) (hz : 1 ≤ z) (h : r^z ≡ t^z [MOD p]) :
    r^(index z p) ≡ t^(index z p) [MOD p] := by
  let _ : Fact p.Prime := ⟨hp⟩
  have he : (r:ZMod p)^z = (t:ZMod p)^z := by
    simpa using (ZMod.natCast_eq_natCast_iff _ _ _).mpr h
  have hg : 0 < index z p := Nat.pos_of_dvd_of_pos (Nat.gcd_dvd_left _ _) hz
  apply (ZMod.natCast_eq_natCast_iff _ _ _).mp
  push_cast
  by_cases ht : (t:ZMod p) = 0
  · have hr : (r:ZMod p) = 0 := by
      by_contra hn
      exact pow_ne_zero z hn (he.trans (by rw [ht,zero_pow (by omega : z ≠ 0)]))
    rw [hr,ht]
  have hr : (r:ZMod p) ≠ 0 := by
    intro hr
    exact pow_ne_zero z ht (he.symm.trans (by rw [hr,zero_pow (by omega : z ≠ 0)]))
  have hd : orderOf ((r:ZMod p)/t) ∣ z :=
    orderOf_dvd_iff_pow_eq_one.mpr (by rw [div_pow,he,div_self (pow_ne_zero _ ht)])
  have hu : orderOf ((r:ZMod p)/t) ∣ p-1 :=
    orderOf_dvd_iff_pow_eq_one.mpr (ZMod.pow_card_sub_one_eq_one (div_ne_zero hr ht))
  have ha := orderOf_dvd_iff_pow_eq_one.mp (Nat.dvd_gcd hd hu)
  rw [div_pow] at ha
  exact (div_eq_one_iff_eq (pow_ne_zero _ ht)).mp ha

theorem product_dvd {a : ℕ} (h : ∀ p ∈ S, p.Prime ∧ p ∣ a) :
    (∏ p ∈ S,p) ∣ a := by
  induction S using Finset.induction_on with
  | empty => simp
  | @insert p S hn ih =>
    rw [Finset.prod_insert hn]
    obtain ⟨hp,hd⟩ := h p (Finset.mem_insert_self _ _)
    have hs (q : ℕ) (hq : q ∈ S) := h q (Finset.mem_insert_of_mem hq)
    have hc : p.Coprime (∏ q ∈ S,q) := Nat.Coprime.prod_right fun q hq =>
      (Nat.coprime_primes hp (hs q hq).1).mpr (by rintro rfl; contradiction)
    exact hc.mul_dvd_of_dvd_of_dvd hd (ih hs)

theorem fiber_card (h : ∀ p ∈ S, p.Prime ∧ p ≤ l+1 ∧ g ∣ p-1) :
    S.card ≤ l/g := by
  have hg (p : ℕ) (hp : p ∈ S) := Nat.div_mul_cancel (h p hp).2.2
  have hh : S.card ≤ (Finset.Icc 1 (l/g)).card := by
    apply Finset.card_le_card_of_injOn (fun p => (p-1)/g)
    · intro p hp
      have := (h p hp).1.two_le
      have h' := (h p hp).2.1
      refine Finset.mem_Icc.mpr ⟨?_,Nat.div_le_div_right (by omega)⟩
      have hl := hg p hp
      by_contra! hn
      rw [show (p-1)/g = 0 from Nat.eq_zero_of_le_zero (Nat.le_of_lt_succ hn), zero_mul] at hl
      omega
    · intro p hp q hq he
      have heq := congrArg (· * g) (show (p-1)/g=(q-1)/g from he)
      rw [hg p hp,hg q hq] at heq
      have := (h p hp).1.two_le
      have := (h q hq).1.two_le
      omega
  simpa using hh

/-- Small indices cost bits of the base. Large indices limit the number
    of primes in the same progression. -/
theorem fiber_bound (ht : t < r) (hg : 1 ≤ g)
    (hs : ∀ p ∈ S, p.Prime ∧ p ≤ l+1 ∧ g ∣ p-1 ∧ (p=2 ∨ r^g ≡ t^g [MOD p])) :
    (∏ p ∈ S,p) ≤ 2^Nat.sqrt ((bits r + 1)*bits (l+1)*l) := by
  have hh := Nat.pow_lt_pow_left ht (by omega : g ≠ 0)
  have hd : (∏ p ∈ S,p) ∣ 2*(r^g-t^g) := by
    apply product_dvd
    intro p hp
    refine ⟨(hs p hp).1,?_⟩
    rcases (hs p hp).2.2.2 with rfl|he
    · exact dvd_mul_right _ _
    exact dvd_mul_of_dvd_right ((Nat.modEq_iff_dvd' hh.le).mp he.symm) _
  have small : (∏ p ∈ S,p) ≤ 2^((bits r+1)*g) := by
    apply (Nat.le_of_dvd (by omega) hd).trans
    rw [pow_mul,pow_succ]
    have hu : r ≤ 2^bits r := (Nat.lt_pow_succ_log_self (by decide) _).le
    apply (Nat.mul_le_mul_left 2 ((Nat.sub_le _ _).trans (Nat.pow_le_pow_left hu g))).trans
    rw [mul_pow,Nat.mul_comm]
    exact Nat.mul_le_mul_left _ (Nat.le_self_pow (by omega) _)
  have big : (∏ p ∈ S,p) ≤ 2^(bits (l+1)*(l/g)) := by
    rw [pow_mul]
    exact (Finset.prod_le_pow_card S (fun p => p) (2^bits (l+1)) (fun p hp =>
      (hs p hp).2.1.trans (Nat.lt_pow_succ_log_self (by decide) _).le)).trans
      (Nat.pow_le_pow_right (Nat.two_pow_pos _) (fiber_card
        (fun p hp => ⟨(hs p hp).1,(hs p hp).2.1,(hs p hp).2.2.1⟩)))
  have he : min ((bits r+1)*g) (bits (l+1)*(l/g)) ≤ Nat.sqrt ((bits r+1)*bits (l+1)*l) := by
    apply Nat.le_sqrt.mpr
    apply (Nat.mul_le_mul (min_le_left _ _) (min_le_right _ _)).trans
    rw [show (bits r+1)*g*(bits (l+1)*(l/g)) = (bits r+1)*bits (l+1)*(g*(l/g)) by ac_rfl]
    exact Nat.mul_le_mul_left _ (Nat.mul_div_le _ _)
  apply le_trans _ (Nat.pow_le_pow_right (by decide : 0 < 2) he)
  rcases le_total ((bits r+1)*g) (bits (l+1)*(l/g)) with h|h
  · rwa [min_eq_left h]
  rwa [min_eq_right h]

theorem finite (hz : 1 ≤ z) (ht : t < r) (hl : 1 ≤ l)
    (hs : ∀ p ∈ S, p.Prime ∧ p ≤ l+1 ∧ (p=2 ∨ r^z ≡ t^z [MOD p]))
    (hb : l ≤ 2*Nat.log 2 (∏ p ∈ S,p)) :
    l ≤ 4*(bits r+1)*bits (l+1)*z.divisors.card^2 := by
  let R := (bits r+1)*bits (l+1)*l
  have hm (p : ℕ) (_hp : p ∈ S) : index z p ∈ z.divisors :=
    Nat.mem_divisors.mpr ⟨Nat.gcd_dvd_left _ _,by omega⟩
  have hp : (∏ p ∈ S,p) ≤ (2^Nat.sqrt R)^z.divisors.card := by
    rw [← Finset.prod_fiberwise_of_maps_to hm (fun p => p)]
    apply Finset.prod_le_pow_card
    intro g hg
    apply fiber_bound ht (Nat.pos_of_dvd_of_pos (Nat.mem_divisors.mp hg).1 hz)
    intro p h
    obtain ⟨hh,rfl⟩ := Finset.mem_filter.mp h
    obtain ⟨hp,hl,hc⟩ := hs p hh
    exact ⟨hp,hl,Nat.gcd_dvd_right _ _,hc.imp_right (shrink hp hz)⟩
  rw [← pow_mul] at hp
  have he := Nat.log_mono_right (b:=2) hp
  rw [Nat.log_pow (by decide : 1 < 2)] at he
  apply Nat.le_of_mul_le_mul_right _ hl
  have hh := Nat.pow_le_pow_left (hb.trans (Nat.mul_le_mul_left 2 he)) 2
  rw [sq] at hh
  apply hh.trans
  rw [mul_pow,mul_pow, sq (Nat.sqrt R)]
  apply (Nat.mul_le_mul_left (2^2) (Nat.mul_le_mul_right _ (Nat.sqrt_le R))).trans
  unfold R
  exact le_of_eq (by ring)

open OrbitChain.Spacing.Density OrbitChain.Contact.SingleJump

/-- All odd full-order primes through l+1 see the value 1. -/
def UnitAt (l d : ℕ) : Prop :=
  ∀ p : ℕ, p.Prime → 2 < p → p ≤ l+1 → Sweep p → d ≡ 1 [MOD p]

theorem edge {a c x y d : ℕ} (hx : x=1 ∨ Pure a x) (hy : Pure c y)
    (hd : 2 ≤ d) (he : y = 2*d*(1+2^a*(x-1))-1)
    (ha : l ≤ a) (hc : l ≤ c) : UnitAt l d := by
  intro p hp ho hl hf
  have h1 : p ∣ x-1 := by
    rcases hx with rfl|hx
    · simp
    exact sweep_dvd hp.one_lt (by have := fermat hx;omega) hf (by omega) hx.2
  have h2 := sweep_dvd hp.one_lt (show p < y by have := fermat hy;omega)
    hf (by omega : p ≤ c+2) hy.2
  have h3 : Across (1+2^a*(x-1)) 1 d y := by rw [he];exact Across.start hd
  obtain ⟨u,_,_,hu,hdv⟩ := Spacing.jump (by omega) h3
    (by simpa using dvd_mul_of_dvd_right h1 (2^a) : p ∣ 1+2^a*(x-1)-1) h2
  rw [hu rfl] at hdv
  exact ((Nat.modEq_iff_dvd' (show 1 ≤ d by omega)).mpr
    ((hp.dvd_mul.mp hdv).resolve_left (fun h => ho.not_ge (Nat.le_of_dvd (by decide) h)))).symm

theorem product {ds : List ℕ} (h : ∀ d ∈ ds, UnitAt l d) : UnitAt l ds.prod := by
  induction ds with
  | nil => exact fun _ _ _ _ _ => Nat.ModEq.refl _
  | cons d ds ih =>
    intro p hp ho hl hf
    have hu := h d (by simp) p hp ho hl hf
    have hv := ih (fun a ha => h a (by simp [ha])) p hp ho hl hf
    simpa using hu.mul hv

theorem ratio {a b : ℕ} (ha : UnitAt l a) (hb : UnitAt l b)
    (he : a*t^z = b*r^z) {p : ℕ} (hp : p.Prime) (hl : p ≤ l+1) (hs : Sweep p) :
    p=2 ∨ r^z ≡ t^z [MOD p] := by
  by_cases ho : 2 < p
  · right
    have hx := (ha p hp ho hl hs).mul_right (t^z)
    have hy := (hb p hp ho hl hs).mul_right (r^z)
    rw [he,one_mul] at hx
    rw [one_mul] at hy
    exact hy.symm.trans hx
  exact Or.inl (by have := hp.two_le;omega)

theorem estimate (hr : Rate (13/7)) :
    ∃ N : ℕ, ∀ {l a b r t z : ℕ}, N ≤ l → 1 ≤ z → t < r →
    UnitAt l a → UnitAt l b → a*t^z = b*r^z →
    l ≤ 4*(bits r+1)*bits (l+1)*z.divisors.card^2 := by
  obtain ⟨N,hN⟩ := hr
  refine ⟨N+1,?_⟩
  intro l a b r t z hl hz ht ha hb he
  obtain ⟨S,hS,hb'⟩ := hN l (by omega)
  have hh : (l:ℚ) ≤ 2*(Nat.log 2 (∏ p ∈ S,p) : ℚ) := by
    linarith [Nat.cast_nonneg (α:=ℚ) (Nat.log 2 (∏ p ∈ S,p))]
  exact finite (S:=S) hz ht (by omega)
    (fun p hp => ⟨(hS p hp).1,(hS p hp).2.1,
      ratio ha hb he (hS p hp).1 (hS p hp).2.1 (hS p hp).2.2⟩)
    (by exact_mod_cast hh)

theorem powers (hr : Rate (13/7)) (k : ℕ) :
    ∃ C : ℕ, ∀ {l a b r t z : ℕ}, 1 ≤ z → t < r →
    UnitAt l a → UnitAt l b → a*t^z = b*r^z →
    l^k ≤ C*(bits r+1)^(k+1)*z := by
  obtain ⟨N,hN⟩ := estimate hr
  obtain ⟨A,_,hA⟩ := poly_bound (k+1)
  obtain ⟨B,hB⟩ := tau_bound (2*(k+1))
  let C := 4^(k+1)*(A*2)*B
  refine ⟨max C ((N+1)^k),?_⟩
  intro l a b r t z hz ht ha hb he
  by_cases hl : l ≤ N
  · apply (Nat.pow_le_pow_left (by omega : l ≤ N+1) _).trans
    exact (le_max_right _ _).trans ((Nat.le_mul_of_pos_right _ (by positivity)).trans
      (Nat.le_mul_of_pos_right _ hz))
  have hv : bits (l+1)^(k+1) ≤ A*(2*l) :=
    (hA _).trans (Nat.mul_le_mul_left A
      ((Nat.pow_log_le_self _ (by omega : l+1 ≠ 0)).trans (by omega)))
  have hh := Nat.pow_le_pow_left (hN (by omega) hz ht ha hb he) (k+1)
  rw [pow_succ l,mul_pow,mul_pow,mul_pow,← pow_mul] at hh
  apply Nat.le_of_mul_le_mul_right _ (by omega : 0 < l)
  apply (hh.trans (Nat.mul_le_mul (Nat.mul_le_mul_left _ hv) (hB z hz))).trans
  apply le_trans _ (Nat.mul_le_mul_right l (Nat.mul_le_mul_right z
    (Nat.mul_le_mul_right ((bits r+1)^(k+1)) (le_max_left C ((N+1)^k)))))
  unfold C
  exact le_of_eq (by ring)

variable {m s b P A n : ℕ} {L X : ℕ → ℕ} {E : ℕ → ℕ → ℕ}

theorem run_unit (hr : Runs n L X E) {i : ℕ} (hi : i < n) :
    UnitAt (min (L i) (L (i+1))) (E i (i+1)) :=
  edge (Or.inr (hr.pure i hi.le)) (hr.pure _ hi) (hr.link i hi).1
    (hr.link i hi).2 (min_le_left _ _) (min_le_right _ _)

def charge (k l r : ℕ) := l^k / (bits r+1)^k

theorem path (hr : Rate (13/7)) (k : ℕ) :
    ∃ B : ℕ, ∀ {n : ℕ} {L X : ℕ → ℕ} {E : ℕ → ℕ → ℕ},
      Runs n L X E → E 0 0 = 1 → ∀ R : ℕ → ℕ,
      (∀ i < n, ∃ z ≥ 1, E i (i+1) = R i ^ z) →
      (∑ i ∈ Finset.range n, charge k (min (L i) (L (i+1))) (R i)) ≤
        B * Nat.log 2 (E 0 n) := by
  obtain ⟨C,hC⟩ := powers hr k
  refine ⟨C*3,?_⟩
  intro n L X E h h0 R hR
  have step (i : ℕ) (hi : i < n) :
      charge k (min (L i) (L (i+1))) (R i) ≤ C*3*Nat.log 2 (E i (i+1)) := by
    obtain ⟨z,hz,he⟩ := hR i hi
    have hd := (h.link i hi).1
    have h2 : 2 ≤ R i := by
      by_contra! hsmall
      have hh := Nat.pow_le_pow_left (show R i ≤ 1 by omega) z
      rw [one_pow] at hh
      omega
    let l := min (L i) (L (i+1))
    have hu : UnitAt l 1 := fun _ _ _ _ _ => Nat.ModEq.refl _
    have hb := hC hz (show 1 < R i from h2) (run_unit h hi) hu (by simpa using he)
    have hl : 1 ≤ Nat.log 2 (R i) := Nat.le_log_of_pow_le (by decide) h2
    have hx : Nat.log 2 (R i) * z ≤ Nat.log 2 (E i (i+1)) := by
      apply Nat.le_log_of_pow_le (by decide)
      rw [pow_mul,he]
      exact Nat.pow_le_pow_left (Nat.pow_log_le_self _ (by omega)) _
    have hy : (bits (R i)+1)*z ≤ 3*Nat.log 2 (E i (i+1)) := by
      apply le_trans _ (Nat.mul_le_mul_left 3 hx)
      rw [← Nat.mul_assoc]
      exact Nat.mul_le_mul_right _ (by unfold bits;omega)
    unfold charge
    apply Nat.le_of_mul_le_mul_right _ (by positivity : 0 < (bits (R i)+1)^k)
    apply (le_trans (le_of_eq (Nat.mul_comm _ _)) (Nat.mul_div_le _ _)).trans
    apply hb.trans
    apply le_trans _ (le_trans (Nat.mul_le_mul_left (C*(bits (R i)+1)^k) hy) _)
    · exact le_of_eq (by ring)
    exact le_of_eq (by ring)
  suffices hh : ∀ j ≤ n, (∑ i ∈ Finset.range j, charge k (min (L i) (L (i+1))) (R i)) ≤
      C*3*Nat.log 2 (E 0 j) from hh n le_rfl
  intro j hj
  induction j with
  | zero => simp
  | succ j ih =>
    have he : E 0 (j+1) = E 0 j * E j (j+1) := by
      by_cases hjz : j=0
      · simp [hjz,h0]
      exact h.mult 0 j _ (by omega) (by omega) hj
    have hp : 0 < E 0 j := by
      by_cases hjz : j=0
      · simp [hjz,h0]
      have := (affine (by omega) (connect h (by omega : 0 < j) (by omega))).2.1
      omega
    have hv := Tree.log_prod hp (show 0 < E j (j+1) by have := (h.link j hj).1;omega)
    rw [Finset.sum_range_succ,he]
    apply (Nat.add_le_add (ih (by omega)) (step j hj)).trans
    rw [← Nat.mul_add]
    exact Nat.mul_le_mul_left _ hv

/-- All choices of perfect-power presentations are permitted on the
    same path. The trivial presentation d = d^1 is always available. -/
theorem miss (hr : Rate (13/7)) (k : ℕ) :
    ∃ B : ℕ, ∀ {m s b P A : ℕ}, 2 ≤ m → Uncovered (2^m) (2^m) s b P A →
    ∃ (n : ℕ) (L X : ℕ → ℕ) (E : ℕ → ℕ → ℕ), Runs n L X E ∧
      X 0 = b ∧ s = n + totals L n ∧ Nat.gcd P A * (2^s*E 0 n) = P ∧
      ∀ R : ℕ → ℕ, (∀ i < n, ∃ z ≥ 1, E i (i+1) = R i ^ z) →
      (∑ i ∈ Finset.range n, charge k (min (L i) (L (i+1))) (R i)) ≤ B*(m-2*s) := by
  obtain ⟨B,hB⟩ := path hr k
  refine ⟨B,?_⟩
  intro m s b P A hm h
  obtain ⟨n,L,X,E,hR,h0,hx,hs,he,_⟩ := JumpProfile.pack hm h
  refine ⟨n,L,X,E,hR,hx,hs,he,?_⟩
  intro R hrep
  apply (hB hR h0 R hrep).trans
  apply Nat.mul_le_mul_left
  have hg := Nat.gcd_pos_of_pos_left A ((Nat.two_pow_pos s).trans_le h.1)
  have he' : E 0 n ≠ 0 := by
    intro hz
    rw [hz,mul_zero,mul_zero] at he
    have := (Nat.two_pow_pos s).trans_le h.1
    omega
  have hd := (Nat.mul_le_mul_left (2^s) (Nat.pow_log_le_self 2 he')).trans
    ((Nat.le_mul_of_pos_left _ hg).trans he.le)
  have hb := (Nat.mul_le_mul_left (2^s) hd).trans_lt h.2.1
  rw [← pow_add,← pow_add] at hb
  have := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp hb
  omega

theorem of_source (h : Artin.Source) (k : ℕ) :
    ∃ B : ℕ, ∀ {m s b P A : ℕ}, 2 ≤ m → Uncovered (2^m) (2^m) s b P A →
    ∃ (n : ℕ) (L X : ℕ → ℕ) (E : ℕ → ℕ → ℕ), Runs n L X E ∧
      X 0 = b ∧ s = n + totals L n ∧ Nat.gcd P A * (2^s*E 0 n) = P ∧
      ∀ R : ℕ → ℕ, (∀ i < n, ∃ z ≥ 1, E i (i+1) = R i ^ z) →
      (∑ i ∈ Finset.range n, charge k (min (L i) (L (i+1))) (R i)) ≤ B*(m-2*s) :=
  miss (Artin.rate_of_source h) k

#print axioms shrink
#print axioms product_dvd
#print axioms fiber_card
#print axioms fiber_bound
#print axioms finite
#print axioms edge
#print axioms product
#print axioms ratio
#print axioms estimate
#print axioms powers
#print axioms run_unit
#print axioms path
#print axioms miss
#print axioms of_source

end OrbitChain.Spacing.PowerFiber
