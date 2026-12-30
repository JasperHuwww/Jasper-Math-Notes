import OrbitBridgeCount
import Mathlib.Data.Nat.Factorization.Basic

/- A converse to projection_rough for arbitrary positive D and finite R. -/
namespace OrbitChain.Projection

variable {D M p e d b x : ℕ} {R : Finset ℕ}

def Tests (D M : ℕ) (R : Finset ℕ) : Prop :=
  ∀ (q : ℕ), 0 < q → (∀ p ∈ q.primeFactors, p ≤ M) → ∀ I ⊆ R,
    let H := I.image (fun x => Nat.gcd (Nat.gcd D x) q)
    let V := (Finset.range q).filter (fun a => Nat.gcd a q ∈ H)
    (I.image (fun x => x % q)).card ≤ V.card ∧
    ∀ j : ℕ, (2*j+1)*I.card ≤
      (∑ x ∈ I, (I.filter fun y => y % q = x % q).card) + j*(j+1)*V.card

def Thin (D M : ℕ) (R : Finset ℕ) : Prop :=
  ∀ p : ℕ, p.Prime → p ≤ M → ∀ e d : ℕ, D = p^e*d → ¬ p ∣ d →
    ((R.filter fun x => p^e ∣ x).image (fun x => x % (p^e*p))).card < p

def Avoid (D M b : ℕ) (R : Finset ℕ) : Prop :=
  ∀ x ∈ R, ∀ p : ℕ, p.Prime → p ≤ M → ¬ D*b ≡ x [MOD p*Nat.gcd D x]

def Seed (D M b : ℕ) (R : Finset ℕ) : Prop :=
  ∀ x ∈ R, ∃ u : ℕ, Rough M u ∧ Nat.gcd D x * u + x = D*b

