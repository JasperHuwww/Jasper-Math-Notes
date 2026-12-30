import Mathlib.Data.Nat.PrimeFin
import Mathlib.Data.Nat.MaxPrimeFac
import Mathlib.Data.Nat.ModEq
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Dynamics.FixedPoints.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.GCongr
import Mathlib.NumberTheory.PrimeCounting
import Mathlib.Order.Interval.Finset.Nat

/- Local reduction for L-erdos-p1055, open listing v1.
   All equivalences are unconditional. The asymptotic exclusion itself is open. -/
namespace OrbitChain

def Covered (D M b : ℕ) (R : Finset ℕ) : Prop :=
  ∃ x ∈ R.erase 0, ∃ p ∈ Nat.primesLE M, D*b ≡ x [MOD p*Nat.gcd D x]

def Chain (M s b : ℕ) : Prop :=
  ∃ u a : ℕ → ℕ, u s = b ∧
    (∀ i ≤ s, M < u i ∧ u i < M^2 ∧ (u i).Prime) ∧
    (∀ i < s, 2 ∣ a i ∧ 2 ≤ a i ∧ u i + 1 = a i * u (i+1)) ∧
    2^s * (∏ i ∈ Finset.range s, a i) < M

theorem prime_of_miss {D M b x h u : ℕ} {R : Finset ℕ}
    (miss : ¬ Covered D M b R) (hx : x ∈ R) (hn : x ≠ 0)
    (hh : h = Nat.gcd D x) (eq : h*u + x = D*b)
    (lo : 1 < u) (hi : u < M^2) : u.Prime := by
  by_contra hc
  have ht := Nat.minFac_sq_le_self (by omega : 0 < u) hc
  have hp : u.minFac ≤ M := by
    by_contra! h
    nlinarith
  apply miss
  refine ⟨x, Finset.mem_erase.mpr ⟨hn, hx⟩, u.minFac,
    Nat.mem_primesLE.mpr ⟨hp, Nat.minFac_prime (by omega)⟩, ?_⟩
  apply Nat.ModEq.symm
  apply (Nat.modEq_iff_dvd' (by omega : x ≤ D*b)).mpr
  rw [← hh, ← eq, Nat.add_sub_cancel, Nat.mul_comm h]
  exact mul_dvd_mul (Nat.minFac_dvd u) (dvd_refl h)

theorem chain_of_miss_ratios {M s D A b : ℕ}
    (hD : 0 < D) (hsize : 2^s*D < M) (hA : A < D)
    (hb : b.Prime) (hbM : M < b) (hbound : D*b < M^2+M)
    (htop : D*b - A < M^2) :
    let X := fun i : ℕ => (fun x => x - Nat.gcd D x)^[i] A
    let R := (Finset.Iic s).image X
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    ¬ Covered D M b R →
    ∃ u a : ℕ → ℕ, a = (fun i => Nat.gcd D (X (i+1)) / Nat.gcd D (X i)) ∧
      u 0 = (D*b - A) / Nat.gcd D A ∧ u s = b ∧
      (∀ i ≤ s, M < u i ∧ u i < M^2 ∧ (u i).Prime) ∧
      (∀ i < s, 2 ∣ a i ∧ 2 ≤ a i ∧ u i + 1 = a i * u (i+1)) ∧
      2^s * (∏ i ∈ Finset.range s, a i) < M := by
  intro X R hend hcard hnest miss
  let H := fun i => Nat.gcd D (X i)
  let u := fun i => (D*b - X i) / H i
  let a := fun i => H (i+1) / H i
  have hM : 1 ≤ M := by omega
  have hXM (i : ℕ) : X i ≤ A := by
    induction i with
    | zero => exact le_rfl
    | succ i ih =>
      change (fun x => x - Nat.gcd D x)^[i.succ] A ≤ A
      rw [Function.iterate_succ_apply']
      exact (Nat.sub_le _ _).trans ih
  have hmem (i : ℕ) (hi : i ≤ s) : X i ∈ R :=
    Finset.mem_image.mpr ⟨i, Finset.mem_Iic.mpr hi, rfl⟩
  have hinj : Set.InjOn X (↑(Finset.Iic s) : Set ℕ) :=
    Finset.card_image_iff.mp (by rw [Nat.card_Iic]; exact hcard)
  have hn (i : ℕ) (hi : i < s) : X i ≠ 0 := by
    intro he
    have := hinj (Finset.mem_Iic.mpr hi.le) (Finset.mem_Iic.mpr le_rfl) (he.trans hend.symm)
    omega
  have hpos (i : ℕ) : 0 < H i := Nat.gcd_pos_of_pos_left _ hD
  have hdvd (i : ℕ) : H i ∣ D := Nat.gcd_dvd_left _ _
  have heq (i : ℕ) : H i * u i + X i = D*b := by
    have hle : X i ≤ D*b := (hXM i).trans (hA.le.trans (Nat.le_mul_of_pos_right _ hb.pos))
    have hdiv : H i ∣ D*b - X i :=
      Nat.dvd_sub (dvd_mul_of_dvd_left (hdvd i) b) (Nat.gcd_dvd_right _ _)
    exact (congrArg (· + X i) (Nat.mul_div_cancel' hdiv)).trans (Nat.sub_add_cancel hle)
  have hxstep (i : ℕ) (hi : i < s) : X (i+1) + H i = X i := by
    have hle : H i ≤ X i := Nat.le_of_dvd (Nat.pos_of_ne_zero (hn i hi)) (Nat.gcd_dvd_right _ _)
    change (fun x => x - Nat.gcd D x)^[i.succ] A + H i = X i
    rw [Function.iterate_succ_apply']
    exact Nat.sub_add_cancel hle
  have ha (i : ℕ) (hi : i < s) : H i * a i = H (i+1) ∧ 2 ∣ a i ∧ 2 ≤ a i := by
    have hlt : X (i+1) < X i := by have := hxstep i hi; have := hpos i; omega
    have hd : 2 * H i ∣ H (i+1) := hnest _ (hmem _ hi) _ (hmem _ hi.le) hlt
    rw [Nat.mul_comm] at hd
    have hmul : H i * a i = H (i+1) :=
      Nat.mul_div_cancel' (dvd_trans (dvd_mul_right _ 2) hd)
    have htwo : 2 ∣ a i := Nat.dvd_of_mul_dvd_mul_left (hpos i) (hmul.symm ▸ hd : H i * 2 ∣ H i * a i)
    have hap : 0 < a i := by
      by_contra! h
      rw [Nat.eq_zero_of_le_zero h, Nat.mul_zero] at hmul
      exact (hpos _).ne hmul
    exact ⟨hmul, htwo, Nat.le_of_dvd hap htwo⟩
  have hstep (i : ℕ) (hi : i < s) : u i + 1 = a i * u (i+1) := by
    apply Nat.mul_left_cancel (hpos i)
    rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc, (ha i hi).1]
    have := heq i
    have := heq (i+1)
    have := hxstep i hi
    omega
  have hu : u s = b := by
    have h := heq s
    have hs : H s = D := by simp [H, hend]
    rw [hs, hend, Nat.add_zero] at h
    exact Nat.mul_left_cancel hD h
  have hprod (i : ℕ) (hi : i ≤ s) :
      H 0 * (∏ j ∈ Finset.range i, a j) = H i := by
    induction i with
    | zero => simp
    | succ i ih =>
      rw [Finset.prod_range_succ, ← Nat.mul_assoc, ih (by omega), (ha i hi).1]
  refine ⟨u, a, rfl, rfl, hu, ?_, fun i hi => ⟨(ha i hi).2.1, (ha i hi).2.2, hstep i hi⟩, ?_⟩
  · intro i hi
    have hlo : M < u i := by
      by_contra! h
      have hle := Nat.mul_le_mul (Nat.le_of_dvd hD (hdvd i)) h
      have hdb := Nat.mul_le_mul_left D (show M+1 ≤ b by omega)
      rw [Nat.mul_add, Nat.mul_one] at hdb
      have := heq i
      have := hXM i
      omega
    have hhi : u i < M^2 := by
      have hle := Nat.le_mul_of_pos_left (u i) (hpos i)
      have := heq i
      by_cases h : X i = A
      · omega
      have hlt : X i < A := lt_of_le_of_ne (hXM i) h
      have hd : 2 * H 0 ∣ H i :=
        hnest _ (hmem _ hi) _ (hmem 0 (Nat.zero_le _)) hlt
      have hh := Nat.le_of_dvd (hpos i) hd
      have h2 : 2 ≤ H i := by have := hpos 0; omega
      have := Nat.mul_le_mul_right (u i) h2
      have : M ≤ M^2 := by nlinarith
      omega
    refine ⟨hlo, hhi, ?_⟩
    rcases hi.eq_or_lt with rfl | hi
    · rwa [hu]
    exact prime_of_miss miss (hmem i hi.le) (hn i hi) rfl (heq i) (by omega) hhi
  · have hs : H s = D := by simp [H, hend]
    have hd := Nat.le_mul_of_pos_left (∏ j ∈ Finset.range s, a j) (hpos 0)
    rw [hprod s le_rfl, hs] at hd
    exact lt_of_le_of_lt (Nat.mul_le_mul_left _ hd) hsize

theorem chain_of_miss_at {M s D A b : ℕ}
    (hD : 0 < D) (hsize : 2^s*D < M) (hA : A < D)
    (hb : b.Prime) (hbM : M < b) (hbound : D*b < M^2+M)
    (htop : D*b - A < M^2) :
    let X := fun i : ℕ => (fun x => x - Nat.gcd D x)^[i] A
    let R := (Finset.Iic s).image X
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    ¬ Covered D M b R →
    ∃ u a : ℕ → ℕ, u 0 = (D*b - A) / Nat.gcd D A ∧ u s = b ∧
      (∀ i ≤ s, M < u i ∧ u i < M^2 ∧ (u i).Prime) ∧
      (∀ i < s, 2 ∣ a i ∧ 2 ≤ a i ∧ u i + 1 = a i * u (i+1)) ∧
      2^s * (∏ i ∈ Finset.range s, a i) < M := by
  intro X R hend hcard hnest miss
  obtain ⟨u,a,_,h⟩ := chain_of_miss_ratios hD hsize hA hb hbM hbound htop hend hcard hnest miss
  exact ⟨u,a,h⟩

theorem chain_of_miss {M s D A b : ℕ}
    (hD : 0 < D) (hsize : 2^s*D < M) (hA : A < D)
    (hb : b.Prime) (hbM : M < b) (hbound : D*b < M^2+M)
    (htop : D*b - A < M^2) :
    let X := fun i : ℕ => (fun x => x - Nat.gcd D x)^[i] A
    let R := (Finset.Iic s).image X
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    ¬ Covered D M b R → Chain M s b := by
  intro X R hend hcard hnest miss
  obtain ⟨u,a,_,h⟩ := chain_of_miss_at hD hsize hA hb hbM hbound htop hend hcard hnest miss
  exact ⟨u,a,h⟩

-- The second projection inequality follows from the first for every finite map.
theorem collision_bound (I : Finset ℕ) (g : ℕ → ℕ) (v : ℕ)
    (h : (I.image g).card ≤ v) (j : ℕ) :
    (2*j+1)*I.card ≤
      (∑ x ∈ I, (I.filter fun y => g y = g x).card) + j*(j+1)*v := by
  let B := I.image g
  let c := fun r => (I.filter fun y => g y = r).card
  have hm : ∀ i ∈ I, g i ∈ B := fun i hi => Finset.mem_image_of_mem g hi
  have he : (∑ x ∈ I, c (g x)) = ∑ r ∈ B, c r * c r := by
    rw [← Finset.sum_fiberwise_of_maps_to hm (fun x => c (g x))]
    refine Finset.sum_congr rfl fun r _ => ?_
    calc
      _ = ∑ _x ∈ I.filter (fun y => g y = r), c r := by
        exact Finset.sum_congr rfl fun x hx => congrArg c (Finset.mem_filter.mp hx).2
      _ = c r * c r := by simp [c]
  have hc : I.card = ∑ r ∈ B, c r := Finset.card_eq_sum_card_fiberwise (f := g) hm
  have hp (n : ℕ) : (2*j+1)*n ≤ n*n + j*(j+1) := by
    suffices ((2 : ℤ)*j+1)*n ≤ (n : ℤ)*n + (j : ℤ)*(j+1) by exact_mod_cast this
    rcases Nat.lt_or_ge j n with hlt | hge
    · nlinarith [mul_nonneg (show (0 : ℤ) ≤ n - j by omega)
        (show (0 : ℤ) ≤ n - j - 1 by omega)]
    · nlinarith [mul_nonneg (show (0 : ℤ) ≤ j - n by omega)
        (show (0 : ℤ) ≤ j + 1 - n by omega)]
  change (2*j+1)*I.card ≤ (∑ x ∈ I, c (g x)) + j*(j+1)*v
  rw [hc, he, Finset.mul_sum]
  refine le_trans (Finset.sum_le_sum (s := B) (fun r _ => hp (c r))) ?_
  rw [Finset.sum_add_distrib, Finset.sum_const, smul_eq_mul, Nat.mul_comm B.card]
  exact Nat.add_le_add_left (Nat.mul_le_mul_left _ h) _

def Rough (L v : ℕ) := ∀ p : ℕ, p.Prime → p ≤ L → ¬ p ∣ v

theorem projection_rough {D b M q : ℕ} {I : Finset ℕ}
    (hq : 0 < q) (hs : ∀ p ∈ q.primeFactors, p ≤ M)
    (hf : ∀ x ∈ I, ∃ u : ℕ, Rough M u ∧ Nat.gcd D x * u + x = D*b) :
    let H := I.image (fun x => Nat.gcd (Nat.gcd D x) q)
    let V := (Finset.range q).filter (fun a => Nat.gcd a q ∈ H)
    (I.image (fun x => x % q)).card ≤ V.card ∧
    ∀ j : ℕ, (2*j+1)*I.card ≤
      (∑ x ∈ I, (I.filter fun y => y % q = x % q).card) + j*(j+1)*V.card := by
  intro H V
  let B := I.image (fun x => x % q)
  have hl (y : ℕ) (hy : y ∈ B) : y < q ∧ y ≤ D*b := by
    obtain ⟨x, hx, rfl⟩ := Finset.mem_image.mp hy
    obtain ⟨u, _, he⟩ := hf x hx
    exact ⟨Nat.mod_lt _ hq, (Nat.mod_le x q).trans (by omega)⟩
  have hc : B.card ≤ V.card := by
    apply Finset.card_le_card_of_injOn (fun y => (D*b - y) % q)
    · intro y hy
      have hle := (hl y hy).2
      obtain ⟨x, hx, rfl⟩ := Finset.mem_image.mp hy
      obtain ⟨u, hu, he⟩ := hf x hx
      have hcp : u.Coprime q := Nat.coprime_of_dvd fun p hp hd hdq =>
        hu p hp (hs p (Nat.mem_primeFactors.mpr ⟨hp, hdq, hq.ne'⟩)) hd
      have heq : D*b - x%q ≡ Nat.gcd D x * u [MOD q] := by
        apply Nat.ModEq.add_right_cancel (Nat.mod_modEq x q)
        rw [Nat.sub_add_cancel hle, he]
      refine Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (Nat.mod_lt _ hq), ?_⟩
      refine Finset.mem_image.mpr ⟨x, hx, ?_⟩
      change _ = Nat.gcd ((D*b - x%q) % q) q
      rw [show (D*b - x%q) % q = (Nat.gcd D x * u) % q from heq,
        ← Nat.gcd_rec q _, Nat.gcd_comm q, hcp.gcd_mul_right_cancel]
    · intro y hy z hz he
      have hh : D*b-y ≡ D*b-z [MOD q] := he
      have hyz : y ≡ z [MOD q] := by
        apply Nat.ModEq.add_left_cancel hh
        rw [Nat.sub_add_cancel (hl y hy).2, Nat.sub_add_cancel (hl z hz).2]
      exact hyz.eq_of_lt_of_lt (hl y hy).1 (hl z hz).1
  exact ⟨hc, collision_bound I (fun x => x % q) V.card hc⟩

theorem rough_of_prime {M u : ℕ} (hm : M < u) (hp : u.Prime) : Rough M u :=
  fun _p hpl hl hd => hm.not_ge (((Nat.prime_dvd_prime_iff_eq hpl hp).mp hd) ▸ hl)

theorem projection {D b M q : ℕ} {I : Finset ℕ}
    (hq : 0 < q) (hs : ∀ p ∈ q.primeFactors, p ≤ M)
    (hf : ∀ x ∈ I, ∃ u : ℕ, M < u ∧ u.Prime ∧ Nat.gcd D x * u + x = D*b) :
    let H := I.image (fun x => Nat.gcd (Nat.gcd D x) q)
    let V := (Finset.range q).filter (fun a => Nat.gcd a q ∈ H)
    (I.image (fun x => x % q)).card ≤ V.card ∧
    ∀ j : ℕ, (2*j+1)*I.card ≤
      (∑ x ∈ I, (I.filter fun y => y % q = x % q).card) + j*(j+1)*V.card := by
  refine projection_rough (b := b) hq hs ?_
  intro x hx
  obtain ⟨u, hm, hp, he⟩ := hf x hx
  exact ⟨u, rough_of_prime hm hp, he⟩

-- Complementing a residue modulo a multiple of d preserves its gcd with d.
theorem gcd_complement {d x y : ℕ} (h : d ∣ x+y) :
    Nat.gcd d x = Nat.gcd d y := by
  apply Nat.dvd_antisymm
  · apply Nat.dvd_gcd (Nat.gcd_dvd_left _ _)
    have ht := Nat.dvd_sub ((Nat.gcd_dvd_left d x).trans h) (Nat.gcd_dvd_right d x)
    simpa using ht
  · apply Nat.dvd_gcd (Nat.gcd_dvd_left _ _)
    have ht := Nat.dvd_sub ((Nat.gcd_dvd_left d y).trans h) (Nat.gcd_dvd_right d y)
    simpa using ht

-- Exact conditions of an uncovered instance at fixed scale.
-- Only the cutoff in the final congruence changes. Projections still use M.
def Uncovered (L M s b D A : ℕ) : Prop :=
  let h := fun x => Nat.gcd D x
  let f := fun x => x - h x
  let R := (Finset.Iic s).image (fun i => f^[i] A)
  2^s ≤ D ∧ 2^s*D < M ∧ A < D ∧
  f^[s] A = 0 ∧ R.card = s+1 ∧ (∑ x ∈ R, h x) = D+A ∧
  (∀ x ∈ R, ∀ y ∈ R, x < y →
     2*h y ∣ h x ∧ y-x < h x ∧ Nat.gcd (h x) (y-x) = h y) ∧
  (∀ (q : ℕ), 0 < q → (∀ p ∈ q.primeFactors, p ≤ M) → ∀ I ⊆ R,
    let H := I.image (fun x => Nat.gcd (Nat.gcd D x) q)
    let V := (Finset.range q).filter (fun a => Nat.gcd a q ∈ H)
    (I.image (fun x => x % q)).card ≤ V.card ∧
    ∀ j : ℕ, (2*j+1)*I.card ≤
      (∑ x ∈ I, (I.filter fun y => y % q = x % q).card) + j*(j+1)*V.card) ∧
  b.Prime ∧ M < b ∧ D*b < M^2+M ∧ D*b - A < M^2 ∧ ¬ Covered D L b R

def CutMiss (L M s b : ℕ) : Prop := ∃ D A : ℕ, Uncovered L M s b D A

def Miss (M s b : ℕ) : Prop := CutMiss M M s b

-- The auxiliary sequence v need not lie in the size window. It certifies the
-- projection tests for the same orbit by using a different terminal seed.
theorem exact_of_rough {L M s b : ℕ} (u v a : ℕ → ℕ)
    (hub : u s = b) (hbp : b.Prime) (hbM : M < b) (hu0 : u 0 < M^2)
    (ha : ∀ i < s, 2 ∣ a i ∧ 2 ≤ a i ∧ u i + 1 = a i * u (i+1))
    (hbudget : 2^s * (∏ i ∈ Finset.range s, a i) < M)
    (hcoprime : ∀ i ≤ s, (u i).Coprime (∏ j ∈ Finset.range s, a j))
    (hrough : ∀ i ≤ s, Rough L (u i))
    (hv : ∀ i < s, v i + 1 = a i * v (i+1))
    (hvrough : ∀ i ≤ s, Rough M (v i)) :
    let D := ∏ j ∈ Finset.range s, a j
    let A := D*b-u 0
    Nat.gcd D A = 1 ∧ Uncovered L M s b D A := by
  let H := fun i => ∏ j ∈ Finset.range i, a j
  let D := H s
  let Y := fun i => H i * u i
  let X := fun i => D*b - Y i
  let A := X 0
  have h0 : H 0 = 1 := by simp [H]
  have hnext (i : ℕ) : H (i+1) = H i * a i := Finset.prod_range_succ a i
  have yg (i : ℕ) (hi : i < s) : Y (i+1) = Y i + H i := by
    unfold Y
    rw [hnext, Nat.mul_assoc, ← (ha i hi).2.2, Nat.mul_add, Nat.mul_one]
  have hg (i : ℕ) (hi : i < s) : H i + H i ≤ H (i+1) := by
    rw [hnext, ← Nat.mul_two]
    exact Nat.mul_le_mul_left _ (ha i hi).2.1
  have hl (i : ℕ) (hi : i ≤ s) : 2^i ≤ H i := by
    induction i with
    | zero => simp [h0]
    | succ i ih => rw [pow_succ, hnext]; exact Nat.mul_le_mul (ih (by omega)) (ha i hi).2.1
  have hp (i : ℕ) (hi : i ≤ s) : 0 < H i := lt_of_lt_of_le (by exact Nat.two_pow_pos _) (hl i hi)
  have hn (i j : ℕ) (hij : i < j) (hj : j ≤ s) : 2*H i ∣ H j := by
    induction j, hij using Nat.le_induction with
    | base =>
      rw [hnext, Nat.mul_comm 2]
      exact mul_dvd_mul (dvd_refl _) (ha i hj).1
    | succ j _ ih =>
      rw [hnext]
      exact dvd_mul_of_dvd_left (ih (by omega)) _
  have hd (i j : ℕ) (hij : i ≤ j) (hj : j ≤ s) : H i ∣ H j := by
    rcases hij.eq_or_lt with rfl | h
    · exact dvd_refl _
    exact (dvd_mul_left _ _).trans (hn i j h hj)
  have hy (i j : ℕ) (hij : i ≤ j) (hj : j ≤ s) :
      Y i ≤ Y j ∧ Y j + H i ≤ Y i + H j := by
    induction j, hij using Nat.le_induction with
    | base => exact ⟨le_rfl, le_rfl⟩
    | succ j _ ih =>
      obtain ⟨_, _⟩ := ih (by omega)
      have := yg j hj
      have := hg j hj
      omega
  have hs : Y s = D*b := by simp [Y, hub, D]
  have he (i : ℕ) (hi : i ≤ s) : Y i + X i = D*b := by
    exact Nat.add_sub_of_le ((hy i s hi le_rfl).1.trans_eq hs)
  have hlt (i j : ℕ) (hij : i < j) (hj : j ≤ s) :
      X j < X i ∧ X i - X j < H j := by
    have := he i (by omega)
    have := he j hj
    have := (hy (i+1) j hij hj).1
    have := (hy i j hij.le hj).2
    have := yg i (by omega)
    have := hp i (by omega)
    omega
  have hD : 0 < D := hp s le_rfl
  have hDM : D < M :=
    lt_of_le_of_lt (Nat.le_mul_of_pos_left D (Nat.two_pow_pos s)) hbudget
  have hA : A < D := by
    have h := (hy 0 s (Nat.zero_le _) le_rfl).2
    have := he 0 (Nat.zero_le _)
    change X 0 < H s
    omega
  have gcdX (i : ℕ) (hi : i ≤ s) : Nat.gcd D (X i) = H i := by
    have hcop : (u i).Coprime D := hcoprime i hi
    have hsum : D ∣ Y i + X i := by rw [he i hi]; exact dvd_mul_right _ _
    rw [← gcd_complement hsum, show Y i = H i * u i from rfl, hcop.gcd_mul_right_cancel_right,
      Nat.gcd_eq_right (hd i s hi le_rfl)]
  let f := fun x => x - Nat.gcd D x
  have hstep (i : ℕ) (hi : i < s) : X (i+1) + H i = X i := by
    have := he i hi.le
    have := he (i+1) hi
    have := yg i hi
    omega
  have hit (i : ℕ) (hi : i ≤ s) : f^[i] A = X i := by
    induction i with
    | zero => rfl
    | succ i ih =>
      rw [Function.iterate_succ_apply', ih (by omega)]
      change X i - Nat.gcd D (X i) = X (i+1)
      rw [gcdX i (by omega)]
      have := hstep i hi
      omega
  have inj : Set.InjOn (fun i => f^[i] A) (↑(Finset.Iic s) : Set ℕ) := by
    intro i hi j hj hij
    have hi' := Finset.mem_Iic.mp hi
    have hj' := Finset.mem_Iic.mp hj
    change f^[i] A = f^[j] A at hij
    rw [hit i hi', hit j hj'] at hij
    rcases lt_trichotomy i j with hij' | h | hji
    · exact ((hlt i j hij' hj').1.ne hij.symm).elim
    · exact h
    · exact ((hlt j i hji hi').1.ne hij).elim
  let R := (Finset.Iic s).image (fun i => f^[i] A)
  have hr (x : ℕ) (hx : x ∈ R) : ∃ i ≤ s, X i = x := by
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hx
    exact ⟨i, Finset.mem_Iic.mp hi, (hit i (Finset.mem_Iic.mp hi)).symm⟩
  have haux (i : ℕ) (hi : i ≤ s) : H i * v i + X i = D * v s := by
    have ht (j : ℕ) (hij : i ≤ j) (hj : j ≤ s) : H i*v i + X i = H j*v j + X j := by
      induction j, hij using Nat.le_induction with
      | base => rfl
      | succ j _ ih =>
        rw [ih (by omega), hnext, Nat.mul_assoc, ← hv j hj, Nat.mul_add, Nat.mul_one]
        have := hstep j hj
        omega
    have hend := ht s hi le_rfl
    rwa [show X s = 0 by simp [X, hs], Nat.add_zero] at hend
  have htop : u 0 + A = D*b := by
    have h := he 0 (Nat.zero_le _)
    simpa [Y, h0, A] using h
  change Nat.gcd D (D*b-u 0) = 1 ∧ Uncovered L M s b D (D*b-u 0)
  rw [show D*b-u 0 = A by omega]
  have hg1 : Nat.gcd D A = 1 := (gcdX 0 (Nat.zero_le _)).trans h0
  refine ⟨hg1, hl s le_rfl, hbudget, hA, ?_, ?_, ?_, ?_, ?_, hbp, hbM,
    by omega, by omega, ?_⟩
  · exact (hit s le_rfl).trans (show X s = 0 by simp [X, hs])
  · exact (Finset.card_image_iff.mpr inj).trans (Nat.card_Iic _)
  · change (∑ x ∈ R, Nat.gcd D x) = D+A
    unfold R
    rw [Finset.sum_image inj]
    have hI : Finset.Iic s = Finset.range (s+1) := by ext i; simp
    calc
      _ = ∑ i ∈ Finset.Iic s, H i := by
        apply Finset.sum_congr rfl
        intro i hi
        rw [hit i (Finset.mem_Iic.mp hi), gcdX i (Finset.mem_Iic.mp hi)]
      _ = D+A := by
        have hsum (n : ℕ) (hn' : n ≤ s) : (∑ i ∈ Finset.range n, H i) + X n = A := by
          induction n with
          | zero => simp [A]
          | succ n ih =>
            rw [Finset.sum_range_succ]
            have := hstep n hn'
            have := ih (by omega)
            omega
        rw [hI, Finset.sum_range_succ]
        have h := hsum s le_rfl
        have hx : X s = 0 := by simp [X, hs]
        change _ = H s + A
        omega
  · intro x hx y hy hxy
    obtain ⟨i, hi, rfl⟩ := hr x hx
    obtain ⟨j, hj, rfl⟩ := hr y hy
    have hji : j < i := by
      by_contra! h
      rcases h.eq_or_lt with rfl | h'
      · omega
      exact (hlt i j h' hj).1.not_ge hxy.le
    change 2*Nat.gcd D (X j) ∣ Nat.gcd D (X i) ∧ X j-X i < Nat.gcd D (X i) ∧
      Nat.gcd (Nat.gcd D (X i)) (X j-X i) = Nat.gcd D (X j)
    rw [gcdX i hi, gcdX j hj]
    refine ⟨hn j i hji hi, (hlt j i hji hi).2, ?_⟩
    have hxi : H i ∣ X i := gcdX i hi ▸ Nat.gcd_dvd_right D (X i)
    have hjx : H j ∣ X j := gcdX j hj ▸ Nat.gcd_dvd_right D (X j)
    apply Nat.dvd_antisymm
    · rw [← gcdX j hj]
      apply Nat.dvd_gcd ((Nat.gcd_dvd_left _ _).trans (hd i s hi le_rfl))
      have ht := Nat.dvd_add (Nat.gcd_dvd_right (H i) (X j-X i))
        ((Nat.gcd_dvd_left _ _).trans hxi)
      rwa [Nat.sub_add_cancel hxy.le] at ht
    · exact Nat.dvd_gcd (hd j i hji.le hi) (Nat.dvd_sub hjx ((hd j i hji.le hi).trans hxi))
  · intro q hq hpr I hI
    apply projection_rough (b := v s) hq hpr
    intro x hx
    obtain ⟨i, hi, rfl⟩ := hr x (hI hx)
    refine ⟨v i, hvrough i hi, ?_⟩
    rw [gcdX i hi]
    exact haux i hi
  · rintro ⟨x, hx, p, hpr, hmod⟩
    obtain ⟨i, hi, hxi⟩ := hr x (Finset.mem_erase.mp hx).2
    have heq : Nat.gcd D x * u i + x = D*b := by
      rw [← hxi, gcdX i hi]
      exact he i hi
    obtain ⟨hpM, hpp⟩ := Nat.mem_primesLE.mp hpr
    have hdv := (Nat.modEq_iff_dvd' (show x ≤ D*b by omega)).mp hmod.symm
    rw [← heq, Nat.add_sub_cancel, Nat.mul_comm p] at hdv
    have := Nat.dvd_of_mul_dvd_mul_left (Nat.gcd_pos_of_pos_left x hD) hdv
    exact hrough i hi p hpp hpM this

theorem cutMiss_of_rough {L M s b : ℕ} (u v a : ℕ → ℕ)
    (hub : u s = b) (hbp : b.Prime) (hbM : M < b) (hu0 : u 0 < M^2)
    (ha : ∀ i < s, 2 ∣ a i ∧ 2 ≤ a i ∧ u i + 1 = a i * u (i+1))
    (hbudget : 2^s * (∏ i ∈ Finset.range s, a i) < M)
    (hcoprime : ∀ i ≤ s, (u i).Coprime (∏ j ∈ Finset.range s, a j))
    (hrough : ∀ i ≤ s, Rough L (u i))
    (hv : ∀ i < s, v i + 1 = a i * v (i+1))
    (hvrough : ∀ i ≤ s, Rough M (v i)) : CutMiss L M s b := by
  exact ⟨_,_,(exact_of_rough u v a hub hbp hbM hu0 ha hbudget hcoprime hrough hv hvrough).2⟩

theorem miss_of_chain {M s b : ℕ} (hc : Chain M s b) : Miss M s b := by
  obtain ⟨u, a, hub, hu, ha, hbudget⟩ := hc
  have hb := hu s le_rfl
  rw [hub] at hb
  have hrough (i : ℕ) (hi : i ≤ s) := rough_of_prime (hu i hi).1 (hu i hi).2.2
  refine cutMiss_of_rough u u a hub hb.2.2 hb.1 (hu 0 (Nat.zero_le _)).2.1 ha hbudget
    ?_ hrough (fun i hi => (ha i hi).2.2) hrough
  intro i hi
  apply (hu i hi).2.2.coprime_iff_not_dvd.mpr
  intro hd
  have hp : 0 < ∏ j ∈ Finset.range s, a j :=
    Finset.prod_pos fun j hj => lt_of_lt_of_le (by decide : 0 < 2) (ha j (Finset.mem_range.mp hj)).2.1
  exact (hu i hi).1.not_ge ((Nat.le_of_dvd hp hd).trans
    ((Nat.le_mul_of_pos_left _ (Nat.two_pow_pos s)).trans hbudget.le))

def Exclusion : Prop :=
  ∀ K : ℕ, 1 ≤ K → ∃ m₀ : ℕ, ∀ m ≥ m₀, ∀ s b : ℕ,
    2 ≤ s → m ≤ 4*K*s → ¬ Chain (2^m) s b

-- Copy of the read-only statement for testing the local reduction.
def OrbitCover : Prop :=
∀ K : ℕ, 1 ≤ K → ∃ m₀ : ℕ, ∀ m ≥ m₀, ∀ s D A : ℕ,
  let M := 2^m
  let h := fun x => Nat.gcd D x
  let f := fun x => x - h x
  let R := (Finset.Iic s).image (fun i => f^[i] A)
  2 ≤ s → m ≤ 4*K*s → 2^s ≤ D → 2^s*D < M → A < D →
  f^[s] A = 0 → R.card = s+1 → (∑ x ∈ R, h x) = D+A →
  (∀ x ∈ R, ∀ y ∈ R, x < y →
     2*h y ∣ h x ∧ y-x < h x ∧ Nat.gcd (h x) (y-x) = h y) →
  (∀ (q : ℕ), 0 < q → (∀ p ∈ q.primeFactors, p ≤ M) → ∀ I ⊆ R,
    let H := I.image (fun x => Nat.gcd (Nat.gcd D x) q)
    let V := (Finset.range q).filter (fun a => Nat.gcd a q ∈ H)
    (I.image (fun x => x % q)).card ≤ V.card ∧
    ∀ j : ℕ, (2*j+1)*I.card ≤
      (∑ x ∈ I, (I.filter fun y => y % q = x % q).card) + j*(j+1)*V.card) →
  ∀ b : ℕ, b.Prime → M < b → D*b < M^2+M → D*b - A < M^2 →
    ∃ x ∈ R.erase 0, ∃ p ∈ Nat.primesLE M, D*b ≡ x [MOD p*h x]

theorem orbit_cover_of_exclusion (exclude : Exclusion) : OrbitCover := by
  intro K hK
  obtain ⟨m₀, hm₀⟩ := exclude K hK
  refine ⟨m₀, ?_⟩
  intro m hm s D A M h f R hs hms hD hsize hA hend hcard _hsum hnest _hproj b hb hbM hbound htop
  by_contra miss
  exact hm₀ m hm s b hs hms (chain_of_miss (by omega : 0 < D) hsize hA hb hbM hbound
    htop hend hcard (fun x hx y hy hxy => (hnest x hx y hy hxy).1) miss)

theorem miss_iff_chain {M s b : ℕ} : Miss M s b ↔ Chain M s b := by
  refine ⟨?_, miss_of_chain⟩
  rintro ⟨D, A, _, hsize, hA, hend, hcard, _, hnest, _, hb, hbM, hbound, htop, miss⟩
  exact chain_of_miss (by omega : 0 < D) hsize hA hb hbM hbound htop hend hcard
    (fun x hx y hy hxy => (hnest x hx y hy hxy).1) miss

theorem orbit_cover_iff_exclusion : OrbitCover ↔ Exclusion := by
  refine ⟨?_, orbit_cover_of_exclusion⟩
  intro cov K hK
  obtain ⟨m₀, h⟩ := cov K hK
  refine ⟨m₀, ?_⟩
  intro m hm s b hs hms hc
  obtain ⟨D, A, hd, hsize, hA, hend, hcard, hsum, hnest, hproj, hb, hbM, hbound, htop,
    miss⟩ := miss_of_chain hc
  exact miss (h m hm s D A hs hms hd hsize hA hend hcard hsum hnest hproj b hb hbM hbound htop)

-- The simpler problem has neither an orbit nor a budget on the multipliers.
def Path (M s : ℕ) (u : ℕ → ℕ) : Prop :=
  (∀ i ≤ s, M < u i ∧ u i < M^2 ∧ (u i).Prime) ∧
  ∀ i < s, u (i+1) ∣ u i + 1

def Sublinear : Prop :=
  ∀ K : ℕ, 1 ≤ K → ∃ m₀ : ℕ, ∀ m ≥ m₀, ∀ s : ℕ, ∀ u : ℕ → ℕ,
    Path (2^m) s u → K*s < m

theorem path_of_chain {M s b : ℕ} (h : Chain M s b) : ∃ u, Path M s u := by
  obtain ⟨u, a, _, hu, ha, _⟩ := h
  exact ⟨u, hu, fun i hi => ⟨a i, (ha i hi).2.2.trans (Nat.mul_comm _ _)⟩⟩

-- Every terminal segment of at most half the length works, preserving b.
theorem suffix_chain {M s t : ℕ} {u : ℕ → ℕ} (hM : 2 ≤ M)
    (h : Path M s u) (ht : t+t ≤ s) : Chain M t (u s) := by
  obtain ⟨hu, hd⟩ := h
  let a := fun i => (u i + 1) / u (i+1)
  have ha (i : ℕ) (hi : i < s) : 2 ∣ a i ∧ 2 ≤ a i ∧ u i + 1 = a i * u (i+1) := by
    have hm : u i + 1 = a i * u (i+1) :=
      (Nat.mul_div_cancel' (hd i hi)).symm.trans (Nat.mul_comm _ _)
    have ho (j : ℕ) (hj : j ≤ s) : u j % 2 = 1 :=
      (hu j hj).2.2.eq_two_or_odd.resolve_left (by have := (hu j hj).1; omega)
    have he : 2 ∣ a i * u (i+1) := by rw [← hm]; have := ho i hi.le; omega
    have he' : 2 ∣ a i := (Nat.prime_two.dvd_mul.mp he).resolve_right (by have := ho (i+1) hi; omega)
    have hp : 0 < a i := by
      by_contra! hle
      rw [Nat.eq_zero_of_le_zero hle, Nat.zero_mul] at hm
      omega
    exact ⟨he', Nat.le_of_dvd hp he', hm⟩
  let P := fun i => ∏ j ∈ Finset.range i, a j
  have hb (n : ℕ) (hn : n ≤ s) : 2^n ≤ P n ∧ P n * (u n - 1) ≤ u 0 - 1 := by
    induction n with
    | zero => simp [P]
    | succ i ih =>
      obtain ⟨hl, hh⟩ := ih (by omega)
      obtain ⟨_, h2, he⟩ := ha i hn
      have hnext : P (i+1) = P i * a i := Finset.prod_range_succ a i
      rw [hnext, pow_succ, Nat.mul_assoc]
      refine ⟨Nat.mul_le_mul hl h2, le_trans (Nat.mul_le_mul_left (P i) ?_) hh⟩
      rw [Nat.mul_sub, Nat.mul_one, ← he]
      omega
  have hlt : P s < M := by
    apply Nat.lt_of_mul_lt_mul_right (a := M)
    have hn := (hu s le_rfl).1
    have h0 := (hu 0 (Nat.zero_le _)).2.1
    exact lt_of_le_of_lt (Nat.mul_le_mul_left _ (show M ≤ u s-1 by omega))
      (lt_of_le_of_lt (hb s le_rfl).2 (by rw [← pow_two]; omega))
  let k := s-t
  have hk : k+t = s := by unfold k; omega
  have hp : 2^t ≤ P k :=
    (Nat.pow_le_pow_right (by decide : 0 < 2) (show t ≤ k by omega)).trans (hb k (by omega)).1
  refine ⟨fun i => u (k+i), fun i => a (k+i), congrArg u hk,
    fun i hi => hu _ (by omega), ?_, ?_⟩
  · intro i hi
    simpa only [Nat.add_assoc] using ha (k+i) (by omega)
  · refine lt_of_le_of_lt (Nat.mul_le_mul_right _ hp) ?_
    have hkt : P (k+t) < M := hk.symm ▸ hlt
    simpa only [P, Finset.prod_range_add] using hkt

theorem orbit_cover_iff_sublinear : OrbitCover ↔ Sublinear := by
  rw [orbit_cover_iff_exclusion]
  constructor
  · intro exclude K hK
    obtain ⟨m₀, hm₀⟩ := exclude K hK
    refine ⟨max m₀ (4*K+1), ?_⟩
    intro m hm s u hpath
    by_contra! hl
    have hs : 4 < s := by
      by_contra! hle
      have := Nat.mul_le_mul_left K hle
      omega
    have hM : 2 ≤ 2^m := by
      simpa using Nat.pow_le_pow_right (show 0 < 2 by decide) (show 1 ≤ m by omega)
    have hc := suffix_chain (t := s/2) hM hpath (by omega)
    have hms : m ≤ 4*K*(s/2) := by
      have hh := Nat.mul_le_mul_left K (show s ≤ 4*(s/2) by omega)
      exact hl.trans (hh.trans_eq (by ring))
    exact hm₀ m (by omega) (s/2) (u s) (by omega) hms hc
  · intro sparse K hK
    obtain ⟨m₀, hm₀⟩ := sparse (4*K) (by omega)
    refine ⟨m₀, ?_⟩
    intro m hm s b _ hms hc
    obtain ⟨u, hu⟩ := path_of_chain hc
    exact (hm₀ m hm s u hu).not_ge hms

-- A large successor is unique. The entire chain is determined by its first prime.
def step (p : ℕ) := (p+1).maxPrimeFac

theorem forced_step {M p q : ℕ} (h : p < M^2) (hq : M < q)
    (hpq : q.Prime) (hd : q ∣ p+1) : step p = q := by
  apply le_antisymm _ (Nat.le_maxPrimeFac (by omega) hpq hd)
  have hlp := Nat.le_of_dvd (by omega : 0 < p+1) hd
  have := hpq.two_le
  apply (Nat.maxPrimeFac_le_iff (by omega : 1 < p+1)).mpr
  intro r hr hrp
  by_contra! hqr
  have hc := (Nat.coprime_primes hpq hr).mpr hqr.ne
  have hl := Nat.le_of_dvd (by omega : 0 < p+1) (hc.mul_dvd_of_dvd_of_dvd hd hrp)
  have := Nat.mul_le_mul (show M+1 ≤ q by omega) (show M+1 ≤ r by omega)
  nlinarith

theorem step_below {p B : ℕ} (hB : 3 ≤ B) (hp : p.Prime) (h : p ≤ B) :
    step p ≤ B := by
  rcases hp.eq_two_or_odd with h2 | ho
  · exact Nat.maxPrimeFac_le.trans (by omega : p+1 ≤ B)
  have hpos := hp.pos
  have he : 2 ∣ p+1 := by omega
  by_contra! hh
  have heq : step p = p+1 := le_antisymm Nat.maxPrimeFac_le (by omega)
  have hprime : (step p).Prime := Nat.prime_maxPrimeFac_of_one_lt (by omega)
  rw [heq] at hprime
  have := hprime.eq_one_or_self_of_dvd 2 he
  omega

theorem path_iff_iterate {M s : ℕ} (hM : 3 ≤ M) :
    (∃ u, Path M s u) ↔ ∃ p : ℕ, p.Prime ∧ p < M^2 ∧ M < step^[s] p := by
  constructor
  · rintro ⟨u, hu, hd⟩
    refine ⟨u 0, (hu 0 (Nat.zero_le _)).2.2, (hu 0 (Nat.zero_le _)).2.1, ?_⟩
    have he (i : ℕ) (hi : i ≤ s) : step^[i] (u 0) = u i := by
      induction i with
      | zero => rfl
      | succ i ih =>
        rw [Function.iterate_succ_apply', ih (by omega)]
        exact forced_step (hu i (by omega)).2.1 (hu _ hi).1 (hu _ hi).2.2 (hd i hi)
    rw [he s le_rfl]
    exact (hu s le_rfl).1
  · rintro ⟨p, hp, hb, hlast⟩
    let u := fun i : ℕ => step^[i] p
    have he (i : ℕ) : u (i+1) = step (u i) := Function.iterate_succ_apply' step i p
    have hupper (i : ℕ) : (u i).Prime ∧ u i < M^2 := by
      induction i with
      | zero => exact ⟨hp, hb⟩
      | succ i ih =>
        rw [he]
        have := ih.1.pos
        have hm2 : 9 ≤ M^2 := by nlinarith
        have hsq : 3 ≤ M^2 - 1 := by omega
        have := step_below hsq ih.1 (by omega)
        exact ⟨Nat.prime_maxPrimeFac_of_one_lt (by omega), by omega⟩
    have hlower (i : ℕ) (hi : i ≤ s) : M < u i := by
      by_contra! hh
      have hh' (j : ℕ) (hj : i ≤ j) : u j ≤ M := by
        induction j, hj using Nat.le_induction with
        | base => exact hh
        | succ j _ ih => rw [he]; exact step_below hM (hupper j).1 ih
      exact hlast.not_ge (hh' s hi)
    refine ⟨u, fun i hi => ⟨hlower i hi, (hupper i).2, (hupper i).1⟩, ?_⟩
    intro i _
    rw [he]
    exact Nat.maxPrimeFac_dvd

def UniformDrop : Prop :=
  ∀ K : ℕ, 1 ≤ K → ∃ m₀ : ℕ, ∀ m ≥ m₀, ∀ s : ℕ, m ≤ K*s →
    ∀ p : ℕ, p.Prime → p < (2^m)^2 → step^[s] p ≤ 2^m

theorem orbit_cover_iff_uniform_drop : OrbitCover ↔ UniformDrop := by
  rw [orbit_cover_iff_sublinear]
  have hpow (m : ℕ) (hm : 2 ≤ m) : 3 ≤ 2^m :=
    le_trans (by decide : 3 ≤ 2^2) (Nat.pow_le_pow_right (by decide) hm)
  constructor
  · intro h K hK
    obtain ⟨m₀, hh⟩ := h K hK
    refine ⟨max m₀ 2, ?_⟩
    intro m hm s hms p hp hb
    by_contra! hlast
    obtain ⟨u, hu⟩ := (path_iff_iterate (s := s) (hpow m (by omega))).mpr ⟨p, hp, hb, hlast⟩
    exact (hh m (by omega) s u hu).not_ge hms
  · intro h K hK
    obtain ⟨m₀, hh⟩ := h K hK
    refine ⟨max m₀ 2, ?_⟩
    intro m hm s u hu
    by_contra! hms
    obtain ⟨p, hp, hb, hlast⟩ :=
      (path_iff_iterate (s := s) (hpow m (by omega))).mp ⟨u, hu⟩
    exact hlast.not_ge (hh m (by omega) s hms p hp hb)

#print axioms exact_of_rough
#print axioms cutMiss_of_rough
#print axioms orbit_cover_iff_uniform_drop
#print axioms miss_iff_chain
#print axioms orbit_cover_iff_sublinear
end OrbitChain
