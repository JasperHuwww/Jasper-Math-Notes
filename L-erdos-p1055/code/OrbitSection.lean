import OrbitDigits

/- A test on any consecutive subword of the original gcd ratios. -/
namespace OrbitChain.Period
variable {M s i t n r a k C p D A b : ℕ} {u w : ℕ → ℕ}

def productAt (w : ℕ → ℕ) (i t : ℕ) : ℕ := ∏ j ∈ Finset.range t, w (i+j)
def offsetAt (w : ℕ → ℕ) (i t : ℕ) : ℕ := ∑ j ∈ Finset.range t, productAt w i j

theorem section_eq (hs : ∀ j < s, u j + 1 = w j * u (j+1)) (h : i+t ≤ s) :
    u i + offsetAt w i t = productAt w i t * u (i+t) := by
  induction t with
  | zero => simp [offsetAt, productAt]
  | succ t ih =>
    have h1 := ih (by omega)
    have h2 := hs (i+t) (by omega)
    have he : productAt w i (t+1) = productAt w i t * w (i+t) := Finset.prod_range_succ _ _
    have hf : offsetAt w i (t+1) = offsetAt w i t + productAt w i t := Finset.sum_range_succ _ _
    rw [he,hf,← Nat.add_assoc,h1,Nat.mul_assoc,← Nat.add_assoc i t 1,← h2,Nat.mul_add,mul_one]

/-- Every sample is an original vertex. Section lengths may differ. -/
def Sections (w : ℕ → ℕ) (s P C r : ℕ) : Prop :=
  ∃ I : ℕ → ℕ, (∀ h ≤ r, I h ≤ s) ∧ ∀ h < r, ∃ t,
    I h + t = I (h+1) ∧ productAt w (I h) t = P ∧ offsetAt w (I h) t = C

theorem samples {P : ℕ} (hu : ∀ i ≤ s, M < u i ∧ (u i).Prime)
    (hs : ∀ i < s, 2 ≤ w i ∧ u i+1 = w i*u (i+1)) (hsec : Sections w s P C r) :
    ∃ f : ℕ → ℕ, (∀ h ≤ r, M < f h ∧ (f h).Prime) ∧
      (∀ h < r, f h + C = P*f (h+1)) ∧ (∀ k, 0 < r → P = 2^k → Probes M (f 0) k) := by
  obtain ⟨I,hi,hh⟩ := hsec
  refine ⟨fun h => u (I h),fun h hl => hu _ (hi h hl),?_,?_⟩
  · intro h hl
    obtain ⟨t,ht,hd,hc⟩ := hh _ hl
    have H := section_eq (fun j hj => (hs j hj).2)
      (i := I h) (t := t) (ht.symm ▸ hi (h+1) hl)
    rw [hd,hc,ht] at H
    exact H
  · intro k hr hP
    obtain ⟨t,ht,hd,_⟩ := hh 0 hr
    have hb : I 0 + t ≤ s := ht.symm ▸ hi 1 hr
    exact probes_of_path (u := fun j => u (I 0+j)) (a := fun j => w (I 0+j))
      (t := t) (fun j hj => hu _ (by omega))
      (fun j hj => hs _ (by omega)) (hd.trans hP)

def Obstruction (M s : ℕ) (w : ℕ → ℕ) : Prop :=
  ∃ a k C r : ℕ, 1 < a ∧ 2 ∣ a ∧ 0 < k ∧ a^k ≤ M ∧ 0 < C ∧ C < a^k-1 ∧
    0 < r ∧ Sections w s (a^k) C r ∧
    let p := (denom a k C).maxPrimeFac
    (Full a k C ∧ p ≤ r+1 ∧ (p ∣ k ∨ ¬ p^2 ∣ a^(p-1)-1)) ∨
    (a = 2 ∧ (p ∣ C ∨ p ≤ r+1) ∧ ¬ p^2 ∣ 2^(p-1)-1)

