import OrbitSection
import OrbitCenters

/- Exact rational recurrences forced by a common large divisor. -/
namespace OrbitChain.Returns
open OrbitChain.Period OrbitChain.Centers

variable {u w z : ℕ → ℕ} {s m i j t e c q h : ℕ}

structure Segment (u w : ℕ → ℕ) (s e : ℕ) : Prop where
  primes : ∀ i ≤ s, 2*e < u i ∧ (u i).Prime
  ratios : ∀ i < s, 2 ∣ w i ∧ 2 ≤ w i ∧ u i+1 = w i*u (i+1)

def Mark (e c q x : ℕ) : Prop := e*x ≡ c [MOD q]

theorem prod_offset (hw : ∀ j < s, 2 ≤ w j) (hi : i+t ≤ s) :
    offsetAt w i t + 1 ≤ productAt w i t := by
  induction t with
  | zero => simp [offsetAt,productAt]
  | succ t ih =>
    have hh := Nat.mul_le_mul_left (productAt w i t) (hw (i+t) hi)
    have := ih (by omega)
    rw [show productAt w i (t+1) = productAt w i t * w (i+t) from Finset.prod_range_succ _ _,
        show offsetAt w i (t+1) = offsetAt w i t + productAt w i t from Finset.sum_range_succ _ _]
    omega

theorem equality_test (hw : ∀ j < s, 2 ≤ w j) (hi : i+t ≤ s)
    (ht : offsetAt w i t + 1 = productAt w i t) :
    ∀ j < t, w (i+j)=2 := by
  induction t with
  | zero => simp
  | succ t ih =>
    have hp := prod_offset hw (i := i) (t := t) (by omega)
    have hh := hw (i+t) hi
    rw [show productAt w i (t+1) = productAt w i t * w (i+t) from Finset.prod_range_succ _ _,
        show offsetAt w i (t+1) = offsetAt w i t + productAt w i t from Finset.sum_range_succ _ _] at ht
    have he : w (i+t) = 2 := by nlinarith
    rw [he] at ht
    intro j hj
    rcases (show j ≤ t by omega).eq_or_lt with rfl|hlt
    · exact he
    exact ih (by omega) (by omega) j hlt

theorem returned {b : ℕ} (hs : Segment u w s e) (hi : i+t ≤ s)
    (h0 : Mark e c q (u i)) (h1 : Mark e b q (u (i+t))) :
    c + e * offsetAt w i t ≡ productAt w i t * b [MOD q] := by
  have he := section_eq (fun j hj => (hs.ratios j hj).2.2) hi
  apply (h0.symm.add_right _).trans
  rw [← Nat.mul_add, he, Nat.mul_left_comm]
  exact h1.mul_left _

theorem fixed {b : ℕ} (hs : Segment u w s e) (hi : i+t ≤ s) (hc : c ≤ e) (hb : b ≤ e)
    (h0 : Mark e c q (u i)) (h1 : Mark e b q (u (i+t)))
    (hq : productAt w i t * e < q) :
    c + e * offsetAt w i t = productAt w i t * b := by
  have hp := prod_offset (fun j hj => (hs.ratios j hj).2.1) hi
  apply (returned hs hi h0 h1).eq_of_lt_of_lt
  · have := Nat.mul_le_mul_right e hp
    nlinarith
  exact lt_of_le_of_lt (Nat.mul_le_mul_left _ hb) hq

theorem translated_gap (hs : Segment u w s e) (hi : i+t ≤ s) (ht : 0 < t)
    (hc : e < c) (h0 : Mark e c q (u i)) (h1 : Mark e c q (u (i+t))) :
    q ≤ productAt w i t * c := by
  have hp := prod_offset (fun j hj => (hs.ratios j hj).2.1) hi
  have hh : 0 < offsetAt w i t := by
    cases t with
    | zero => omega
    | succ t =>
      have := prod_offset (fun j hj => (hs.ratios j hj).2.1) (i := i) (t := t) (by omega)
      rw [show offsetAt w i (t+1) = offsetAt w i t + productAt w i t from Finset.sum_range_succ _ _]
      omega
  have hl : c + e * offsetAt w i t < productAt w i t * c := by nlinarith
  by_contra! h
  exact hl.ne ((returned hs hi h0 h1).eq_of_lt_of_lt (hl.trans h) h)

theorem pure_gap (hs : Segment u w s 1) (hi : i+t ≤ s)
    (h0 : Mark 1 1 q (u i)) (h1 : Mark 1 1 q (u (i+t))) (hq : productAt w i t < q) :
    ∀ j < t, w (i+j) = 2 := by
  have hh := fixed hs hi le_rfl le_rfl h0 h1 (by simpa using hq)
  simp only [Nat.one_mul,Nat.mul_one] at hh
  exact equality_test (fun j hj => (hs.ratios j hj).2.1) hi (by omega)

structure Track (w z : ℕ → ℕ) (t e : ℕ) : Prop where
  small : ∀ j ≤ t, 0 < z j ∧ z j ≤ e ∧ (z j).Coprime e
  step : ∀ j < t, z j + e = w j * z (j+1)

structure Strip (w z : ℕ → ℕ) (t e : ℕ) : Prop where
  small : ∀ j ≤ t, 0 < z j ∧ z j ≤ e
  step : ∀ j < t, z j + e = w j * z (j+1)

