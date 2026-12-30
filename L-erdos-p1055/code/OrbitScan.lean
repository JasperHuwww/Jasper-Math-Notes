import OrbitCenters

/- A test with one terminal band, adjacent gcd checks and a smaller
   prime cutoff. All size estimates below are in natural numbers. -/
namespace OrbitChain.Centers

variable {x D A b n d r i : ℕ}

def orbit (D A i : ℕ) := (fun x => x - Nat.gcd D x)^[i] A

def SmallHit (D A b n d r : ℕ) : Prop :=
  ∃ i < d, ∃ p ∈ Nat.primesLE (2^n),
    p^(2*r) < 2^(n+(n+1)*r) ∧
      D*b ≡ orbit D A i [MOD p*Nat.gcd D (orbit D A i)]

def Simple (D A b n d r : ℕ) : Prop :=
  Nat.gcd D A = 1 ∧ A < D ∧ 2^d*D < 2^n ∧ D^r < 2^n ∧
  b.Prime ∧ 2^n < b ∧ b < 2^(n+1) ∧ orbit D A d = 0 ∧
  (∀ i < d, 0 < orbit D A i ∧
    2*Nat.gcd D (orbit D A i) ∣ Nat.gcd D (orbit D A (i+1))) ∧
  ¬ SmallHit D A b n d r

