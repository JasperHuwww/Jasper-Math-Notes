import OrbitSection
import OrbitBarrier

/- Prime seeds for general words. The ratios are in descending order.
   The local tests below concern the terminal seed, not the top. -/
namespace OrbitChain.SeedWord

open Period

def total (w : ℕ → ℕ) (s : ℕ) := ∏ i ∈ Finset.range s, w i

def Legal (w : ℕ → ℕ) (s : ℕ) :=
  ∀ i < s, 2 ∣ w i ∧ 2 ≤ w i

def Good (w : ℕ → ℕ) (s b p : ℕ) :=
  ∀ i ≤ s, ¬ productAt w i (s-i) * b ≡ offsetAt w i (s-i) [MOD p]

def Admissible (w : ℕ → ℕ) (s : ℕ) :=
  ∀ p : ℕ, p.Prime → p ≤ s+1 ∨ p ∣ total w s → ∃ b, Good w s b p

def Sifted (w : ℕ → ℕ) (s b L : ℕ) :=
  ∀ p : ℕ, p.Prime → p ≤ L ∨ p ∣ total w s → Good w s b p

variable {w u : ℕ → ℕ} {s b p i L M : ℕ}

theorem suffix_dvd (w : ℕ → ℕ) (hi : i ≤ s) :
    productAt w i (s-i) ∣ total w s := by
  unfold total
  conv_rhs => rw [← Nat.add_sub_of_le hi, Finset.prod_range_add]
  exact dvd_mul_left _ _

theorem unit (hb : Good w s b p) : ¬ p ∣ b := by
  simpa [productAt, offsetAt, Nat.modEq_zero_iff_dvd] using hb s le_rfl

theorem transfer {c : ℕ} (h : c ≡ b [MOD p]) (hb : Good w s b p) :
    Good w s c p :=
  fun i hi hh => hb i hi ((h.symm.mul_left _).trans hh)