theorem lift_strip {b : ℕ} (hw : ∀ j < t, 2 ≤ w j)
    (hc : 0 < c) (hce : c ≤ e)
    (he : c + e * offsetAt w 0 t = productAt w 0 t * b) :
    ∃ z, z 0 = c ∧ z t = b ∧ Strip w z t e := by
  induction t generalizing b with
  | zero =>
    simp [offsetAt,productAt] at he
    exact ⟨fun _ => c,rfl,he,fun _ _ => ⟨hc,hce⟩,by simp⟩
  | succ t ih =>
    have hprod := prod_offset hw (i := 0) (t := t) (by omega)
    rw [show productAt w 0 (t+1) = productAt w 0 t * w t by
          simpa [productAt] using Finset.prod_range_succ (fun j => w (0+j)) t,
        show offsetAt w 0 (t+1) = offsetAt w 0 t + productAt w 0 t from Finset.sum_range_succ _ _] at he
    let x := w t*b-e
    have hwb : e < w t*b := by
      by_contra! h
      have := Nat.mul_le_mul_left (productAt w 0 t) h
      rw [← Nat.mul_assoc,Nat.mul_comm _ e] at this
      rw [Nat.mul_add] at he
      omega
    have hx : x+e=w t*b := Nat.sub_add_cancel hwb.le
    have hprev : c + e * offsetAt w 0 t = productAt w 0 t * x := by
      rw [Nat.mul_add, Nat.mul_assoc (productAt w 0 t),← hx,Nat.mul_add, Nat.mul_comm e (productAt w 0 t)] at he
      omega
    obtain ⟨z,hz,hxt,hh⟩ := ih (fun i hi => hw i (by omega)) hprev
    obtain ⟨hxp,hxl⟩ := hh.small t le_rfl
    rw [hxt] at hxp hxl
    have hwt := hw t (by omega)
    have hb : 0 < b ∧ b ≤ e := by constructor <;> nlinarith
    let z' := fun j => if j=t+1 then b else z j
    refine ⟨z',by simp [z',hz],by simp [z'],?_,?_⟩
    · intro j hj
      unfold z'
      split
      · exact hb
      · exact hh.small j (by omega)
    · intro j hj
      rcases (show j ≤ t by omega).eq_or_lt with rfl|hlt
      · simp [z',hxt,hx]
      · simpa [z',show j≠t+1 by omega,hlt.ne] using hh.step j hlt

theorem lift_track {b : ℕ} (hw : ∀ j < t, 2 ≤ w j)
    (hc : 0 < c) (hce : c ≤ e) (hco : c.Coprime e)
    (he : c + e * offsetAt w 0 t = productAt w 0 t * b) :
    ∃ z, z 0 = c ∧ z t = b ∧ Track w z t e := by
  obtain ⟨z,hz,hb,hs⟩ := lift_strip hw hc hce he
  refine ⟨z,hz,hb,?_,hs.step⟩
  intro j hj
  refine ⟨(hs.small j hj).1,(hs.small j hj).2,?_⟩
  induction j with
  | zero => rwa [hz]
  | succ j ih =>
    exact (Nat.coprime_add_self_left.mpr (ih (by omega))).of_dvd_left
      (by rw [hs.step j hj]; exact dvd_mul_left _ _)

theorem letter_bound (ht : Track w z s e) (hi : i < s) : w i ≤ 2*e := by
  have hh := ht.step i hi
  have := Nat.le_mul_of_pos_right (w i) (ht.small (i+1) hi).1
  have := (ht.small i hi.le).2.1
  omega

theorem mod_future (hs : Segment u w s e) (ht : Track w z s e) (hij : i ≤ j) (hj : j < s) :
    e*u i ≡ z i [MOD w j] := by
  suffices hh : ∀ t ≤ j, e*u (j-t) ≡ z (j-t) [MOD w j] by
    simpa [Nat.sub_sub_self hij] using hh (j-i) (Nat.sub_le _ _)
  intro t hh
  induction t with
  | zero =>
    rw [Nat.sub_zero]
    apply Nat.ModEq.add_right_cancel' e
    rw [← Nat.mul_succ, Nat.succ_eq_add_one, (hs.ratios j hj).2.2,ht.step j hj,Nat.mul_left_comm e]
    exact (Nat.modEq_zero_iff_dvd.mpr (dvd_mul_right _ _)).trans
      (Nat.modEq_zero_iff_dvd.mpr (dvd_mul_right _ _)).symm
  | succ t ih =>
    have h := ih (by omega)
    rw [show j-t=j-(t+1)+1 by omega] at h
    apply Nat.ModEq.add_right_cancel' e
    rw [← Nat.mul_succ, Nat.succ_eq_add_one,(hs.ratios _ (show j-(t+1)<s by omega)).2.2,
        ht.step _ (by omega),Nat.mul_left_comm e]
    exact h.mul_left _

theorem no_common (hs : Segment u w s e) (ht : Track w z s e) (hij : i ≤ j) (hj : j < s) :
    (w j).Coprime (z i) := by
  have h := mod_future hs ht hij hj
  let g := Nat.gcd (w j) (z i)
  have hg1 : g ∣ w j := Nat.gcd_dvd_left _ _
  have hg2 : g ∣ z i := Nat.gcd_dvd_right _ _
  have hg : g ∣ e*u i := (h.dvd_iff hg1).mpr hg2
  obtain ⟨hl,hp⟩ := hs.primes i (by omega)
  have hw : (u i).Coprime (w j) := by
    apply hp.coprime_iff_not_dvd.mpr
    intro hd
    have := Nat.le_of_dvd (show 0 < w j by have := (hs.ratios j hj).2.1; omega) hd
    have := letter_bound ht hj
    omega
  have he : g ∣ e := (hw.symm.of_dvd_left hg1).dvd_of_dvd_mul_right hg
  have hg0 : g ∣ 1 := by
    have h0 := Nat.dvd_gcd hg2 he
    rwa [show Nat.gcd (z i) e = 1 from (ht.small i (by omega)).2.2] at h0
  exact Nat.eq_one_of_dvd_one hg0

/-- At repeated labels the later letter divides the earlier one. -/
theorem later_dvd (hs : Segment u w s e) (ht : Track w z s e) (hij : i < j)
    (hj : j < s) (hz : z i = z j) : w j ∣ w i := by
  apply (no_common hs ht hij hj).dvd_of_dvd_mul_right
  rw [← ht.step i (by omega),hz,ht.step j hj]
  exact dvd_mul_right _ _

def Reused (w : ℕ → ℕ) (s a d : ℕ) : Prop :=
  ∀ i, a ≤ i → i < a+d → ∃ j, a+d ≤ j ∧ j < s ∧ w i = w j

theorem deterministic {a d : ℕ} (hs : Segment u w s e) (ht : Track w z s e)
    (_had : a+d ≤ s) (hre : Reused w s a d)
    (hi : a ≤ i) (hij : i < j) (hj : j < a+d) (hz : z i = z j) :
    w i = w j ∧ z (i+1) = z (j+1) := by
  obtain ⟨k,hk,hks,he⟩ := hre i hi (by omega)
  have hd : w i ∣ w j := by
    rw [he]
    apply (no_common hs ht (i := j+1) (by omega) hks).dvd_of_dvd_mul_right
    rw [← ht.step j (by omega),← hz,ht.step i (by omega),he]
    exact dvd_mul_right _ _
  have heq := Nat.dvd_antisymm hd (later_dvd hs ht hij (by omega) hz)
  refine ⟨heq,?_⟩
  have hh := ht.step i (by omega)
  rw [heq,hz,ht.step j (by omega)] at hh
  exact (Nat.mul_left_cancel (show 0 < w j by have := (hs.ratios j (by omega)).2.1; omega) hh).symm

theorem reused_interval {d : ℕ} (hs : Segment u w s e) (ht : Track w z s e)
    (hd : (e+1)*d ≤ s) : ∃ a : ℕ, a+d ≤ s ∧ Reused w s a d := by
  by_contra! h
  have he (t : ℕ) (h1 : t ≤ e) :
      ∃ i, t*d ≤ i ∧ i < t*d+d ∧ ∀ j, t*d+d ≤ j → j < s → w i ≠ w j := by
    have hh := Nat.mul_le_mul_right d (show t+1 ≤ e+1 by omega)
    rw [Nat.succ_mul] at hh
    have := h (t*d) (by omega)
    unfold Reused at this
    push Not at this
    exact this
  choose! last hl using he
  let F (t : ℕ) := w (last t)/2
  have hh (t : ℕ) (h1 : t ≤ e) : last t < s := by
    have := hl t h1
    have hh' := Nat.mul_le_mul_right d (show t+1 ≤ e+1 by omega)
    rw [Nat.succ_mul] at hh'
    omega
  have hm : Set.MapsTo F ↑(Finset.Iic e) ↑(Finset.Icc 1 e) := by
    intro t ht'
    have h1 := hh t (Finset.mem_Iic.mp ht')
    have := letter_bound ht h1
    have := (hs.ratios _ h1).2.1
    apply Finset.mem_Icc.mpr
    unfold F
    omega
  obtain ⟨i,hi,j,hj,hij,hf⟩ := Finset.exists_ne_map_eq_of_card_lt_of_maps_to
    (by rw [Nat.card_Iic,Nat.card_Icc]; omega) hm
  have h1 := Finset.mem_Iic.mp hi
  have h2 := Finset.mem_Iic.mp hj
  have hx : w (last i) = w (last j) := by
    have := (hs.ratios _ (hh i h1)).1
    have := (hs.ratios _ (hh j h2)).1
    unfold F at hf
    omega
  rcases lt_or_gt_of_ne hij with hlt|hlt
  · have := Nat.mul_le_mul_right d hlt
    rw [Nat.succ_mul] at this
    exact (hl i h1).2.2 _ (this.trans (hl j h2).1) (hh j h2) hx
  · have := Nat.mul_le_mul_right d hlt
    rw [Nat.succ_mul] at this
    exact (hl j h2).2.2 _ (this.trans (hl i h1).1) (hh i h1) hx.symm

def Repeat (w : ℕ → ℕ) (s e d : ℕ) : Prop :=
  ∃ a k : ℕ, 1 ≤ k ∧ k ≤ e ∧ a+k+d ≤ s ∧
    ∀ j < d, w (a+j) = w (a+k+j)

theorem repeated {d : ℕ} (hs : Segment u w s e) (ht : Track w z s e)
    (hd : (e+1)*(e+d) ≤ s) : Repeat w s e d := by
  obtain ⟨a,hs',hre⟩ := reused_interval hs ht hd
  have hm : Set.MapsTo z ↑(Finset.Icc a (a+e)) ↑(Finset.Icc 1 e) := by
    intro i hi
    have := Finset.mem_Icc.mp hi
    have hh := ht.small i (by omega)
    exact Finset.mem_Icc.mpr ⟨hh.1,hh.2.1⟩
  have pair : ∃ i j, a ≤ i ∧ i < j ∧ j ≤ a+e ∧ z i = z j := by
    obtain ⟨i,hi,j,hj,hij,hf⟩ := Finset.exists_ne_map_eq_of_card_lt_of_maps_to
      (by rw [Nat.card_Icc,Nat.card_Icc]; omega) hm
    have := Finset.mem_Icc.mp hi
    have := Finset.mem_Icc.mp hj
    rcases lt_or_gt_of_ne hij with hlt|hlt
    · exact ⟨i,j,by omega,hlt,by omega,hf⟩
    exact ⟨j,i,by omega,hlt,by omega,hf.symm⟩
  obtain ⟨i,j,hi,hij,hj,hz⟩ := pair
  have he (l : ℕ) (hl : l ≤ d) : z (i+l) = z (j+l) := by
    induction l with
    | zero => exact hz
    | succ l ih =>
      exact (deterministic hs ht hs' hre (i := i+l) (j := j+l)
        (by omega) (by omega) (by omega) (ih (by omega))).2
  refine ⟨i,j-i,by omega,by omega,by omega,?_⟩
  intro l hl
  rw [Nat.add_sub_of_le hij.le]
  exact (deterministic hs ht hs' hre (i := i+l) (j := j+l)
    (by omega) (by omega) (by omega) (he l hl.le)).1

variable {B d L : ℕ} {T : Finset ℕ}

theorem shift (hs : Segment u w s e) (hi : i+t ≤ s) :
    Segment (fun j => u (i+j)) (fun j => w (i+j)) t e := by
  constructor
  · intro j hj
    exact hs.primes _ (by omega)
  · intro j hj
    simpa [Nat.add_assoc] using hs.ratios (i+j) (by omega)

def Small (e q x : ℕ) : Prop := ∃ c, 0 < c ∧ c ≤ e ∧ c.Coprime e ∧ Mark e c q x

theorem long_return (hs : Segment u w s e) (hi : i+t ≤ s)
    (h0 : Small e q (u i)) (h1 : Small e q (u (i+t)))
    (hq : productAt w i t * e < q) (hd : (e+1)*(e+d) ≤ t) :
    Repeat w s e d := by
  obtain ⟨c,hc,hce,hco,h0⟩ := h0
  obtain ⟨b,_,hbe,_,h1⟩ := h1
  have hh := fixed hs hi hce hbe h0 h1 hq
  have hs' := shift hs hi
  obtain ⟨z,_,_,ht⟩ := lift_track (fun j hj => (hs'.ratios j hj).2.1) hc hce hco
    (b := b) (by simpa [productAt,offsetAt] using hh)
  obtain ⟨a,k,hk,hke,ha,hr⟩ := repeated hs' ht hd
  refine ⟨i+a,k,hk,hke,by omega,?_⟩
  intro j hj
  simpa [Nat.add_assoc] using hr j hj

def bin (u : ℕ → ℕ) (m h i : ℕ) := (rank u i - m) / h

theorem close_product (hm : 1 ≤ m) (hp : Path (2^m) s u) (hs : Segment u w s e)
    (hh : 0 < h) (hi : i+t ≤ s) (hb : bin u m h i = bin u m h (i+t)) :
    productAt w i t < 2^h := by
  obtain ⟨h0,_,_,hu⟩ := rank_bounds hm hp (show i ≤ s by omega)
  obtain ⟨h1,_,hv,_⟩ := rank_bounds hm hp hi
  have hr : rank u i+1 ≤ h+rank u (i+t) := by
    have hl := Nat.div_mul_le_self (rank u (i+t)-m) h
    have hu' := (Nat.div_lt_iff_lt_mul hh).mp
      (Nat.lt_succ_self ((rank u i-m)/h))
    unfold bin at hb
    rw [hb,Nat.succ_mul] at hu'
    omega
  have he := section_eq (fun j hj => (hs.ratios j hj).2.2) hi
  have hc := prod_offset (fun j hj => (hs.ratios j hj).2.1) hi
  have hn := Nat.mul_le_mul_left (productAt w i t) hv
  rw [Nat.mul_succ] at hn
  have hh' := hu.trans_le (Nat.pow_le_pow_right (by decide : 0 < 2) hr)
  rw [pow_add] at hh'
  exact Nat.lt_of_mul_lt_mul_right (a := 2^rank u (i+t)) (by omega)

/-- Within each bin, indices are distinguished by their residues modulo B. -/
theorem pack (hm : 1 ≤ m) (hp : Path (2^m) s u) (hs : Segment u w s e)
    (hh : 0 < h) (hl : m ≤ L*h) (hb : 0 < B) (hT : ∀ i ∈ T, i ≤ s)
    (hg : ∀ i ∈ T, ∀ t, 0 < t → i+t ∈ T → productAt w i t < 2^h → t < B) :
    T.card ≤ L*B := by
  let f (i : ℕ) := (bin u m h i, i%B)
  have he (i j : ℕ) (hi : i ∈ T) (hj : j ∈ T) (hij : i < j) (hf : f i = f j) : False := by
    have h1 : bin u m h i = bin u m h j := congrArg Prod.fst hf
    have h2 : i ≡ j [MOD B] := congrArg Prod.snd hf
    have h3 := Nat.le_of_dvd (show 0 < j-i by omega) ((Nat.modEq_iff_dvd' hij.le).mp h2)
    have h4 : i+(j-i) ∈ T := by rwa [Nat.add_sub_of_le hij.le]
    have h5 := hg i hi _ (by omega) h4 (close_product hm hp hs hh (hT _ h4)
      (by rwa [Nat.add_sub_of_le hij.le]))
    omega
  rw [← Finset.card_range L,← Finset.card_range B,← Finset.card_product]
  apply Finset.card_le_card_of_injOn f
  · intro i hi
    have := rank_bounds hm hp (hT i hi)
    exact Finset.mem_product.mpr ⟨Finset.mem_range.mpr
      ((Nat.div_lt_iff_lt_mul hh).mpr (by omega)),Finset.mem_range.mpr (Nat.mod_lt i hb)⟩
  intro i hi j hj hf
  by_contra hn
  rcases lt_or_gt_of_ne hn with hlt | hlt
  · exact he i j hi hj hlt hf
  exact he j i hj hi hlt hf.symm

theorem count_translated (hm : 1 ≤ m) (hp : Path (2^m) s u) (hs : Segment u w s e)
    (hh : 0 < h) (hl : m ≤ L*h) (hc : e < c) (hq : 2^h*c ≤ q)
    (hT : ∀ i ∈ T, i ≤ s ∧ Mark e c q (u i)) : T.card ≤ L := by
  rw [← Nat.mul_one L]
  apply pack hm hp hs hh hl (by decide) (fun i hi => (hT i hi).1)
  intro i hi t ht hj hP
  have := translated_gap hs (hT _ hj).1 ht hc (hT _ hi).2 (hT _ hj).2
  have := Nat.mul_lt_mul_of_pos_right hP (show 0 < c by omega)
  omega

theorem count_ones (hm : 1 ≤ m) (hp : Path (2^m) s u) (hs : Segment u w s 1)
    (hh : 0 < h) (hl : m ≤ L*h) (hd : 0 < d) (hq : 2^h ≤ q)
    (hT : ∀ i ∈ T, i ≤ s ∧ Mark 1 1 q (u i))
    (hno : ¬∃ i, i+d ≤ s ∧ ∀ j < d, w (i+j)=2) : T.card ≤ L*d := by
  apply pack hm hp hs hh hl hd (fun i hi => (hT i hi).1)
  intro i hi t ht hj hP
  have hh' := (hT _ hj).1
  have hu := pure_gap hs hh' (hT _ hi).2 (hT _ hj).2 (hP.trans_le hq)
  by_contra! h
  exact hno ⟨i,by omega,fun j hj => hu j (hj.trans_le h)⟩

theorem count_small (hm : 1 ≤ m) (hp : Path (2^m) s u) (hs : Segment u w s e)
    (hh : 0 < h) (hl : m ≤ L*h) (he : 0 < e) (hq : 2^h*e ≤ q)
    (hT : ∀ i ∈ T, i ≤ s ∧ Small e q (u i))
    (hno : ¬Repeat w s e d) : T.card ≤ L*((e+1)*(e+d)) := by
  apply pack hm hp hs hh hl (by positivity) (fun i hi => (hT i hi).1)
  intro i hi t ht hj hP
  by_contra! h
  exact hno (long_return hs (hT _ hj).1 (hT _ hi).2 (hT _ hj).2
    ((Nat.mul_lt_mul_of_pos_right hP he).trans_le hq) h)

theorem of_path (he : 0 < e) (hM : 2*e ≤ 2^m) (hp : Path (2^m) s u) :
    ∃ w, Segment u w s e := by
  let a := fun i => (u i + 1) / u (i+1)
  have ho (j : ℕ) (hj : j ≤ s) : u j % 2 = 1 :=
    (hp.1 j hj).2.2.eq_two_or_odd.resolve_left (by have := (hp.1 j hj).1; omega)
  refine ⟨a,fun j hj => ⟨hM.trans_lt (hp.1 j hj).1,(hp.1 j hj).2.2⟩,?_⟩
  intro i hi
  have hm : u i + 1 = a i * u (i+1) :=
    (Nat.mul_div_cancel' (hp.2 i hi)).symm.trans (Nat.mul_comm _ _)
  have hd : 2 ∣ a i * u (i+1) := by rw [← hm]; have := ho i hi.le; omega
  have ha := (Nat.prime_two.dvd_mul.mp hd).resolve_right (by have := ho (i+1) hi; omega)
  have hh : 0 < a i := by
    by_contra! hle
    rw [Nat.eq_zero_of_le_zero hle, Nat.zero_mul] at hm
    omega
  exact ⟨ha,Nat.le_of_dvd hh ha,hm⟩

theorem prod_lower (hs : Segment u w s e) (hi : i+t ≤ s) :
    2^t ≤ productAt w i t := by
  induction t with
  | zero => simp [productAt]
  | succ t ih =>
    rw [pow_succ, show productAt w i (t+1) = productAt w i t * w (i+t) from Finset.prod_range_succ _ _]
    exact Nat.mul_le_mul (ih (by omega)) (hs.ratios (i+t) hi).2.1

theorem offset_lower (hs : Segment u w s e) (hi : i+t ≤ s) :
    2^t ≤ offsetAt w i t + 1 := by
  induction t with
  | zero => simp [offsetAt]
  | succ t ih =>
    have hh := prod_lower hs (i := i) (t := t) (by omega)
    have := ih (by omega)
    rw [pow_succ, show offsetAt w i (t+1) = offsetAt w i t + productAt w i t from Finset.sum_range_succ _ _]
    omega

/-- A signed numerator c-n with denominator a. No invertibility is assumed. -/
def Low (H q x : ℕ) : Prop :=
  ∃ a c n : ℕ, 0 < a ∧ a ≤ H ∧ c ≤ H ∧ n ≤ H ∧ a*x+n ≡ c [MOD q]

def Outside (H q x : ℕ) : Prop :=
  ∃ a c n : ℕ, 0 < a ∧ a ≤ H ∧ c ≤ H ∧ n ≤ H ∧ a*x+n ≡ c [MOD q] ∧
    (c ≤ n ∨ n+a < c)

theorem signed_eq {a b v n r H : ℕ}
    (hs : Segment u w s e) (hi : i+t ≤ s)
    (ha : a ≤ H) (hc : c ≤ H) (hn : n ≤ H)
    (hb : b ≤ H) (hv : v ≤ H) (hr : r ≤ H)
    (h0 : a*u i+n ≡ c [MOD q]) (h1 : b*u (i+t)+r ≡ v [MOD q])
    (hq : productAt w i t * (3*(H*H)) < q) :
    c*b + a*b*offsetAt w i t + productAt w i t*(r*a) =
      n*b + productAt w i t*(v*a) := by
  let P := productAt w i t
  let C := offsetAt w i t
  have hC : C+1 ≤ P := prod_offset (fun j hj => (hs.ratios j hj).2.1) hi
  have h0' : a*b*u i+n*b ≡ c*b [MOD q] := by
    rw [Nat.mul_right_comm,← Nat.add_mul]
    exact h0.mul_right b
  have h1' : a*b*u (i+t)+r*a ≡ v*a [MOD q] := by
    rw [Nat.mul_comm a,Nat.mul_right_comm,← Nat.add_mul]
    exact h1.mul_right a
  have hlift : c*b + a*b*C + P*(r*a) ≡ n*b + P*(v*a) [MOD q] := by
    apply ((h0'.symm.add_right _).add_right _).trans
    have hu : u i+C=P*u (i+t) := section_eq (fun j hj => (hs.ratios j hj).2.2) hi
    rw [Nat.add_comm _ (n*b),Nat.add_assoc (n*b),← Nat.mul_add,hu,
      Nat.mul_left_comm (a*b), Nat.add_assoc,← Nat.mul_add]
    exact (h1'.mul_left _).add_left _
  apply hlift.eq_of_lt_of_lt
  · apply lt_of_le_of_lt _ hq
    have hf := Nat.mul_le_mul (Nat.mul_le_mul ha hb) (show C ≤ P by omega)
    have hg := Nat.mul_le_mul_left P (Nat.mul_le_mul hr ha)
    have hj := Nat.mul_le_mul hc hb
    have hk := Nat.le_mul_of_pos_left (H*H) (show 0 < P by omega)
    change c*b + a*b*C + P*(r*a) ≤ P*(3*(H*H))
    nlinarith only [hf,hg,hj,hk]
  · apply lt_of_le_of_lt _ hq
    have hg := Nat.mul_le_mul_left P (Nat.mul_le_mul hv ha)
    have hj := Nat.mul_le_mul hn hb
    have hk := Nat.le_mul_of_pos_left (H*H) (show 0 < P by omega)
    change n*b + P*(v*a) ≤ P*(3*(H*H))
    nlinarith only [hg,hj,hk,Nat.zero_le (H*H)]

theorem signed_gap (hs : Segment u w s e) (hi : i+t ≤ s) (hd : 0 < d)
    (h0 : Low (2^d) q (u i)) (h1 : Outside (2^d) q (u (i+t)))
    (hq : productAt w i t * (3*(2^d*2^d)) < q) : t < 2*d := by
  obtain ⟨a,c,n,ha,ha',hc,hn,h0⟩ := h0
  obtain ⟨b,v,r,hb,hb',hv,hr,h1,hout⟩ := h1
  let P := productAt w i t
  let C := offsetAt w i t
  have heq : c*b+a*b*C+P*(r*a)=n*b+P*(v*a) :=
    signed_eq hs hi ha' hc hn hb' hv hr h0 h1 hq
  have hC : C+1 ≤ P := prod_offset (fun j hj => (hs.ratios j hj).2.1) hi
  by_contra! h
  have hh := Nat.pow_le_pow_right (by decide : 0 < 2) h
  rw [two_mul,pow_add] at hh
  rcases hout with hneg|hpos
  · have hl := Nat.mul_le_mul_left P (Nat.mul_le_mul_right a hneg)
    have hu : C ≤ 2^d := by
      have hh' : a*C ≤ n := by
        apply Nat.le_of_mul_le_mul_right _ hb
        nlinarith only [heq,hl,Nat.zero_le (c*b)]
      exact le_trans (Nat.le_mul_of_pos_left C ha) (hh'.trans hn)
    have hj : 2^t ≤ C+1 := offset_lower hs hi
    have hh' : 2 ≤ 2^d := by simpa using Nat.pow_le_pow_right (by decide : 0 < 2) hd
    nlinarith
  · have hlt : P < 2^d*2^d := by
      have h2 := Nat.mul_le_mul_left P (Nat.mul_le_mul_right a hpos)
      have h3 := Nat.mul_le_mul hc hb'
      have h4 := Nat.le_mul_of_pos_right P ha
      have h5 := Nat.mul_le_mul_left (a*b) hC
      have h6 := Nat.mul_pos ha hb
      nlinarith only [h2,h3,h4,h5,h6,heq,Nat.zero_le (n*b)]
    exact (lt_irrefl _) ((hh.trans (prod_lower hs hi)).trans_lt hlt)

theorem count_outside (hm : 1 ≤ m) (hp : Path (2^m) s u)
    (hh : 0 < h) (hl : m ≤ L*h) (hd : 0 < d)
    (hq : 2^h*(3*(2^d*2^d)) ≤ q)
    (hT : ∀ i ∈ T, i ≤ s ∧ Outside (2^d) q (u i)) : T.card ≤ L*(2*d) := by
  obtain ⟨w,hs⟩ := of_path (e := 1) (by decide)
    (by simpa using Nat.pow_le_pow_right (by decide : 0 < 2) hm) hp
  apply pack hm hp hs hh hl (by omega) (fun i hi => (hT i hi).1)
  intro i hi t _ hj hP
  obtain ⟨_,a,c,n,ha,ha',hc,hn,h0,_⟩ := hT i hi
  exact signed_gap hs (hT _ hj).1 hd ⟨a,c,n,ha,ha',hc,hn,h0⟩ (hT _ hj).2
    ((Nat.mul_lt_mul_of_pos_right hP (by positivity)).trans_le hq)

variable {H : ℕ}

def Inside (H q x : ℕ) : Prop :=
  ∃ a c : ℕ, 0 < a ∧ a ≤ H ∧ 0 < c ∧ c ≤ a ∧ Mark a c q x

theorem interior (hs : Segment u w s e) (hi : i+t ≤ s)
    (hd : 0 < d) (ht : 2*d ≤ t)
    (h0 : Low (2^d) q (u i)) (h1 : Low (2^d) q (u (i+t)))
    (hq : productAt w i t * (3*(2^d*2^d)) < q) : Inside (2^d) q (u (i+t)) := by
  obtain ⟨a,c,n,ha,ha',hc,hn,hh⟩ := h1
  have hh' : ¬(c ≤ n ∨ n+a < c) :=
    fun h => (signed_gap hs hi hd h0 ⟨a,c,n,ha,ha',hc,hn,hh,h⟩ hq).not_ge ht
  refine ⟨a,c-n,ha,ha',by omega,by omega,?_⟩
  apply Nat.ModEq.add_right_cancel' n
  rwa [Nat.sub_add_cancel (by omega)]

def Aligned (u w : ℕ → ℕ) (i t H q : ℕ) : Prop :=
  ∃ b z, 0 < b ∧ b ≤ H ∧ Strip (fun j => w (i+j)) z t b ∧
    ∀ j ≤ t, Mark b (z j) q (u (i+j))

theorem align (hs : Segment u w s e) (hi : i+t ≤ s)
    (h0 : Inside H q (u i)) (h1 : Inside H q (u (i+t)))
    (hq : productAt w i t * (3*(H*H)) < q) : Aligned u w i t H q := by
  obtain ⟨a,c,ha,ha',hc,hc',h0⟩ := h0
  obtain ⟨b,v,hb,hb',hv,hv',h1⟩ := h1
  have hh := signed_eq hs hi ha' (hc'.trans ha') (Nat.zero_le H) hb' (hv'.trans hb')
    (Nat.zero_le H) (by simpa [Mark] using h0) (by simpa [Mark] using h1) hq
  simp only [Nat.zero_mul,Nat.mul_zero,Nat.add_zero,Nat.zero_add] at hh
  have hd : a ∣ c*b := by
    apply (Nat.dvd_add_iff_left (dvd_mul_of_dvd_left (dvd_mul_right a b) (offsetAt w i t))).mpr
    rw [hh]
    exact dvd_mul_of_dvd_right (dvd_mul_left _ _) _
  obtain ⟨x,hx⟩ := hd
  have hx0 : 0 < x := by
    have := Nat.mul_pos hc hb
    by_contra! h
    rw [show x=0 by omega,mul_zero] at hx
    omega
  have hx1 : x ≤ b := by
    apply Nat.le_of_mul_le_mul_left _ ha
    rw [← hx]
    exact Nat.mul_le_mul_right b hc'
  have he : x+b*offsetAt w i t=productAt w i t*v := by
    apply Nat.mul_left_cancel ha
    rw [hx] at hh
    nlinarith only [hh]
  have hs' := shift hs hi
  obtain ⟨z,_,hz,ht⟩ := lift_strip (fun j hj => (hs'.ratios j hj).2.1) hx0 hx1
    (b := v) (by simpa [productAt,offsetAt] using he)
  refine ⟨b,z,hb,hb',ht,?_⟩
  intro j hj
  induction hj using Nat.decreasingInduction with
  | self => rwa [hz]
  | of_succ j hj ih =>
    apply Nat.ModEq.add_right_cancel' b
    rw [← Nat.mul_succ, Nat.succ_eq_add_one, (hs.ratios (i+j) (by omega)).2.2,ht.step j hj,
        Nat.mul_left_comm b,Nat.add_assoc i j 1]
    exact ih.mul_left _

theorem bin_falls (hm : 1 ≤ m) (hp : Path (2^m) s u) (h : ℕ) :
    Falling (bin u m h) s := by
  intro i j hij hj
  apply Nat.div_le_div_right
  apply Nat.sub_le_sub_right
  rcases hij.eq_or_lt with rfl|hlt
  · exact le_rfl
  exact (rank_strict hm hp hlt hj).le

theorem two_bins (hm : 1 ≤ m) (hp : Path (2^m) s u)
    (hh : 0 < h) (hl : m ≤ 2*h) (hs : 2*t ≤ s) :
    ∃ a : ℕ, a+t ≤ s ∧ bin u m h a = bin u m h (a+t) := by
  have hf := bin_falls hm hp h
  have h1 := hf 0 t (by omega) (by omega)
  have h2 := hf t (t+t) (by omega) (by omega)
  have h3 : bin u m h 0 < 2 := (Nat.div_lt_iff_lt_mul hh).mpr (by
    have := rank_bounds hm hp (i := 0) (by omega)
    omega)
  by_cases he : bin u m h 0 = bin u m h t
  · exact ⟨0,by omega,by simpa using he⟩
  exact ⟨t,by omega,by omega⟩

def Avoids (u : ℕ → ℕ) (i t H q : ℕ) : Prop :=
  ∀ j ≤ t, ¬Low H q (u (i+j))

def Alternative (u w : ℕ → ℕ) (s d q : ℕ) : Prop :=
  ∃ i t, d ≤ t ∧ i+t ≤ s ∧ (Avoids u i t (2^d) q ∨ Aligned u w i t (2^d) q)

/-- In at most two bins, select three ordered intervals. A hit in each
    forces alignment from the second hit through the third. -/
theorem alternative (hm : 1 ≤ m) (hp : Path (2^m) s u) (hs : Segment u w s e)
    (hh : 0 < h) (hl : m ≤ 2*h) (hd : 0 < d) (hlen : 12*d ≤ s)
    (hq : 2^h*(3*(2^d*2^d)) ≤ q) : Alternative u w s d q := by
  obtain ⟨a,ha,he⟩ := two_bins hm hp hh hl (t := 6*d) (by omega)
  have hf := bin_falls hm hp h
  have hb (j : ℕ) (hj : a ≤ j) (hj' : j ≤ a+6*d) : bin u m h j = bin u m h a := by
    have := hf a j hj (by omega)
    have := hf j (a+6*d) hj' ha
    omega
  have hsmall (i j : ℕ) (hi : a ≤ i) (hij : i ≤ j) (hj : j ≤ a+6*d) :
      productAt w i (j-i) * (3*(2^d*2^d)) < q := by
    apply lt_of_lt_of_le _ hq
    apply Nat.mul_lt_mul_of_pos_right _ (by positivity)
    apply close_product hm hp hs hh (by omega)
    exact (hb i hi (by omega)).trans (hb _ (by omega) (by omega)).symm
  by_cases hem : ∃ i, i+d ≤ s ∧ Avoids u i d (2^d) q
  · obtain ⟨i,hi,hh⟩ := hem
    exact ⟨i,d,le_rfl,hi,Or.inl hh⟩
  have hit (i : ℕ) (hi : i+d ≤ s) :
      ∃ j, i ≤ j ∧ j ≤ i+d ∧ Low (2^d) q (u j) := by
    have hn : ¬Avoids u i d (2^d) q := fun H => hem ⟨i,hi,H⟩
    unfold Avoids at hn
    push Not at hn
    obtain ⟨j,hj,h⟩ := hn
    exact ⟨i+j,by omega,by omega,h⟩
  obtain ⟨i,hi,hi',h0⟩ := hit a (by omega)
  obtain ⟨j,hj,hj',h1⟩ := hit (a+3*d) (by omega)
  obtain ⟨k,hk,hk',h2⟩ := hit (a+5*d) (by omega)
  have inside (r : ℕ) (hr : i+2*d ≤ r) (hr' : r ≤ a+6*d) (h3 : Low (2^d) q (u r)) :
      Inside (2^d) q (u r) := by
    have heq : i+(r-i) = r := by omega
    have := interior hs (i := i) (t := r-i) (by omega) hd (by omega) h0
      (by rwa [heq]) (hsmall i r hi (by omega) hr')
    rwa [heq] at this
  refine ⟨j,k-j,by omega,by omega,Or.inr ?_⟩
  exact align hs (by omega) (inside j (by omega) (by omega) h1)
    (by rw [show j+(k-j)=k by omega]; exact inside k (by omega) (by omega) h2)
    (hsmall j k (by omega) (by omega) (by omega))

theorem large_alternative (hm : 12*d ≤ m) (hp : Path (2^m) s u)
    (hs : Segment u w s e) (hd : 0 < d) (hlen : 12*d ≤ s) (hq : 2^m ≤ q) :
    Alternative u w s d q := by
  apply alternative (by omega : 1 ≤ m) hp hs (h := (m+1)/2) (by omega) (by omega) hd hlen
  have hh : (m+1)/2+(2+(d+d)) ≤ m := by omega
  have := Nat.pow_le_pow_right (by decide : 0 < 2) hh
  rw [pow_add,pow_add,pow_add] at this
  apply le_trans _ (this.trans hq)
  exact Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ (by decide : 3 ≤ 2^2))

theorem restrict_alternative (hp : Path (2^m) s u) (hs : Segment u w s e)
    (ht : Alternative u w s d q) :
    ∃ v a, Path (2^m) d v ∧ Segment v a d e ∧
      (Avoids v 0 d (2^d) q ∨ Aligned v a 0 d (2^d) q) := by
  obtain ⟨i,t,hdt,hi,hh⟩ := ht
  refine ⟨fun j => u (i+j), fun j => w (i+j),⟨?_,?_⟩,shift hs (by omega),?_⟩
  · intro j hj
    exact hp.1 _ (by omega)
  · intro j hj
    simpa [Nat.add_assoc] using hp.2 (i+j) (by omega)
  rcases hh with h|⟨b,z,hb,hb',hs',hz⟩
  · left
    intro j hj
    simpa only [Nat.zero_add] using h j (hj.trans hdt)
  right
  refine ⟨b,z,hb,hb',⟨fun j hj => hs'.small j (hj.trans hdt),?_⟩,?_⟩
  · intro j hj
    simpa only [Nat.zero_add] using hs'.step j (hj.trans_le hdt)
  · intro j hj
    simpa only [Nat.zero_add] using hz j (hj.trans hdt)

/-- For each scale the modulus is chosen before the path.
    One choice per scale suffices. -/
def Restricted : Prop :=
  ∀ K : ℕ, 1 ≤ K → ∃ N : ℕ, ∀ m ≥ N, ∃ q : ℕ, 2^m ≤ q ∧
    ∀ d : ℕ, 0 < d → ∀ u w : ℕ → ℕ, Path (2^m) d u → Segment u w d 1 →
      (Avoids u 0 d (2^d) q ∨ Aligned u w 0 d (2^d) q) → K*d < m

theorem orbit_cover_iff_restricted : OrbitCover ↔ Restricted := by
  rw [orbit_cover_iff_sublinear]
  constructor
  · intro ho K hk
    obtain ⟨N,h⟩ := ho K hk
    exact ⟨N,fun m hm => ⟨2^m,le_rfl,fun d _ u _ hp _ _ => h m hm d u hp⟩⟩
  intro hr K hk
  obtain ⟨N,h⟩ := hr (24*K) (by omega)
  refine ⟨max N (12*K),?_⟩
  intro m hm s u hp
  by_contra! hms
  let d := m/(12*K)
  have hk' : 0 < 12*K := by omega
  have hd : 0 < d := (Nat.le_div_iff_mul_le hk').mpr (by omega)
  have hh : d*(12*K) ≤ m := Nat.div_mul_le_self m _
  have hm' : 12*d ≤ m := by nlinarith
  have hs : 12*d ≤ s := Nat.le_of_mul_le_mul_left (by nlinarith) (show 0 < K by omega)
  have h2 : 2 ≤ 2^m := by
    simpa using Nat.pow_le_pow_right (by decide : 0 < 2) (show 1 ≤ m by omega)
  obtain ⟨w,hs'⟩ := of_path (e := 1) (by decide) (by simpa using h2) hp
  obtain ⟨q,hq,hq'⟩ := h m (by omega)
  obtain ⟨v,a,hp',ha,hv⟩ := restrict_alternative hp hs' (large_alternative hm' hp hs' hd hs hq)
  have ht := hq' d hd v a hp' ha hv
  have hx : m < (d+1)*(12*K) := (Nat.div_lt_iff_lt_mul hk').mp (Nat.lt_succ_self d)
  nlinarith

/-- The large part of each vertex on the aligned branch obeys a
    multiplicative recurrence with no additive term. -/
theorem quotient (hs : Segment u w s e) (hi : i+t ≤ s)
    (hq : 0 < q) (ha : Aligned u w i t H q) :
    ∃ (b : ℕ) (z y : ℕ → ℕ), 0 < b ∧ b ≤ H ∧ Strip (fun j => w (i+j)) z t b ∧
      (∀ j ≤ t, 0 < y j ∧ b*u (i+j) = q*y j + z j) ∧
      ∀ j < t, y j = w (i+j)*y (j+1) := by
  obtain ⟨b,z,hb,hb',hs',hz⟩ := ha
  have hex (j : ℕ) (hj : j ≤ t) : ∃ v, 0 < v ∧ b*u (i+j) = q*v + z j := by
    have hu := (hs.primes (i+j) (by omega)).2.one_lt
    have hlt : z j < b*u (i+j) := by
      have := Nat.mul_lt_mul_of_pos_left hu hb
      rw [mul_one] at this
      exact (hs'.small j hj).2.trans_lt this
    obtain ⟨v,hv⟩ := (Nat.modEq_iff_dvd' hlt.le).mp (hz j hj).symm
    refine ⟨v,?_,by omega⟩
    by_contra! h
    rw [show v=0 by omega,mul_zero] at hv
    omega
  choose! y hy using hex
  refine ⟨b,z,y,hb,hb',hs',hy,?_⟩
  intro j hj
  apply Nat.mul_left_cancel hq
  have he := (hs.ratios (i+j) (by omega)).2.2
  have hh := congrArg (b*·) he
  rw [Nat.mul_add,mul_one,(hy j hj.le).2,Nat.mul_left_comm b (w (i+j)),
    Nat.add_assoc i j 1,(hy (j+1) hj).2,Nat.add_assoc (q*y j),hs'.step j hj,Nat.mul_add] at hh
  rw [Nat.mul_left_comm q]
  exact Nat.add_right_cancel hh

#print axioms prod_offset
#print axioms equality_test
#print axioms returned
#print axioms fixed
#print axioms translated_gap
#print axioms pure_gap
#print axioms lift_strip
#print axioms lift_track
#print axioms letter_bound
#print axioms mod_future
#print axioms no_common
#print axioms later_dvd
#print axioms deterministic
#print axioms reused_interval
#print axioms repeated
#print axioms shift
#print axioms long_return
#print axioms close_product
#print axioms pack
#print axioms count_translated
#print axioms count_ones
#print axioms count_small
#print axioms of_path
#print axioms prod_lower
#print axioms offset_lower
#print axioms signed_eq
#print axioms signed_gap
#print axioms count_outside
#print axioms interior
#print axioms align
#print axioms bin_falls
#print axioms two_bins
#print axioms alternative
#print axioms large_alternative
#print axioms restrict_alternative
#print axioms orbit_cover_iff_restricted
#print axioms quotient

end OrbitChain.Returns