theorem small_factor {g v : ℕ} (hg : g = Nat.gcd D x)
    (hD : 0 < D) (hc : D^r < 2^n) (hb : b < 2^(n+1))
    (hv : g*v + x = D*b) (hl : 1 < v) (hu : v < (2^n)^2) (hn : ¬v.Prime) :
    ∃ p ∈ Nat.primesLE (2^n), p^(2*r) < 2^(n+(n+1)*r) ∧
      D*b ≡ x [MOD p*Nat.gcd D x] := by
  have hh := Nat.minFac_sq_le_self (by omega : 0 < v) hn
  have hp : v.minFac ≤ 2^n := by
    by_contra! h
    exact (hh.trans_lt hu).not_ge (Nat.pow_le_pow_left h.le 2)
  have hg' : 0 < g := hg ▸ Nat.gcd_pos_of_pos_left _ hD
  have hv' : v ≤ D*b := by have := Nat.le_mul_of_pos_left v hg'; omega
  refine ⟨v.minFac,Nat.mem_primesLE.mpr ⟨hp,Nat.minFac_prime (by omega)⟩,?_,?_⟩
  · rw [pow_mul,pow_add, pow_mul]
    have h1 := Nat.pow_le_pow_left (hh.trans hv') r
    rw [mul_pow] at h1
    exact h1.trans_lt (Nat.mul_lt_mul_of_lt_of_le hc
      (Nat.pow_le_pow_left hb.le r) (Nat.pow_pos (Nat.two_pow_pos _)))
  · apply Nat.ModEq.symm
    apply (Nat.modEq_iff_dvd' (show x ≤ D*b by omega)).mpr
    rw [← hg,← hv,Nat.add_sub_cancel,Nat.mul_comm g]
    exact mul_dvd_mul (Nat.minFac_dvd v) (dvd_refl _)

theorem product_size (hd : 1 ≤ d) (hc : 2^d*D < 2^n) (hb : b < 2^(n+1)) :
    D*b < (2^n)^2 := by
  have hi : 2 ≤ 2^d := by simpa using Nat.pow_le_pow_right (by decide : 0 < 2) hd
  apply lt_of_le_of_lt (Nat.mul_le_mul_left D hb.le)
  rw [pow_succ, sq]
  have h2 := (Nat.mul_le_mul_right D hi).trans_lt hc
  rw [show D * (2^n * 2) = 2*D*2^n by ring]
  exact Nat.mul_lt_mul_of_pos_right h2 (Nat.two_pow_pos _)

theorem of_simple (hd : 1 ≤ d) (hs : Simple D A b n d r) :
    Uncovered (2^n) (2^n) d b D A := by
  obtain ⟨hg,hA,hsz,hcost,hb,hb',hb'',hend,hedge,hmiss⟩ := hs
  have hD : 0 < D := by omega
  have htop := product_size hd hsz hb''
  let X := orbit D A
  let H := fun i => Nat.gcd D (X i)
  let u := fun i => (D*b-X i)/H i
  let a := fun i => H (i+1)/H i
  have h0 : X 0 = A := rfl
  have hh0 : H 0 = 1 := hg
  have hhd : H d = D := by unfold H X; rw [hend,Nat.gcd_zero_right]
  have hpos (i : ℕ) : 0 < H i := Nat.gcd_pos_of_pos_left _ hD
  have hle (i : ℕ) : X i ≤ A := by
    induction i with
    | zero => exact le_rfl
    | succ i ih =>
      change (fun x => x-Nat.gcd D x)^[i+1] A ≤ A
      rw [Function.iterate_succ_apply']
      exact (Nat.sub_le _ _).trans ih
  have he (i : ℕ) : H i * u i + X i = D*b := by
    have hl := (hle i).trans (hA.le.trans (Nat.le_mul_of_pos_right _ hb.pos))
    have hdiv : H i ∣ D*b-X i := Nat.dvd_sub
      (dvd_mul_of_dvd_left (Nat.gcd_dvd_left D _) b) (Nat.gcd_dvd_right D _)
    exact (congrArg (· + X i) (Nat.mul_div_cancel' hdiv)).trans (Nat.sub_add_cancel hl)
  have he0 : D*b-u 0 = A := by
    have := he 0
    rw [h0,hh0,Nat.one_mul] at this
    omega
  have heb : u d = b := by
    have hh := he d
    rw [hhd,show X d=0 from hend,Nat.add_zero] at hh
    exact Nat.mul_left_cancel hD hh
  have hu (i : ℕ) (hi : i ≤ d) : 2^n < u i ∧ u i < (2^n)^2 ∧ (u i).Prime := by
    have h1 : 2^n < u i := by
      by_contra! hn
      have := Nat.mul_le_mul (Nat.le_of_dvd hD (Nat.gcd_dvd_left D (X i))) hn
      have hh := Nat.mul_le_mul_left D (show 2^n+1 ≤ b by omega)
      rw [Nat.mul_add,Nat.mul_one] at hh
      have := he i
      have := hle i
      unfold H at *
      omega
    have h2 : u i < (2^n)^2 := by
      have := Nat.le_mul_of_pos_left (u i) (hpos i)
      have := he i
      omega
    refine ⟨h1,h2,?_⟩
    rcases hi.eq_or_lt with rfl|hi
    · rwa [heb]
    by_contra hn
    have hv := (show 1 ≤ 2^n from Nat.two_pow_pos _).trans_lt h1
    exact hmiss ⟨i,hi,small_factor rfl hD hcost hb'' (he i) hv h2 hn⟩
  have hmul (i : ℕ) (hi : i < d) : H i * a i = H (i+1) := by
    have hdv : 2*H i ∣ H (i+1) := (hedge i hi).2
    exact Nat.mul_div_cancel' (dvd_trans (dvd_mul_left _ 2) hdv)
  have ha (i : ℕ) (hi : i < d) :
      2 ∣ a i ∧ 2 ≤ a i ∧ u i+1 = a i*u (i+1) := by
    have hdv : 2*H i ∣ H (i+1) := (hedge i hi).2
    rw [Nat.mul_comm,← hmul i hi] at hdv
    have hv := Nat.dvd_of_mul_dvd_mul_left (hpos i) hdv
    have hh : 0 < a i := by
      by_contra! hn
      have hh := hmul i hi
      rw [Nat.eq_zero_of_le_zero hn,Nat.mul_zero] at hh
      exact (hpos _).ne hh
    have hx : X (i+1)+H i = X i := by
      change (fun x => x-Nat.gcd D x)^[i+1] A + H i = X i
      rw [Function.iterate_succ_apply']
      exact Nat.sub_add_cancel (Nat.le_of_dvd (hedge i hi).1 (Nat.gcd_dvd_right D _))
    refine ⟨hv,Nat.le_of_dvd hh hv,?_⟩
    apply Nat.mul_left_cancel (hpos i)
    rw [Nat.mul_add,Nat.mul_one,← Nat.mul_assoc,hmul i hi]
    have := he i
    have := he (i+1)
    omega
  have hprod (j : ℕ) (hj : j ≤ d) : (∏ i ∈ Finset.range j, a i) = H j := by
    induction j with
    | zero => simp [hh0]
    | succ j ih =>
      rw [Finset.prod_range_succ,ih (by omega),hmul j hj]
  have hP : (∏ i ∈ Finset.range d, a i) = D := (hprod d le_rfl).trans hhd
  have hcop (i : ℕ) (hi : i ≤ d) : (u i).Coprime (∏ j ∈ Finset.range d, a j) := by
    rw [hP]
    apply (hu i hi).2.2.coprime_iff_not_dvd.mpr
    intro hdv
    exact (hu i hi).1.not_ge ((Nat.le_of_dvd hD hdv).trans
      ((Nat.le_mul_of_pos_left D (Nat.two_pow_pos d)).trans hsz.le))
  have hr (i : ℕ) (hi : i ≤ d) := rough_of_prime (hu i hi).1 (hu i hi).2.2
  have hh := (exact_of_rough u u a heb hb hb' (hu 0 (Nat.zero_le _)).2.1 ha
    (by rwa [hP]) hcop hr (fun i hi => (ha i hi).2.2) hr).2
  change Uncovered (2^n) (2^n) d b (∏ i ∈ Finset.range d, a i)
    ((∏ i ∈ Finset.range d, a i)*b-u 0) at hh
  rwa [hP,he0] at hh

theorem to_simple (hg : Nat.gcd D A = 1) (hc : D^r < 2^n) (hu : b < 2^(n+1))
    (h : Uncovered (2^n) (2^n) d b D A) : Simple D A b n d r := by
  obtain ⟨_,hsz,hA,hend,hcard,_,hnest,_,hb,hl,_,_,hm⟩ := h
  let X := orbit D A
  let V := (Finset.Iic d).image X
  have inj : Set.InjOn X ↑(Finset.Iic d) :=
    Finset.card_image_iff.mp (by rw [Nat.card_Iic]; exact hcard)
  have hn (i : ℕ) (hi : i < d) : 0 < X i := by
    by_contra! h
    have := inj (Finset.mem_Iic.mpr hi.le) (Finset.mem_Iic.mpr le_rfl)
      ((Nat.eq_zero_of_le_zero h).trans (show X d=0 from hend).symm)
    omega
  have hmem (i : ℕ) (hi : i ≤ d) : X i ∈ V :=
    Finset.mem_image.mpr ⟨i,Finset.mem_Iic.mpr hi,rfl⟩
  refine ⟨hg,hA,hsz,hc,hb,hl,hu,hend,?_,?_⟩
  · intro i hi
    have hh : X (i+1) < X i := by
      change (fun x => x-Nat.gcd D x)^[i+1] A < X i
      rw [Function.iterate_succ_apply']
      exact Nat.sub_lt (hn i hi) (Nat.gcd_pos_of_pos_left _ (by omega : 0 < D))
    exact ⟨hn i hi,(hnest _ (hmem _ hi) _ (hmem _ hi.le) hh).1⟩
  · rintro ⟨i,hi,p,hp,_,hx⟩
    exact hm ⟨X i,Finset.mem_erase.mpr ⟨(hn i hi).ne',hmem i hi.le⟩,p,hp,hx⟩

def Scan (K r n : ℕ) : Prop :=
  ∃ D A b : ℕ, Simple D A b n (radius (K*r) n) r

theorem scan_iff (hk : 1 ≤ K) (hr : 1 ≤ r) (hn : 16*(K*r) ≤ n) :
    Scan K r n ↔ One K r n := by
  have hd := (radius_fits (hk.trans (Nat.le_mul_of_pos_right K hr)) hn).1
  constructor
  · rintro ⟨D,A,b,h⟩
    have ht := of_simple hd h
    obtain ⟨hg,_,_,hc,_,hl,hu,_⟩ := h
    exact ⟨b,hl,hu,D,A,hg,hc,ht⟩
  · rintro ⟨b,_,hu,D,A,hg,hc,ht⟩
    exact ⟨D,A,b,to_simple hg hc hu ht⟩

/-- Only one parameter pair is needed per desired density. -/
def ScanSparse : Prop :=
  ∀ L : ℕ, 1 ≤ L → ∃ K r N : ℕ, L ≤ K ∧ 1 ≤ r ∧
    ∀ m ≥ N, ∀ T : Finset ℕ, (∀ n ∈ T, m ≤ n ∧ n < 2*m ∧ Scan K r n) →
      2*L*T.card ≤ m

theorem orbit_cover_iff_scan : OrbitCover ↔ ScanSparse := by
  rw [orbit_cover_iff_single]
  constructor
  · intro hs L hL
    obtain ⟨K,r,N,hk,hr,ht⟩ := hs L hL
    refine ⟨K,r,max N (16*(K*r)),hk,hr,?_⟩
    intro m hm T hT
    apply ht m (by omega)
    intro n hn
    obtain ⟨hl,hu,hh⟩ := hT n hn
    exact ⟨hl,hu,(scan_iff (hL.trans hk) hr (by omega)).mp hh⟩
  · intro hs L hL
    obtain ⟨K,r,N,hk,hr,ht⟩ := hs L hL
    refine ⟨K,r,max N (16*(K*r)),hk,hr,?_⟩
    intro m hm T hT
    apply ht m (by omega)
    intro n hn
    obtain ⟨hl,hu,hh⟩ := hT n hn
    exact ⟨hl,hu,(scan_iff (hL.trans hk) hr (by omega)).mpr hh⟩

#print axioms small_factor
#print axioms product_size
#print axioms of_simple
#print axioms to_simple
#print axioms scan_iff
#print axioms orbit_cover_iff_scan
end OrbitChain.Centers
