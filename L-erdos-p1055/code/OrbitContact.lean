import OrbitChain
import Mathlib.Tactic.NormNum

/- A common potential on the units modulo 3*5*7. The estimate holds on
   each path separately. All finite comparisons are checked by the kernel. -/
namespace OrbitChain.Contact

def toll (a : ℕ) : ℕ := if a = 2 then 25 else if a = 4 then 28 else if a = 10 then 17 else 0

-- Each base-128 digit is a weight. Nonunits receive zero.
def table : ℕ :=
  20352762237225614204648012524196274074532550400246104245334639123874532571551366840271355071668106972240672574388579820585580823247544498808043929073706871935683781226448953683166972835372486166970025655940972739068988288
def digit (i : ℕ) : ℕ := table / 128^i % 128
def w (x : ℕ) : ℕ := digit (x%105)

set_option maxHeartbeats 1500000 in
theorem digit_range : ∀ i : Fin 105, Nat.Coprime i.val 105 →
    8 ≤ digit i.val ∧ digit i.val ≤ 72 := by decide +kernel

set_option maxHeartbeats 4000000 in
theorem digit_step : ∀ a : Fin 26, 2 ≤ a.val → 2 ∣ a.val → ∀ y : Fin 105,
    0 < digit y.val →
    72 * digit ((a.val*y.val+104)%105) * 64^toll a.val ≤
      a.val^2 * digit y.val * 72^toll a.val := by decide +kernel

theorem bounds {x : ℕ} (h : x.Prime) (hl : 7 < x) : 8 ≤ w x ∧ w x ≤ 72 := by
  have hc : x.Coprime 105 := by
    apply h.coprime_iff_not_dvd.mpr
    rw [show (105:ℕ) = 3 * (5*7) by decide, h.dvd_mul, h.dvd_mul]
    rintro (hd|hd|hd) <;> have := Nat.le_of_dvd (by decide) hd <;> omega
  apply digit_range ⟨x%105, Nat.mod_lt _ (by decide)⟩
  change Nat.gcd (x%105) 105 = 1
  rw [← Nat.gcd_rec]
  exact hc.symm

theorem step {x y a : ℕ} (hx : x.Prime) (hy : y.Prime) (hl : 7 < x) (hk : 7 < y)
    (he : 2 ∣ a) (ha : 2 ≤ a) (h : x+1 = a*y) :
    72 * w x * 64^toll a ≤ a^2 * w y * 72^toll a := by
  obtain ⟨hylo,_⟩ := bounds hy hk
  by_cases hu : a < 26
  · have eq : x%105 = (a*(y%105)+104)%105 := by
      have hh := ((Nat.mod_modEq y 105).mul_left a).add_right 104
      rw [← h, Nat.add_assoc, show (1:ℕ)+104=105 by decide] at hh
      exact (show (a*(y%105)+104)%105 = (x+105)%105 from hh).trans
        (Nat.add_mod_right _ _) |>.symm
    unfold w
    rw [eq]
    exact digit_step ⟨a,hu⟩ ha he ⟨y%105,Nat.mod_lt _ (by decide)⟩ (lt_of_lt_of_le (by decide : 0 < 8) hylo)
  · have ht : toll a = 0 := by simp [toll, show a ≠ 2 by omega, show a ≠ 4 by omega, show a ≠ 10 by omega]
    rw [ht, pow_zero, pow_zero, mul_one, mul_one]
    exact le_trans (Nat.mul_le_mul_left _ (bounds hx hl).2)
      (le_trans (by decide : 72*72 ≤ (26:ℕ)^2 * 8)
        (Nat.mul_le_mul (Nat.pow_le_pow_left (by omega) _) hylo))

def charge (a : ℕ → ℕ) (s : ℕ) := ∑ i ∈ Finset.range s, toll (a i)