theorem large (hp : p.Prime) (hl : s+1 < p) (hu : ¬ p ∣ total w s) :
    ∃ b, Good w s b p := by
  by_contra hn
  unfold Good at hn
  push Not at hn
  choose f hf he using hn
  have hh : (Finset.range p).card ≤ (Finset.Iic s).card := by
    refine Finset.card_le_card_of_injOn f (fun a _ => Finset.mem_Iic.mpr (hf a)) ?_
    intro a ha c hc hac
    have hu' := hp.coprime_iff_not_dvd.mpr
      (show ¬ p ∣ productAt w (f a) (s-f a) from fun h =>
        hu (h.trans (suffix_dvd w (hf a))))
    have hec := he c
    rw [← hac] at hec
    exact (Nat.ModEq.cancel_left_of_coprime hu' ((he a).trans hec.symm)).eq_of_lt_of_lt
      (Finset.mem_range.mp ha) (Finset.mem_range.mp hc)
  rw [Finset.card_range,Nat.card_Iic] at hh
  omega

theorem all_local (h : Admissible w s) (hp : p.Prime) : ∃ b, Good w s b p := by
  by_cases hn : p ≤ s+1 ∨ p ∣ total w s
  · exact h p hp hn
  push Not at hn
  exact large hp hn.1 hn.2

theorem prime_seeds (hD : total w s ≠ 0) (h : Admissible w s) (L N : ℕ) :
    ∃ b > N, b.Prime ∧ Sifted w s b L := by
  let S := Nat.primesLE L ∪ (total w s).primeFactors
  have hpr (p : ℕ) (hp : p ∈ S) : p.Prime := by
    rcases Finset.mem_union.mp hp with he | he
    · exact (Nat.mem_primesLE.mp he).2
    · exact Nat.prime_of_mem_primeFactors he
  have hs : ∀ p : ℕ, ∃ c, p.Prime → Good w s c p := by
    intro p
    by_cases hp : p.Prime
    · obtain ⟨b,hb⟩ := all_local h hp
      exact ⟨b,fun _ => hb⟩
    · exact ⟨0,fun h => (hp h).elim⟩
  choose c hc using hs
  obtain ⟨r, hr⟩ := Nat.chineseRemainderOfFinset c id S (fun p hp => (hpr p hp).ne_zero)
    (fun p hp q hq hne => (Nat.coprime_primes (hpr p hp) (hpr q hq)).mpr hne)
  have hcr : r.Coprime (∏ p ∈ S, p) := Nat.Coprime.prod_right fun p hp =>
    ((hpr p hp).coprime_iff_not_dvd.mpr
      (unit (transfer (hr p hp) (hc p (hpr p hp))))).symm
  obtain ⟨b,hb,hbp,hbr⟩ := Nat.forall_exists_prime_gt_and_modEq N
    (Finset.prod_ne_zero_iff.mpr (fun p hp => (hpr p hp).ne_zero)) hcr
  refine ⟨b,hb,hbp,fun p hp he => ?_⟩
  have hm : p ∈ S := by
    rcases he with he | he
    · exact Finset.mem_union_left _ (Nat.mem_primesLE.mpr ⟨he,hp⟩)
    · exact Finset.mem_union_right _ (Nat.mem_primeFactors.mpr ⟨hp,he,hD⟩)
  exact transfer ((hbr.of_dvd (Finset.dvd_prod_of_mem id hm)).trans (hr p hm)) (hc p hp)

theorem eq_at (hu : ∀ j < s, u j + 1 = w j * u (j+1)) (he : u s = b)
    (hi : i ≤ s) :
    u i + offsetAt w i (s-i) = productAt w i (s-i) * b := by
  simpa only [Nat.add_sub_of_le hi,he] using
    section_eq (i := i) (t := s-i) hu (by omega)

theorem iff_rough (hu : ∀ j < s, u j + 1 = w j * u (j+1)) (he : u s = b) :
    Good w s b p ↔ ∀ i ≤ s, ¬ p ∣ u i := by
  have hh (i : ℕ) (hi : i ≤ s) :
      productAt w i (s-i) * b ≡ offsetAt w i (s-i) [MOD p] ↔ p ∣ u i := by
    rw [← eq_at hu he hi, ← Nat.modEq_zero_iff_dvd]
    constructor
    · intro h
      exact Nat.ModEq.add_right_cancel' (offsetAt w i (s-i)) (by simpa only [zero_add])
    · intro h
      simpa only [zero_add] using h.add_right (offsetAt w i (s-i))
  exact ⟨fun h i hi hd => h i hi ((hh i hi).mpr hd),
    fun h i hi hd => h i hi ((hh i hi).mp hd)⟩

theorem path (hw : Legal w s) (hb : 1 ≤ b) :
    ∃ u : ℕ → ℕ, u s = b ∧ ∀ j < s, u j + 1 = w j * u (j+1) := by
  let f : ℕ → ℕ := Nat.rec b (fun t v => w (s-(t+1)) * v - 1)
  have he (t : ℕ) : f (t+1) = w (s-(t+1)) * f t - 1 := rfl
  have hpos (t : ℕ) (ht : t ≤ s) : 1 ≤ f t := by
    induction t with
    | zero => exact hb
    | succ t ih =>
      rw [he]
      have := Nat.mul_le_mul (hw (s-(t+1)) (by omega)).2 (ih (by omega))
      omega
  refine ⟨fun i => f (s-i),by simp only [Nat.sub_self]; exact rfl,fun i hi => ?_⟩
  have h := he (s-(i+1))
  rw [show s-(i+1)+1 = s-i by omega, Nat.sub_sub_self hi.le] at h
  have := hpos (s-i) (by omega)
  change f (s-i) + 1 = w i * f (s-(i+1))
  omega

theorem nonzero (hw : Legal w s) : total w s ≠ 0 :=
  Finset.prod_ne_zero_iff.mpr fun i hi => by
    have := (hw i (Finset.mem_range.mp hi)).2
    omega

theorem iff_prime_seeds (hw : Legal w s) :
    Admissible w s ↔ ∀ L N, ∃ b > N, b.Prime ∧ Sifted w s b L := by
  refine ⟨prime_seeds (nonzero hw),?_⟩
  intro h p hp _
  obtain ⟨b,_,_,hb⟩ := h p 0
  exact ⟨b,hb p hp (.inl le_rfl)⟩

theorem realize (hw : Legal w s) (ha : Admissible w s)
    (hp : b.Prime) (hb : M < b) (hd : total w s * b ≤ M^2)
    (hsize : 2^s * total w s < M) (hs : 1 ≤ s) (ht : Sifted w s b L) :
    Nat.gcd (total w s) (offsetAt w 0 s) = 1 ∧
    Uncovered L M s b (total w s) (offsetAt w 0 s) := by
  obtain ⟨u,he,hu⟩ := path hw hp.pos
  obtain ⟨c,_,hc,hct⟩ := prime_seeds (nonzero hw) ha M 0
  obtain ⟨v,hv,hv'⟩ := path hw hc.pos
  have hprod : productAt w 0 s = total w s := by simp [productAt,total]
  have htop : u 0 + offsetAt w 0 s = total w s * b := by
    simpa only [Nat.sub_zero,hprod] using eq_at hu he (Nat.zero_le s)
  have hoff : 1 ≤ offsetAt w 0 s := by
    have hh := Finset.single_le_sum (f := productAt w 0)
      (fun i (_ : i ∈ Finset.range s) => Nat.zero_le _)
      (Finset.mem_range.mpr (show 0 < s from hs))
    simpa [offsetAt,productAt] using hh
  have hcop (i : ℕ) (hi : i ≤ s) : (u i).Coprime (total w s) := by
    exact Nat.coprime_of_dvd fun p hpr hpu hpd =>
      (iff_rough hu he).mp (ht p hpr (.inr hpd)) i hi hpu
  have hex := exact_of_rough (L := L) u v w he hp hb (by omega)
    (fun i hi => ⟨(hw i hi).1,(hw i hi).2,hu i hi⟩) hsize hcop
    (fun i hi p hpr hl => (iff_rough hu he).mp (ht p hpr (.inl hl)) i hi)
    hv' (fun i hi p hpr hl => (iff_rough hv' hv).mp (hct p hpr (.inl hl)) i hi)
  change Nat.gcd (total w s) (total w s * b - u 0) = 1 ∧
    Uncovered L M s b (total w s) (total w s * b - u 0) at hex
  rwa [← htop,Nat.add_sub_cancel_left] at hex

