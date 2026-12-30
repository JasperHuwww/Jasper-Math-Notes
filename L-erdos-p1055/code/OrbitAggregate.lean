import OrbitChain
import OrbitWeights
import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Union

/- Finite counting for P1055. The row estimate is an explicit hypothesis.
   No uniqueness assumption is made about transitions from a given top. -/
namespace OrbitChain.Aggregate

noncomputable section

abbrev Graph := ℕ → Finset (ℕ × ℕ)

def boost (n : ℕ) : ℝ := (n : ℝ) ^ ((1:ℝ)/32)

theorem tilt_eq {n : ℕ} (hn : 0 < n) : tilt n = (n:ℝ) * boost n := by
  unfold tilt boost
  rw [show (33:ℝ)/32 = 1 + 1/32 by norm_num, Real.rpow_add (by positivity), Real.rpow_one]

theorem boost_mono {n m : ℕ} (h : n ≤ m) : boost n ≤ boost m := by
  unfold boost
  gcongr

theorem boost_eight (s : ℕ) : boost (8^s) = bonus ^ s := by
  unfold boost bonus
  rw [Nat.cast_pow, Nat.cast_ofNat, ← Real.rpow_natCast_mul (by norm_num),
    mul_comm, Real.rpow_mul_natCast (by norm_num)]

-- d tracks the product already used. The base case enumerates quotients
-- for a given terminal residue, with a little slack for rounding.
def tops (E : Graph) (M R H : ℕ) : ℕ → ℕ → ℕ → Finset ℕ
  | 0, d, x =>
    if d ≤ H then (Finset.range (M^2 / (d*R) + 2)).image (fun k => R*k+x) else ∅
  | n+1, d, x =>
    (E x).biUnion fun e => (tops E M R H n (d*e.1) e.2).image (fun v => e.1*v-1)

variable {E : Graph} {M R H : ℕ} {w : ℕ → ℝ}

theorem mem_leaf {d u : ℕ} (hd : 0 < d) (hR : 0 < R) (hu : 1 ≤ u)
    (ht : d*(u-1) < M^2) (hb : d ≤ H) :
    u ∈ tops E M R H 0 d (u%R) := by
  simp only [tops, hb, ↓reduceIte]
  refine Finset.mem_image.mpr ⟨u/R, Finset.mem_range.mpr ?_, Nat.div_add_mod u R⟩
  have hdR : 0 < d*R := by positivity
  have h₁ := Nat.lt_mul_div_succ (M^2) hdR
  have h₂ : u - 1 < R * (M^2 / (d*R) + 1) := by
    apply Nat.lt_of_mul_lt_mul_left (a := d)
    rw [← Nat.mul_assoc]
    exact ht.trans h₁
  apply (Nat.div_lt_iff_lt_mul hR).mpr
  rw [Nat.mul_comm, Nat.mul_succ R (M^2 / (d*R) + 1)]
  omega

def Includes (E : Graph) (M R : ℕ) : Prop :=
  ∀ u v a : ℕ, M < u → u < M^2 → u.Prime → M < v → v < M^2 → v.Prime →
    2 ∣ a → 2 ≤ a → u+1 = a*v → (a,v%R) ∈ E (u%R)