theorem no_obstruction (hu : ∀ i ≤ s, M < u i ∧ (u i).Prime)
    (hs : ∀ i < s, 2 ≤ w i ∧ u i+1 = w i*u (i+1)) : ¬ Obstruction M s w := by
  rintro ⟨a,k,C,r,ha,ha2,hk,hM,hc,hc',hr,hs',hb⟩
  obtain ⟨f,hf,he,hpr⟩ := samples hu hs hs'
  dsimp only at hb
  rcases hb with ⟨hfull,hl,hh⟩|⟨rfl,hl,hh⟩
  · have H := full_largest ha ha2 hk hc hc' hfull
      (fun i hi => ⟨hM.trans_lt (hf i hi).1,(hf i hi).2⟩) he
    obtain ⟨_,hn,_,hd⟩ := H.2.2 hl
    exact hh.elim hn (fun h => h hd)
  · have hM2 : 2 ≤ M := by omega
    have hodd (i : ℕ) (hi : i ≤ r) : Odd (f i) :=
      (hf i hi).2.odd_of_ne_two (by have := (hf i hi).1;omega)
    have hco : Odd C := by
      have h := Nat.odd_iff.mp (hodd 0 (by omega))
      have h2 : 2 ∣ f 0+C := by rw [he 0 hr];exact dvd_mul_of_dvd_left (Nat.pow_dvd_pow 2 hk) _
      rw [Nat.odd_iff];omega
    obtain ⟨hp,hd,himp⟩ := single hk hM hc hc' hco (hodd 1 hr) (he 0 hr) (hpr k hr rfl)
    apply hh
    apply himp
    rcases hl with h|h
    · exact h
    · have hpb := Nat.le_of_dvd (show 0 < 2^k-1 by omega) hd
      exact translated hp (by omega : 1 ≤ 2^k) hd h
        (fun i hi => ⟨by have := (hf i hi).1;omega,(hf i hi).2⟩) he

#print axioms no_obstruction

theorem cover_section (hpow : 2^s ≤ D) (hsize : 2^s*D < M) (hA : A < D)
    (hb : b.Prime) (hbM : M < b)
    (hbound : D*b < M^2+M) (htop : D*b-A < M^2) :
    let X := fun i : ℕ => (fun x => x - Nat.gcd D x)^[i] A
    let R := (Finset.Iic s).image X
    let w := fun i : ℕ => Nat.gcd D (X (i+1)) / Nat.gcd D (X i)
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    Obstruction M s w → Covered D M b R := by
  intro X R w hend hcard hnest htest
  by_contra miss
  obtain ⟨u,w',he,_,_,hu,hs,_⟩ :=
    chain_of_miss_ratios ((Nat.two_pow_pos s).trans_le hpow)
      hsize hA hb hbM hbound htop hend hcard hnest miss
  change w' = w at he
  rw [he] at hs
  exact no_obstruction (fun i hi => ⟨(hu i hi).1,(hu i hi).2.2⟩)
    (fun i hi => (hs i hi).2) htest

theorem single_section (ht : i+t ≤ s)
    (hd : productAt w i t = 2^k) (hk : 0 < k) (hm : 2^k ≤ M)
    (hc : 0 < offsetAt w i t) (hc' : offsetAt w i t < 2^k-1)
    (hp : p = (denom 2 k (offsetAt w i t)).maxPrimeFac)
    (hpc : p ∣ offsetAt w i t) (hno : ¬ p^2 ∣ 2^(p-1)-1) :
    Obstruction M s w := by
  refine ⟨2,k,offsetAt w i t,1,by decide,by decide,hk,hm,hc,hc',by decide,?_,?_⟩
  · refine ⟨fun j => if j = 0 then i else i+t,fun j _ => ?_,fun j hj => ?_⟩
    · dsimp only; split <;> omega
    · rw [show j=0 by omega]
      exact ⟨t,rfl,hd,rfl⟩
  · subst p
    exact Or.inr ⟨rfl,Or.inl hpc,hno⟩

/-- At the full slope the translation vanishes modulo 5.
    The internal three-bit and one-bit steps still force a hit. -/
example (w : ℕ → ℕ) {i : ℕ} (ht : i+10 ≤ s)
    (hm : 2^20 ≤ M)
    (hd : productAt w i 10 = 2^20)
    (hc : offsetAt w i 10 = 629145) :
    Obstruction M s w := by
  apply single_section ht hd (by decide) hm (by rw [hc];decide) (by rw [hc];decide) (p := 5)
  · rw [hc,show denom 2 20 629145 = 5 by unfold denom; decide,
        (by decide : Nat.Prime 5).maxPrimeFac_eq_self]
  · rw [hc]; decide
  · decide

#print axioms single_section
#print axioms cover_section
end OrbitChain.Period