theorem realize_near (hw : Legal w s) (ha : Admissible w s) (hs : 1 ≤ s)
    (hp : b.Prime) (hb : M < b) (hu : b ≤ 2*M) (hsize : 2^s * total w s < M)
    (ht : Sifted w s b L) :
    Nat.gcd (total w s) (offsetAt w 0 s) = 1 ∧
    Uncovered L M s b (total w s) (offsetAt w 0 s) := by
  apply realize hw ha hp hb _ hsize hs ht
  have hh : 2 ≤ 2^s := Nat.pow_le_pow_right (n := 2) (by decide) hs
  calc
    _ ≤ total w s * (2*M) := Nat.mul_le_mul_left _ hu
    _ = 2 * total w s * M := by ring
    _ ≤ M^2 := by rw [pow_two]; exact Nat.mul_le_mul_right _
                         ((Nat.mul_le_mul_right _ hh).trans hsize.le)

theorem near (hw : Legal w s) (hs : 1 ≤ s) (hp : b.Prime)
    (hb : M < b) (hu : b ≤ 2*M) (hsize : 2^s * total w s < M)
    (hl : s+1 ≤ L) (ht : Sifted w s b L) :
    Nat.gcd (total w s) (offsetAt w 0 s) = 1 ∧
    Uncovered L M s b (total w s) (offsetAt w 0 s) := by
  have ha : Admissible w s := fun p hpr he =>
    ⟨b,ht p hpr (he.imp_left fun h => h.trans hl)⟩
  exact realize_near hw ha hs hp hb hu hsize ht

theorem doubling (s : ℕ) : Admissible (fun _ => 2) s := by
  intro p hp _
  refine ⟨1,(iff_rough (u := fun _ => 1) (fun _ _ => rfl) rfl).mpr ?_⟩
  exact fun _ _ => hp.not_dvd_one