theorem thin (h : Tests D M R) : Thin D M R := by
  intro p hp hM e d he hd
  let t := p^e
  have ht : 0 < t := pow_pos hp.pos _
  have hD : t ∣ D := ⟨d,he⟩
  let I := R.filter fun x => t ∣ x
  have hs : ∀ l ∈ (t*p).primeFactors, l ≤ M := by
    unfold t
    rw [← pow_succ,Nat.primeFactors_prime_pow (Nat.succ_ne_zero _) hp]
    simpa using hM
  apply (h (t*p) (Nat.mul_pos ht hp.pos) hs I (Finset.filter_subset _ _)).1.trans_lt
  let H := I.image (fun x => Nat.gcd (Nat.gcd D x) (t*p))
  let V := (Finset.range (t*p)).filter (fun a => Nat.gcd a (t*p) ∈ H)
  have hsub : V ⊆ (Finset.Ico 1 p).image (fun j => t*j) := by
    intro a ha
    obtain ⟨hra,hg⟩ := Finset.mem_filter.mp ha
    obtain ⟨y,hy,hy'⟩ := Finset.mem_image.mp hg
    change Nat.gcd (Nat.gcd D y) (t*p) = Nat.gcd a (t*p) at hy'
    have hta : t ∣ a := by
      apply dvd_trans _ (Nat.gcd_dvd_left a (t*p))
      rw [← hy']
      exact Nat.dvd_gcd (Nat.dvd_gcd hD (Finset.mem_filter.mp hy).2) (dvd_mul_right _ _)
    have hne : a ≠ 0 := by
      intro hz
      have hh : Nat.gcd a (t*p) ∣ D := by
        rw [← hy']
        exact (Nat.gcd_dvd_left _ _).trans (Nat.gcd_dvd_left _ _)
      rw [hz,Nat.gcd_zero_left,he] at hh
      exact hd (Nat.dvd_of_mul_dvd_mul_left ht hh)
    obtain ⟨j,rfl⟩ := hta
    have hj : 0 < j := Nat.pos_of_ne_zero fun he => hne (by rw [he,Nat.mul_zero])
    exact Finset.mem_image.mpr ⟨j, Finset.mem_Ico.mpr
      ⟨hj,Nat.lt_of_mul_lt_mul_left (Finset.mem_range.mp hra)⟩,rfl⟩
  apply ((Finset.card_le_card hsub).trans Finset.card_image_le).trans_lt
  rw [Nat.card_Ico]
  have := hp.pos
  omega

theorem lift_hit (hD : 0 < D) (hp : p.Prime) (he : D = p^e*d)
    (h : D*b ≡ x [MOD p*Nat.gcd D x]) :
    p^e ∣ x ∧ D*b ≡ x [MOD p^e*p] := by
  let g := Nat.gcd D x
  obtain ⟨k,hk⟩ := Nat.gcd_dvd_left D x
  change D = g*k at hk
  have hng : ¬ p ∣ k := by
    intro hpk
    have hpg : p*g ∣ D := by
      rw [hk,Nat.mul_comm p g]
      exact Nat.mul_dvd_mul_left _ hpk
    have hpx : p*g ∣ x := (h.dvd_iff (dvd_refl _)).mp (dvd_mul_of_dvd_left hpg _)
    have hpg' : p*g ∣ g := Nat.dvd_gcd hpg hpx
    have hg : 0 < g := Nat.gcd_pos_of_pos_left _ hD
    exact hp.not_dvd_one (Nat.dvd_of_mul_dvd_mul_right hg (by rwa [one_mul]))
  have htg : p^e ∣ g := by
    apply ((hp.coprime_iff_not_dvd.mpr hng).pow_left e).dvd_of_dvd_mul_right
    rw [← hk,he]
    exact dvd_mul_right _ _
  refine ⟨htg.trans (Nat.gcd_dvd_right _ _),h.of_dvd ?_⟩
  rw [Nat.mul_comm (p^e)]
  exact Nat.mul_dvd_mul_left _ htg

theorem local_choice (hD : 0 < D) (h : Thin D M R) (hp : p.Prime) (hl : p ≤ M) :
    ∃ r : ℕ, ∀ b : ℕ, b ≡ r [MOD p] → ∀ x ∈ R, ¬ D*b ≡ x [MOD p*Nat.gcd D x] := by
  obtain ⟨e,d,hd,he⟩ := Nat.exists_eq_pow_mul_and_not_dvd hD.ne' p hp.ne_one
  let f := fun i : ℕ => D*i % (p^e*p)
  have hi : Set.InjOn f (↑(Finset.range p) : Set ℕ) := by
    intro i hi j hj hij
    change D*i ≡ D*j [MOD p^e*p] at hij
    rw [he,Nat.mul_assoc,Nat.mul_assoc] at hij
    have hh := Nat.ModEq.mul_left_cancel' (pow_pos hp.pos e).ne' hij
    have htt := Nat.ModEq.cancel_left_of_coprime (hp.coprime_iff_not_dvd.mpr hd) hh
    exact htt.eq_of_lt_of_lt (Finset.mem_range.mp hi) (Finset.mem_range.mp hj)
  have hh := h p hp hl e d he hd
  have hc : ((Finset.range p).image f).card = p := by
    rw [Finset.card_image_iff.mpr hi,Finset.card_range]
  obtain ⟨u,hu,hnot⟩ := Finset.exists_mem_notMem_of_card_lt_card (hh.trans_eq hc.symm)
  obtain ⟨r,_,rfl⟩ := Finset.mem_image.mp hu
  refine ⟨r,?_⟩
  intro b hb x hx heq
  obtain ⟨hdiv,hhit⟩ := lift_hit hD hp he heq
  have ht : D*b ≡ D*r [MOD p^e*p] := by
    rw [he,Nat.mul_assoc,Nat.mul_assoc]
    exact (hb.mul_left d).mul_left' _
  exact hnot (Finset.mem_image.mpr ⟨x,Finset.mem_filter.mpr ⟨hx,hdiv⟩,hhit.symm.trans ht⟩)

theorem choose (hD : 0 < D) (h : Thin D M R) (N : ℕ) :
    ∃ b ≥ N, Avoid D M b R := by
  let S := Nat.primesLE M
  classical
  have hloc : ∀ p ∈ S, ∃ r : ℕ, ∀ b : ℕ, b ≡ r [MOD p] →
      ∀ x ∈ R, ¬ D*b ≡ x [MOD p*Nat.gcd D x] := by
    intro p hp
    obtain ⟨hl,hp'⟩ := Nat.mem_primesLE.mp hp
    exact local_choice hD h hp' hl
  let f := fun p => if h : p ∈ S then (hloc p h).choose else 0
  have hp (p : ℕ) (h : p ∈ S) := (Nat.mem_primesLE.mp h).2
  obtain ⟨t,ht⟩ := Nat.chineseRemainderOfFinset f id S (fun p h => (hp p h).ne_zero)
    (fun p h q k hn => (Nat.coprime_primes (hp p h) (hp q k)).mpr hn)
  refine ⟨t + Bridge.wheel M * N,?_,?_⟩
  · have := Nat.le_mul_of_pos_left N (Bridge.wheel_pos M)
    omega
  intro x hx p hpr hl
  have hm : p ∈ S := Nat.mem_primesLE.mpr ⟨hl,hpr⟩
  refine (hloc p hm).choose_spec _ ?_ x hx
  have h1 := Nat.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_left (Bridge.wheel_dvd hpr hl) N)
  have h2 : t ≡ f p [MOD p] := ht p hm
  simpa only [add_zero,f,dite_eq_left hm] using h2.add h1

theorem seed (h : Avoid D M b R) (hb : ∀ x ∈ R, x ≤ D*b) :
    Seed D M b R := by
  intro x hx
  have hd : Nat.gcd D x ∣ D*b-x :=
    Nat.dvd_sub (dvd_mul_of_dvd_left (Nat.gcd_dvd_left _ _) _) (Nat.gcd_dvd_right _ _)
  obtain ⟨u,hu⟩ := hd
  refine ⟨u,?_,by have := hb x hx;omega⟩
  intro p hp hl hd
  apply h _ hx _ hp hl
  apply Nat.ModEq.symm
  apply (Nat.modEq_iff_dvd' (hb x hx)).mpr
  rw [hu,Nat.mul_comm p]
  exact Nat.mul_dvd_mul_left _ hd

theorem tests_of_seed (h : Seed D M b R) : Tests D M R := by
  intro q hq hs I hI
  exact projection_rough (b := b) hq hs (fun x hx => h _ (hI hx))

theorem realization (hD : 0 < D) (h : Thin D M R) (N : ℕ) :
    ∃ b ≥ N, Seed D M b R := by
  obtain ⟨b,hb,h⟩ := choose hD h (max N (R.sup id))
  refine ⟨b,(le_max_left _ _).trans hb,seed h ?_⟩
  intro x hx
  have hx' : x ≤ R.sup id := Finset.le_sup (f := id) hx
  exact hx'.trans (((le_max_right _ _).trans hb).trans (Nat.le_mul_of_pos_left _ hD))

theorem tests_iff_thin (hD : 0 < D) : Tests D M R ↔ Thin D M R := by
  refine ⟨thin,fun h => ?_⟩
  obtain ⟨_,_,hs⟩ := realization hD h 0
  exact tests_of_seed hs

theorem tests_iff_seed (hD : 0 < D) :
    Tests D M R ↔ ∀ N : ℕ, ∃ b ≥ N, Seed D M b R := by
  refine ⟨fun h => realization hD (thin h),fun h => ?_⟩
  obtain ⟨_,_,hs⟩ := h 0
  exact tests_of_seed hs

theorem thin_card (h : Thin D (min M R.card) R) : Thin D M R := by
  intro p hp hle e d he hd
  rcases le_or_gt p R.card with hl|hl
  · exact h p hp (le_min hle hl) e d he hd
  exact (Finset.card_image_le.trans (Finset.card_filter_le _ _)).trans_lt hl

theorem tests_iff_small (hD : 0 < D) :
    Tests D M R ↔ Thin D (min M R.card) R := by
  rw [tests_iff_thin hD]
  exact ⟨fun h p hp hl => h _ hp (hl.trans (min_le_left _ _)),thin_card⟩

theorem stabilize (hD : 0 < D) (hc : R.card ≤ M) :
    Tests D M R ↔ Tests D R.card R := by
  rw [tests_iff_small hD,min_eq_right hc,tests_iff_thin hD]

theorem uncovered_iff (L M s b D A : ℕ) : Uncovered L M s b D A ↔
  let h := fun x => Nat.gcd D x
  let f := fun x => x - h x
  let R := (Finset.Iic s).image (fun i => f^[i] A)
  2^s ≤ D ∧ 2^s*D < M ∧ A < D ∧
  f^[s] A = 0 ∧ R.card = s+1 ∧ (∑ x ∈ R, h x) = D+A ∧
  (∀ x ∈ R, ∀ y ∈ R, x < y →
     2*h y ∣ h x ∧ y-x < h x ∧ Nat.gcd (h x) (y-x) = h y) ∧
  Thin D (min M R.card) R ∧
  b.Prime ∧ M < b ∧ D*b < M^2+M ∧ D*b - A < M^2 ∧ ¬ Covered D L b R := by
  let R := (Finset.Iic s).image (fun i => (fun x => x-Nat.gcd D x)^[i] A)
  by_cases hd : 0 < D
  · have hh := tests_iff_small (M := M) (R := R) hd
    unfold Tests at hh
    unfold Uncovered
    dsimp only
    rw [hh]
  · have hn : ¬ 2^s ≤ D := by have := Nat.two_pow_pos s;omega
    simp only [Uncovered,hn,false_and]

theorem automatic {L : ℕ} (hD : 0 < D) (hp : b.Prime) (hb : M < b)
    (hx : ∀ x ∈ R, x ≤ D*b) (hl : min M R.card ≤ L) (hn : ¬ Covered D L b R) :
    Tests D M R := by
  apply (tests_iff_small hD).mpr
  apply thin
  apply tests_of_seed (b := b)
  apply seed _ hx
  intro x hr p hpr hle hhit
  by_cases hz : x = 0
  · subst x
    rw [Nat.gcd_zero_right] at hhit
    have hh := Nat.modEq_zero_iff_dvd.mp hhit
    rw [Nat.mul_comm p] at hh
    have hpb := Nat.dvd_of_mul_dvd_mul_left hD hh
    have := (Nat.prime_dvd_prime_iff_eq hpr hp).mp hpb
    have := hle.trans (min_le_left _ _)
    omega
  · exact hn ⟨x,Finset.mem_erase.mpr ⟨hz,hr⟩,p,
      Nat.mem_primesLE.mpr ⟨hle.trans hl,hpr⟩,hhit⟩

theorem point_bound (D A i : ℕ) : (fun x => x-Nat.gcd D x)^[i] A ≤ A := by
  induction i with
  | zero => exact le_rfl
  | succ i ih =>
    rw [Function.iterate_succ_apply']
    exact (Nat.sub_le _ _).trans ih

theorem drop_tests (L M s b D A : ℕ) (hl : min M (s+1) ≤ L) :
    Uncovered L M s b D A ↔
  let h := fun x => Nat.gcd D x
  let f := fun x => x - h x
  let R := (Finset.Iic s).image (fun i => f^[i] A)
  2^s ≤ D ∧ 2^s*D < M ∧ A < D ∧
  f^[s] A = 0 ∧ R.card = s+1 ∧ (∑ x ∈ R, h x) = D+A ∧
  (∀ x ∈ R, ∀ y ∈ R, x < y →
     2*h y ∣ h x ∧ y-x < h x ∧ Nat.gcd (h x) (y-x) = h y) ∧
  b.Prime ∧ M < b ∧ D*b < M^2+M ∧ D*b - A < M^2 ∧ ¬ Covered D L b R := by
  let R := (Finset.Iic s).image (fun i => (fun x => x-Nat.gcd D x)^[i] A)
  constructor
  · rintro ⟨h1,h2,h3,h4,h5,h6,h7,_,ht⟩
    exact ⟨h1,h2,h3,h4,h5,h6,h7,ht⟩
  rintro ⟨h1,h2,h3,h4,h5,h6,h7,hp,hb,hb',ht,hn⟩
  refine ⟨h1,h2,h3,h4,h5,h6,h7,?_,hp,hb,hb',ht,hn⟩
  have hc : R.card = s+1 := h5
  apply automatic (R := R) ((Nat.two_pow_pos s).trans_le h1) hp hb _ (by rwa [hc]) hn
  intro x hx
  obtain ⟨i,_,rfl⟩ := Finset.mem_image.mp hx
  exact (point_bound D A i).trans (h3.le.trans (Nat.le_mul_of_pos_right _ hp.pos))

/-- Any failed projection gives a prime hit with cutoff at most the
    number of points, even when the failed test uses a large modulus. -/
theorem cover_of_failure (hD : 0 < D) (hp : b.Prime) (hb : M < b)
    (hx : ∀ x ∈ R, x ≤ D*b) (hf : ¬ Tests D M R) :
    Covered D (min M R.card) b R := by
  by_contra hn
  exact hf (automatic hD hp hb hx le_rfl hn)

#print axioms thin
#print axioms lift_hit
#print axioms local_choice
#print axioms choose
#print axioms seed
#print axioms tests_of_seed
#print axioms realization
#print axioms tests_iff_thin
#print axioms tests_iff_seed
#print axioms thin_card
#print axioms tests_iff_small
#print axioms stabilize
#print axioms uncovered_iff
#print axioms automatic
#print axioms point_bound
#print axioms drop_tests
#print axioms cover_of_failure

end OrbitChain.Projection