theorem mem_tops (he : Includes E M R) (hR : 0 < R)
    {n d : ℕ} {u a : ℕ → ℕ} (hd : 0 < d)
    (hu : ∀ i ≤ n, M < u i ∧ u i < M^2 ∧ (u i).Prime)
    (ha : ∀ i < n, 2 ∣ a i ∧ 2 ≤ a i ∧ u i + 1 = a i * u (i+1))
    (ht : d * (u 0 - 1) < M^2) (hb : d * (∏ i ∈ Finset.range n, a i) ≤ H) :
    u 0 ∈ tops E M R H n d (u 0%R) := by
  induction n generalizing d u a with
  | zero =>
    exact mem_leaf hd hR (hu 0 le_rfl).2.2.pos ht (by simpa using hb)
  | succ n ih =>
    obtain ⟨h0,l0,p0⟩ := hu 0 (by omega)
    obtain ⟨h1,l1,p1⟩ := hu 1 (by omega)
    obtain ⟨heven,h2,heq⟩ := ha 0 (by omega)
    change u 0 + 1 = a 0 * u 1 at heq
    rw [tops]
    refine Finset.mem_biUnion.mpr ⟨(a 0,u 1%R), he _ _ _ h0 l0 p0 h1 l1 p1 heven h2 heq,
      Finset.mem_image.mpr ⟨u 1, ?_, by dsimp; omega⟩⟩
    apply ih (u := fun i => u (i+1)) (a := fun i => a (i+1))
      (Nat.mul_pos hd (by dsimp; omega)) (fun i hi => hu (i+1) (by omega))
      (fun i hi => ha (i+1) (by omega))
    · dsimp
      rw [Nat.mul_assoc, Nat.mul_sub, Nat.mul_one]
      exact lt_of_le_of_lt (Nat.mul_le_mul_left d (by omega)) ht
    · rw [Finset.prod_range_succ', Nat.mul_comm _ (a 0), ← Nat.mul_assoc] at hb
      exact hb

def Bound (E : Graph) (w : ℕ → ℝ) : Prop :=
  ∀ x, (∀ e ∈ E x, 0 < e.1) ∧
    bonus * (∑ e ∈ E x, w e.2 / tilt e.1) ≤ 0.999 * w x

theorem leaf_bound {x d : ℕ} (hR : 0 < R) (hRM : R ≤ M) (hH : H ≤ M)
    (hd : 0 < d) (hw : 0.87 ≤ w x) :
    tilt d * ((tops E M R H 0 d x).card:ℝ) ≤
      (4 * (M:ℝ)^2 / R) * boost H * w x := by
  have hw0 : 0 ≤ w x := by linarith
  have hB : 0 ≤ boost H := by unfold boost; positivity
  rw [tops]
  split
  next h =>
    have hdR : (d:ℝ)*R ≤ (M:ℝ)^2 := by
      exact_mod_cast (show d*R ≤ M^2 by rw [pow_two]; exact Nat.mul_le_mul (h.trans hH) hRM)
    have hcard : ((((Finset.range (M^2 / (d*R) + 2)).image
        (fun k => R*k+x)).card:ℕ):ℝ) ≤ (M:ℝ)^2 / ((d:ℝ)*R) + 2 := by
      apply le_trans (Nat.cast_le.mpr Finset.card_image_le)
      rw [Finset.card_range, Nat.cast_add, Nat.cast_ofNat]
      have div := Nat.cast_div_le (m := M^2) (n := d*R) (α := ℝ)
      rw [Nat.cast_pow, Nat.cast_mul] at div
      exact add_le_add div le_rfl
    have h1 : (1:ℝ) ≤ (M:ℝ)^2 / ((d:ℝ)*R) :=
      (le_div_iff₀ (by positivity)).mpr (by simpa using hdR)
    calc
      _ ≤ tilt d * (3 * ((M:ℝ)^2 / ((d:ℝ)*R))) :=
        mul_le_mul_of_nonneg_left (by linarith) (tilt_pos hd).le
      _ = (4 * (M:ℝ)^2 / R) * boost d * (3/4) := by
        rw [tilt_eq hd]
        field_simp
      _ ≤ _ := by
        have hbd : 0 ≤ boost d := by unfold boost; positivity
        have : (3:ℝ)/4 ≤ w x := by linarith
        exact mul_le_mul (mul_le_mul_of_nonneg_left (boost_mono h) (by positivity)) this (by norm_num) (by positivity)
  next =>
    simp only [Finset.card_empty, Nat.cast_zero, mul_zero]
    positivity

theorem bonus_pos : 0 < bonus := by unfold bonus; positivity

theorem union_bound {ι : Type} (s : Finset ι) (t : ι → Finset ℕ) (f : ι → ℕ → ℕ) :
    (((s.biUnion fun i => (t i).image (f i)).card):ℝ) ≤
      ∑ i ∈ s, ((t i).card:ℝ) := by
  exact_mod_cast (Finset.card_biUnion_le.trans
    (Finset.sum_le_sum (fun i _ => Finset.card_image_le (f := f i) (s := t i))) :
    (s.biUnion fun i => (t i).image (f i)).card ≤ ∑ i ∈ s, (t i).card)

theorem count_bound (hE : Bound E w) (hw : ∀ x, 0.87 ≤ w x)
    (hR : 0 < R) (hRM : R ≤ M) (hH : H ≤ M)
    (n d x : ℕ) (hd : 0 < d) :
    bonus^n * tilt d * ((tops E M R H n d x).card:ℝ) ≤
      4 * (M:ℝ)^2 / R * boost H * 0.999^n * w x := by
  induction n generalizing d x with
  | zero =>
    rw [pow_zero, pow_zero, one_mul, mul_one]
    exact leaf_bound hR hRM hH hd (hw x)
  | succ n ih =>
    let C : ℝ := 4 * (M:ℝ)^2 / R * boost H * 0.999^n
    have hc : 0 ≤ C := by unfold C boost; positivity
    have hb := bonus_pos
    have hd' := tilt_pos hd
    let t : ℕ × ℕ → Finset ℕ := fun e => tops E M R H n (d*e.1) e.2
    have step : bonus^n * tilt d * (∑ e ∈ E x, ((t e).card:ℝ)) ≤
        C * (∑ e ∈ E x, w e.2 / tilt e.1) := by
      rw [Finset.mul_sum, Finset.mul_sum]
      apply Finset.sum_le_sum
      intro e he
      have ha := (hE x).1 e he
      rw [← mul_div_assoc, le_div_iff₀ (tilt_pos ha)]
      have hs := ih (d*e.1) e.2 (Nat.mul_pos hd ha)
      rw [tilt_mul] at hs
      calc
        _ = bonus^n * (tilt d * tilt e.1) * ((t e).card:ℝ) := by ring
        _ ≤ _ := hs
    rw [tops, pow_succ' bonus, pow_succ]
    calc
      _ ≤ bonus * bonus^n * tilt d * (∑ e ∈ E x, ((t e).card:ℝ)) :=
        mul_le_mul_of_nonneg_left (union_bound (E x) t (fun e v => e.1*v-1)) (by positivity)
      _ = bonus * (bonus^n * tilt d * (∑ e ∈ E x, ((t e).card:ℝ))) := by ring
      _ ≤ bonus * (C * (∑ e ∈ E x, w e.2 / tilt e.1)) :=
        mul_le_mul_of_nonneg_left step hb.le
      _ = C * (bonus * (∑ e ∈ E x, w e.2 / tilt e.1)) := by ring
      _ ≤ C * (0.999 * w x) := mul_le_mul_of_nonneg_left (hE x).2 hc
      _ = _ := by unfold C; ring

def envelope (E : Graph) (M R n : ℕ) : Finset ℕ :=
  (Finset.range R).biUnion fun x => tops E M R (min M (8^n)) n 1 x

theorem envelope_bound (hE : Bound E w) (hw : ∀ x, 0.87 ≤ w x ∧ w x ≤ 1)
    (hR : 0 < R) (hRM : R ≤ M) (n : ℕ) :
    ((envelope E M R n).card:ℝ) ≤ 4 * (M:ℝ)^2 * 0.999^n := by
  let H := min M (8^n)
  have hc : boost H ≤ bonus ^ n := (boost_mono (min_le_right M (8^n))).trans_eq (boost_eight n)
  have hb := bonus_pos
  have ht : tilt 1 = 1 := by simp [tilt]
  have bound (x : ℕ) : ((tops E M R H n 1 x).card:ℝ) ≤ 4 * (M:ℝ)^2 / R * 0.999^n := by
    apply le_of_mul_le_mul_left _ (pow_pos hb n)
    have h := count_bound hE (fun y => (hw y).1) hR hRM (min_le_left M (8^n)) n 1 x (by decide)
    rw [ht, mul_one] at h
    calc
      _ ≤ _ := h
      _ ≤ 4 * (M:ℝ)^2 / R * boost H * 0.999^n * 1 := by
        apply mul_le_mul_of_nonneg_left (hw x).2
        unfold boost; positivity
      _ ≤ 4 * (M:ℝ)^2 / R * bonus^n * 0.999^n * 1 := by
        gcongr
      _ = _ := by ring
  unfold envelope
  calc
    _ ≤ ∑ x ∈ Finset.range R, ((tops E M R H n 1 x).card:ℝ) := by
      exact_mod_cast Finset.card_biUnion_le
    _ ≤ ∑ _x ∈ Finset.range R, 4 * (M:ℝ)^2 / R * 0.999^n :=
      Finset.sum_le_sum (fun x _ => bound x)
    _ = _ := by
      rw [Finset.sum_const, nsmul_eq_mul, Finset.card_range]
      field_simp

-- A common prefix length n handles the union over all possible s and all words.
theorem prefix_mem (he : Includes E M R) (hR : 0 < R)
    {n s : ℕ} (hns : n ≤ s) (hM : M ≤ 2^n * 8^n) {u a : ℕ → ℕ}
    (hu : ∀ i ≤ s, M < u i ∧ u i < M^2 ∧ (u i).Prime)
    (ha : ∀ i < s, 2 ∣ a i ∧ 2 ≤ a i ∧ u i + 1 = a i * u (i+1))
    (hb : 2^s * (∏ i ∈ Finset.range s, a i) < M) :
    u 0 ∈ envelope E M R n := by
  have hp : (∏ i ∈ Finset.range n, a i) ≤ (∏ i ∈ Finset.range s, a i) := by
    apply Finset.prod_le_prod_of_subset_of_one_le (Finset.range_mono hns)
    intro i hi _
    exact le_trans (by decide : 1 ≤ 2) (ha _ (Finset.mem_range.mp hi)).2.1
  have hsmall : 2^n * (∏ i ∈ Finset.range n, a i) < M :=
    lt_of_le_of_lt (Nat.mul_le_mul (Nat.pow_le_pow_right (by decide) hns) hp) hb
  refine Finset.mem_biUnion.mpr ⟨u 0 % R, Finset.mem_range.mpr (Nat.mod_lt _ hR), ?_⟩
  apply mem_tops he hR (a := a) (u := u) (by decide)
    (fun i hi => hu i (hi.trans hns)) (fun i hi => ha i (hi.trans_le hns))
  · simpa only [one_mul] using (lt_of_le_of_lt (Nat.sub_le (u 0) 1) (hu 0 (by omega)).2.1)
  · rw [one_mul]
    exact le_min (le_trans (Nat.le_mul_of_pos_left _ (by positivity)) hsmall.le)
      (Nat.lt_of_mul_lt_mul_left (hsmall.trans_le hM)).le

def ExceptionalTop (m z : ℕ) : Prop :=
  ∃ (s : ℕ) (u a : ℕ → ℕ), m ≤ 4*s ∧ u 0 = z ∧
    (∀ i ≤ s, 2^m < u i ∧ u i < (2^m)^2 ∧ (u i).Prime) ∧
    (∀ i < s, 2 ∣ a i ∧ 2 ≤ a i ∧ u i + 1 = a i * u (i+1)) ∧
    2^s * (∏ i ∈ Finset.range s, a i) < 2^m

theorem aggregate_k1 {m : ℕ} (he : Includes E (2^m) R) (hE : Bound E w)
    (hw : ∀ x, 0.87 ≤ w x ∧ w x ≤ 1) (hR : 0 < R) (hRM : R ≤ 2^m)
    (S : Finset ℕ) (hS : ∀ z ∈ S, ExceptionalTop m z) :
    (S.card:ℝ) ≤ 4 * ((2:ℝ)^m)^2 * 0.999^((m+3)/4) := by
  let n := (m+3)/4
  have hpow : 2^m ≤ 2^n * 8^n := by
    rw [← mul_pow, show (2:ℕ)*8 = 2^4 by decide, ← pow_mul]
    exact Nat.pow_le_pow_right (by decide) (by unfold n; omega)
  have hs : S ⊆ envelope E (2^m) R n := by
    intro z hz
    obtain ⟨s,u,a,hms,rfl,hu,ha,hb⟩ := hS z hz
    exact prefix_mem he hR (by unfold n; omega : n ≤ s) hpow hu ha hb
  exact le_trans (Nat.cast_le.mpr (Finset.card_le_card hs))
    (by simpa only [Nat.cast_pow, Nat.cast_ofNat] using envelope_bound hE hw hR hRM n)

#print axioms aggregate_k1

end
end OrbitChain.Aggregate