theorem alternating (n : ℕ) : Admissible Barrier.ratio (2*n) := by
  intro p hp _
  obtain ⟨a,ha⟩ := Barrier.local_seed hp
  have hn := Barrier.state_nonzero hp (ha a (Nat.ModEq.refl _))
  have hap : 1 ≤ a := Nat.pos_of_ne_zero (fun he => hn (he ▸ dvd_zero _))
  have he : Barrier.up a (2*n-2*n) = a := by rw [Nat.sub_self]; rfl
  refine ⟨a,(iff_rough (u := fun i => Barrier.up a (2*n-i))
    (Barrier.down_eq hap n) he).mpr ?_⟩
  exact fun i _ => Barrier.rough hp (ha a (Nat.ModEq.refl _)) hap _

theorem alternating_near {n : ℕ} (hn : 1 ≤ n) (hp : b.Prime) (hb : M < b)
    (hu : b ≤ 2*M) (hsize : 2^(2*n) * 244^n < M) (hl : 61 ≤ L)
    (hr : ∀ i ≤ 2*n, Rough L (Barrier.up b i)) :
    Uncovered L M (2*n) b (244^n) (offsetAt Barrier.ratio 0 (2*n)) := by
  have hw : Legal Barrier.ratio (2*n) := by
    intro i _
    unfold Barrier.ratio
    split <;> decide
  have he : Barrier.up b (2*n-2*n) = b := by rw [Nat.sub_self]; rfl
  have hd : total Barrier.ratio (2*n) = 244^n := Barrier.ratio_product n
  have ht : Sifted Barrier.ratio (2*n) b L := by
    intro p hpr h
    have hh : p ≤ L := by
      rcases h with h | h
      · exact h
      rw [hd] at h
      have hh := hpr.dvd_of_dvd_pow h
      rw [show 244 = 4*61 from rfl] at hh
      rcases hpr.dvd_mul.mp hh with h4 | h61
      · exact (Nat.le_of_dvd (by decide : 0 < 4) h4).trans (by omega)
      · exact (Nat.le_of_dvd (by decide : 0 < 61) h61).trans hl
    exact (iff_rough (u := fun i => Barrier.up b (2*n-i))
      (Barrier.down_eq hp.pos n) he).mpr (fun i _ => hr _ (by omega) p hpr hh)
  have hx := (realize_near hw (alternating n) (by omega) hp hb hu (by rwa [hd]) ht).2
  rwa [hd] at hx

theorem doubling_near (hs : 1 ≤ s) (hp : b.Prime) (hb : M < b)
    (hu : b ≤ 2*M) (hsize : 2^s * 2^s < M) (hl : 2 ≤ L)
    (hr : ∀ i ≤ s, Rough L (1 + 2^i * (b-1))) :
    Uncovered L M s b (2^s) (offsetAt (fun _ => 2) 0 s) := by
  let u := fun i => 1 + 2^(s-i)*(b-1)
  have he : u s = b := by simp [u]; have := hp.pos; omega
  have hw : Legal (fun _ => 2) s := fun _ _ => ⟨dvd_refl _,le_rfl⟩
  have hd : total (fun _ => 2) s = 2^s := by simp [total]
  have ha (i : ℕ) (hi : i < s) : u i + 1 = 2 * u (i+1) := by
    unfold u
    rw [show s-i = s-(i+1)+1 by omega, pow_succ]
    ring
  have ht : Sifted (fun _ => 2) s b L := by
    intro p hpr h
    have hh : p ≤ L := by
      rcases h with h | h
      · exact h
      rw [hd] at h
      exact (Nat.le_of_dvd (by decide : 0 < 2) (hpr.dvd_of_dvd_pow h)).trans hl
    exact (iff_rough ha he).mpr (fun i _ => hr _ (by omega) p hpr hh)
  have hx := (realize_near hw (doubling s) hs hp hb hu (by rwa [hd]) ht).2
  rwa [hd] at hx

#print axioms suffix_dvd
#print axioms unit
#print axioms transfer
#print axioms large
#print axioms all_local
#print axioms prime_seeds
#print axioms eq_at
#print axioms iff_rough
#print axioms path
#print axioms nonzero
#print axioms iff_prime_seeds
#print axioms realize
#print axioms realize_near
#print axioms near
#print axioms doubling
#print axioms alternating
#print axioms alternating_near
#print axioms doubling_near

end OrbitChain.SeedWord