theorem telescope {s : ℕ} {u a : ℕ → ℕ}
    (hu : ∀ i ≤ s, 7 < u i ∧ (u i).Prime)
    (ha : ∀ i < s, 2 ∣ a i ∧ 2 ≤ a i ∧ u i + 1 = a i * u (i+1)) :
    72^s * w (u 0) * 64^charge a s ≤
      (∏ i ∈ Finset.range s, a i)^2 * w (u s) * 72^charge a s := by
  induction s with
  | zero => simp [charge]
  | succ s ih =>
    have prev := ih (fun i hi => hu i (by omega)) (fun i hi => ha i (by omega))
    obtain ⟨h0,p0⟩ := hu s (by omega)
    obtain ⟨h1,p1⟩ := hu (s+1) le_rfl
    obtain ⟨he,h2,eq⟩ := ha s (by omega)
    have last := step p0 p1 h0 h1 he h2 eq
    have hw : 0 < w (u s) := lt_of_lt_of_le (by decide : 0 < 8) (bounds p0 h0).1
    apply Nat.le_of_mul_le_mul_left _ hw
    rw [show charge a (s+1) = charge a s + toll (a s) from Finset.sum_range_succ _ _,
      Finset.prod_range_succ, pow_succ (72:ℕ) s, pow_add, pow_add]
    convert Nat.mul_le_mul prev last using 1 <;> ring

theorem compare {s c : ℕ} (h : c+19 ≤ s) :
    64^s * 72 * 72^c < 72^s * 8 * 64^c := by
  obtain ⟨r,rfl⟩ := Nat.exists_eq_add_of_le h
  have hh : (64:ℕ)^19 * 72 < 72^19 * 8 := by decide
  calc
    _ = (64^19 * 72) * 64^r * (64^c * 72^c) := by simp only [pow_add]; ring
    _ < (72^19 * 8) * 72^r * (64^c * 72^c) :=
      Nat.mul_lt_mul_of_pos_right (lt_of_lt_of_le
        (Nat.mul_lt_mul_of_pos_right hh (by positivity))
        (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (by decide) _))) (by positivity)
    _ = _ := by simp only [pow_add]; ring

theorem path_budget {s : ℕ} {u a : ℕ → ℕ}
    (hu : ∀ i ≤ s, 7 < u i ∧ (u i).Prime)
    (ha : ∀ i < s, 2 ∣ a i ∧ 2 ≤ a i ∧ u i + 1 = a i * u (i+1))
    (hb : (∏ i ∈ Finset.range s, a i) ≤ 8^s) :
    s < charge a s + 19 := by
  by_contra! h
  have h0 := hu 0 (Nat.zero_le _)
  have he := hu s le_rfl
  have hp : (∏ i ∈ Finset.range s, a i)^2 ≤ 64^s := by
    apply (Nat.pow_le_pow_left hb 2).trans
    rw [← pow_mul, Nat.mul_comm s 2, pow_mul]
    exact le_rfl
  apply (compare h).not_ge
  exact le_trans (Nat.mul_le_mul_right _
      (Nat.mul_le_mul_left _ (bounds h0.2 h0.1).1))
    ((telescope hu ha).trans (Nat.mul_le_mul_right _
      (Nat.mul_le_mul hp (bounds he.2 he.1).2)))

theorem cover {M s D A b : ℕ} (hm : 7 ≤ M) (hlim : M ≤ 16^s)
    (hsize : 2^s*D < M) (hA : A < D) (hb : b.Prime) (hbM : M < b)
    (hbound : D*b < M^2+M) (htop : D*b-A < M^2) :
    let X := fun i : ℕ => (fun x => x - Nat.gcd D x)^[i] A
    let R := (Finset.Iic s).image X
    let a := fun i : ℕ => Nat.gcd D (X (i+1)) / Nat.gcd D (X i)
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    charge a s + 19 ≤ s → Covered D M b R := by
  intro X R a hend hcard hnest ht
  by_contra miss
  obtain ⟨u,a',he,_,_,hu,ha,hprod⟩ :=
    chain_of_miss_ratios (by omega) hsize hA hb hbM hbound htop hend hcard hnest miss
  have ht' : charge a' s + 19 ≤ s := he.symm ▸ ht
  apply (path_budget (u := u) (a := a')
    (fun i hi => ⟨hm.trans_lt (hu i hi).1,(hu i hi).2.2⟩) ha ?_).not_ge ht'
  apply Nat.le_of_mul_le_mul_left _ (Nat.two_pow_pos s)
  rw [← mul_pow, show (2:ℕ)*8 = 16 by decide]
  exact hprod.le.trans hlim

#print axioms cover
end OrbitChain.Contact
