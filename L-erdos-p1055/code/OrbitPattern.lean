import OrbitThree

/- Variable-modulus checks for repeated binary words and arbitrary
   collections of binary blocks at the end of any doubling run. -/
namespace OrbitChain.Contact.Pattern
open OrbitChain.Period

variable {b n L k d t h p r a x T Q : ℕ}

def Ladder (n L : ℕ) : Prop :=
  2^(L+1) < n ∧ ∀ j ≤ L, (1+2^j*n).Prime

/-- A signed power discrepancy, without subtraction on naturals. -/
def Flip (n x : ℕ) : Prop :=
  ∃ a : ℕ, n + 2^a = x ∨ x + 2^a = n

theorem coprime_shift (hp : Ladder n L) (hd : 0 < d) (hdL : d ≤ L+1)
    (hQ : Q ≤ 2^(L+1)+1) (hper : 2^d ≡ 1 [MOD Q]) (a : ℕ) :
    (n+2^a).Coprime Q := by
  let g := Nat.gcd (n+2^a) Q
  have hg1 : g ∣ n+2^a := Nat.gcd_dvd_left _ _
  have hg2 : g ∣ Q := Nat.gcd_dvd_right _ _
  have hpos : 0 < g := Nat.gcd_pos_of_pos_left Q (Nat.add_pos_right n (Nat.two_pow_pos a))
  change g = 1
  by_contra hn
  have hQ' : 0 < Q := by
    by_contra! h
    rw [show Q=0 by omega] at hper
    have := Nat.pow_le_pow_right (by decide : 0 < 2) hd
    simp [Nat.ModEq] at hper
    omega
  have := Nat.le_of_dvd hQ' hg2
  have := hp.1
  apply negative_shift (b := n+1) (v := 0) (w := n) (by simp)
    (by simpa using hp.2) (by omega : 1 < g) (by omega) hd hdL
    (hper.of_dvd hg2) a hg1

theorem minus_coprime (hp : Ladder n L) (hd : 0 < d) (hdL : d ≤ L+1)
    (hx : n+2^a=x) : x.Coprime (2^d-1) := by
  rw [← hx]
  have hle := Nat.pow_le_pow_right (by decide : 0 < 2) hdL
  exact coprime_shift hp hd hdL ((Nat.sub_le (2^d) 1).trans (hle.trans (Nat.le_succ _)))
    ((Nat.modEq_iff_dvd' (Nat.two_pow_pos d)).mpr (dvd_refl _)).symm a

theorem flip_coprime (hp : Ladder n L) (hk : 0 < k) (hkL : 2*k ≤ L+1)
    (hx : Flip n x) : x.Coprime (2^k+1) := by
  have hle := Nat.pow_le_pow_right (by decide : 0 < 2) (show k ≤ L+1 by omega)
  have hc := coprime_shift hp (by omega : 0 < 2*k) hkL (by omega) (square_period k)
  obtain ⟨a,ha|ha⟩ := hx
  · rw [← ha]
    exact hc a
  have hh := hc (a+k)
  rw [← ha,pow_add,Nat.add_assoc,Nat.add_comm (2^a),← Nat.mul_succ,Nat.coprime_add_mul_right_left] at hh
  exact hh

theorem plus_period (hk : 0 < k) (hd : 2^k+1 ∣ 2^h-1) : 2*k ∣ h := by
  have hf : 2^k+1 ∣ 2^(2*k)-1 :=
    (Nat.modEq_iff_dvd' (Nat.two_pow_pos _)).mp (square_period k).symm
  have hg := Nat.dvd_gcd hf hd
  rw [Nat.pow_sub_one_gcd_pow_sub_one] at hg
  have hg0 : 0 < Nat.gcd (2*k) h := Nat.gcd_pos_of_pos_left _ (by omega)
  have hpos : 0 < 2^Nat.gcd (2*k) h-1 := by
    have := Nat.pow_le_pow_right (by decide : 0 < 2) hg0
    omega
  have hbig := Nat.le_of_dvd hpos hg
  have hlt : k < Nat.gcd (2*k) h := by
    by_contra! hn
    have := Nat.pow_le_pow_right (by decide : 0 < 2) hn
    omega
  have hdiv := Nat.gcd_dvd_left (2*k) h
  have he : Nat.gcd (2*k) h = 2*k := by
    by_contra hn
    obtain ⟨j,hj⟩ := hdiv
    have hj2 : 2 ≤ j := by
      by_contra! h
      interval_cases j <;> simp at hj <;> omega
    have := Nat.mul_le_mul_left (Nat.gcd (2*k) h) hj2
    omega
  rw [← he]
  exact Nat.gcd_dvd_right _ _


def Periodic (x T h : ℕ) : Prop := 2^T-1 ∣ x*(2^h-1)

def Retains (B T h : ℕ) : Prop :=
  ∀ d : ℕ, 0 < d → d ≤ B → d ∣ T → d ∣ h

theorem minus_retains (hp : Ladder n L) (hx : n+2^a=x)
    (ht : Periodic x T h) : Retains (L+1) T h := by
  intro d hd hdL hdT
  have hh := dvd_trans (Nat.pow_sub_one_dvd_pow_sub_one 2 hdT) ht
  exact (Nat.pow_sub_one_dvd_pow_sub_one_iff (by decide : 1 < 2)).mp
    ((minus_coprime hp hd hdL hx).symm.dvd_of_dvd_mul_left hh)

theorem flip_even (hp : Ladder n L) (hx : Flip n x) (ht : Periodic x T h)
    (hk : 0 < k) (hkL : 2*k ≤ L+1) (hkT : 2*k ∣ T) : 2*k ∣ h := by
  have hf : 2^k+1 ∣ 2^(2*k)-1 :=
    (Nat.modEq_iff_dvd' (Nat.two_pow_pos _)).mp (square_period k).symm
  have hh := hf.trans ((Nat.pow_sub_one_dvd_pow_sub_one 2 hkT).trans ht)
  exact plus_period hk ((flip_coprime hp hk hkL hx).symm.dvd_of_dvd_mul_left hh)

theorem flip_retains (hp : Ladder n L) (hx : Flip n x) (ht : Periodic x T h)
    (he : 2 ∣ T) : Retains ((L+1)/2) T h := by
  intro d hd hdL hdT
  by_cases hh : 2 ∣ d
  · obtain ⟨k,rfl⟩ := hh
    exact flip_even hp hx ht (by omega) (by omega) hdT
  have hc := Nat.prime_two.coprime_iff_not_dvd.mpr hh
  exact dvd_trans (dvd_mul_left d 2) (flip_even hp hx ht hd (by omega)
    (hc.mul_dvd_of_dvd_of_dvd he hdT))

variable {B : ℕ}

theorem obstruction (hr : Retains B (h*t) h) (hh : 0 < h)
    (hp : p.Prime) (hd : p ∣ t) :
    ∃ a : ℕ, p^a ∣ h ∧ ¬ p^(a+1) ∣ h ∧ p^(a+1) ∣ h*t ∧ B < p^(a+1) := by
  obtain ⟨a,u,hu,he⟩ := Nat.exists_eq_pow_mul_and_not_dvd hh.ne' p hp.ne_one
  have ha : p^a ∣ h := ⟨u,he⟩
  have hf : ¬ p^(a+1) ∣ h := by
    rw [pow_succ,he]
    exact fun hx => hu (Nat.dvd_of_mul_dvd_mul_left (pow_pos hp.pos _) hx)
  have hc : p^(a+1) ∣ h*t := by
    rw [pow_succ]
    exact Nat.mul_dvd_mul ha hd
  refine ⟨a,ha,hf,hc,?_⟩
  by_contra! h
  exact hf (hr _ (pow_pos hp.pos _) h hc)

theorem one_prime (hr : Retains B (h*t) h) (hh : 0 < h)
    (ht : 1 < t) (hsize : h*t < (B+1)^2) :
    ∃ p a j u : ℕ, p.Prime ∧ 0 < j ∧ t = p^j ∧ h = p^a*u ∧
      ¬ p ∣ u ∧ B < p^(a+1) ∧ (B+1)*(u*p^(j-1)) ≤ h*t := by
  let p := t.minFac
  have hp : p.Prime := Nat.minFac_prime ht.ne'
  have hd : p ∣ t := Nat.minFac_dvd _
  obtain ⟨a,ha,hna,hda,hla⟩ := obstruction hr hh hp hd
  have hone (q : ℕ) (hq : q.Prime) (hqt : q ∣ t) : q = p := by
    by_contra hn
    obtain ⟨r,_,_,hdr,hlr⟩ := obstruction hr hh hq hqt
    have hc := Nat.coprime_pow_primes (r+1) (a+1) hq hp hn
    have hbd := Nat.le_of_dvd (Nat.mul_pos hh (by omega : 0 < t))
      (hc.mul_dvd_of_dvd_of_dvd hdr hda)
    rw [pow_two] at hsize
    exact hsize.not_ge ((Nat.mul_le_mul hlr hla).trans hbd)
  let j := t.primeFactorsList.length
  have hj : t = p^j := Nat.eq_prime_pow_of_unique_prime_dvd (by omega : t ≠ 0)
    (fun {q} hq hqt => hone q hq hqt)
  have hj0 : 0 < j := by
    by_contra! hn
    rw [show j=0 by omega,pow_zero] at hj
    omega
  obtain ⟨u,hu⟩ := ha
  have hnp : ¬ p ∣ u := by
    intro h
    apply hna
    rw [hu,pow_succ]
    exact Nat.mul_dvd_mul_left _ h
  refine ⟨p,a,j,u,hp,hj0,hj,hu,hnp,hla,?_⟩
  apply le_trans (Nat.mul_le_mul_right _ hla)
  have he : p*p^(j-1) = t := by rw [← pow_succ',Nat.sub_add_cancel hj0,← hj]
  rw [hu,pow_succ,← he]
  exact le_of_eq (by ring)

/-- The arithmetic value of t copies of the same block y of width h.
    Internal zeros and carries are allowed, and y need not fit h bits. -/
def Copies (y h t : ℕ) := ∑ i ∈ Finset.range t, y * 2^(h*i)

theorem repeat_eq (y h t : ℕ) :
    Copies y h t * (2^h-1) = y * (2^(h*t)-1) := by
  induction t with
  | zero => simp [Copies]
  | succ t ih =>
    have he : Copies y h (t+1) = Copies y h t + y*2^(h*t) := Finset.sum_range_succ _ _
    rw [he,Nat.add_mul,ih,Nat.mul_succ h t,pow_add, Nat.mul_assoc,← Nat.mul_add]
    have h1 := Nat.two_pow_pos (h*t)
    have h2 := Nat.two_pow_pos h
    rw [Nat.mul_sub,Nat.mul_one]
    have hh := Nat.mul_le_mul_left (2^(h*t)) h2
    rw [Nat.mul_one] at hh
    congr 1
    omega

theorem copies_period (y h t : ℕ) : Periodic (Copies y h t) (h*t) h := by
  unfold Periodic
  rw [repeat_eq]
  exact dvd_mul_left _ _

def PowerShape (B h t : ℕ) : Prop :=
  ∃ p a j u : ℕ, p.Prime ∧ 0 < j ∧ t = p^j ∧ h = p^a*u ∧
    ¬ p ∣ u ∧ B < p^(a+1) ∧ (B+1)*(u*p^(j-1)) ≤ h*t

theorem deletion {y : ℕ} (hp : Ladder n L) (hx : n+2^a=Copies y h t)
    (hh : 0 < h) (ht : 1 < t) (hsize : h*t < (L+2)^2) :
    PowerShape (L+1) h t :=
  one_prime (minus_retains hp hx (copies_period y h t)) hh ht hsize

theorem bit_flip {y : ℕ} (hp : Ladder n L) (hx : Flip n (Copies y h t))
    (hh : 0 < h) (ht : 1 < t) (he : 2 ∣ h*t)
    (hsize : h*t < ((L+1)/2+1)^2) : PowerShape ((L+1)/2) h t :=
  one_prime (flip_retains hp hx (copies_period y h t) he) hh ht hsize

theorem even_count {y : ℕ} (hp : Ladder n L) (hx : Flip n (Copies y h t))
    (hh : 0 < h) (he : 2 ∣ t) : Deep L h := by
  intro d u hu hd
  have hd0 : 0 < d := by
    by_contra! h
    rw [show d=0 by omega,zero_mul] at hd
    omega
  by_contra! hlow
  have hdiv : 2*d ∣ h*t := by
    rw [Nat.mul_comm,hd]
    exact Nat.mul_dvd_mul (dvd_mul_right _ _) he
  have hh' := flip_even hp hx (copies_period y _ _) hd0 hlow hdiv
  rw [hd,Nat.mul_comm 2] at hh'
  have := Nat.dvd_of_mul_dvd_mul_left hd0 hh'
  exact hu.not_two_dvd_nat this

/-- Sums of any number of translated all-ones blocks. -/
def Blocks {ι : Type} (S : Finset ι) (start width : ι → ℕ) :=
  ∑ i ∈ S, 2^(start i)*(2^(width i)-1)

theorem isolated_width {ι : Type} [DecidableEq ι] {S : Finset ι}
    {start width : ι → ℕ} {u : ι}
    (hp : Ladder n L) (hrep : n = Blocks S start width)
    (hu : u ∈ S) (hk : 0 < k) (hw : width u = k*r) (hr : Odd r)
    (hrest : ∀ i ∈ S, i ≠ u → 2*k ∣ width i) : L+1 < 2*k := by
  by_contra! hl
  have hbase : 2^k+1 ∣ 2^(2*k)-1 :=
    (Nat.modEq_iff_dvd' (Nat.two_pow_pos _)).mp (square_period k).symm
  have hsum : 2^k+1 ∣ Blocks (S.erase u) start width := by
    apply Finset.dvd_sum
    intro i hi
    have hh := Finset.mem_erase.mp hi
    exact dvd_mul_of_dvd_right
      (hbase.trans (Nat.pow_sub_one_dvd_pow_sub_one 2 (hrest i hh.2 hh.1))) _
  have hx : 2^k+1 ∣ 2^(width u)+1 := by
    obtain ⟨j,hj⟩ := hr
    rw [hw,hj]
    exact plus_factor j
  have he : n + 2^(start u+1) =
      Blocks (S.erase u) start width + 2^(start u)*(2^(width u)+1) := by
    rw [hrep]
    unfold Blocks
    rw [← Finset.sum_erase_add _ _ hu, Nat.add_assoc, pow_succ]
    have hs : (2^(width u)-1)+2=2^(width u)+1 := by
      have := Nat.two_pow_pos (width u)
      omega
    rw [← Nat.mul_add, hs]
  have hc := minus_coprime hp (by omega : 0 < 2*k) hl he
  have hu' := hc.symm.of_dvd_left hbase
  have hd := hu'.of_dvd_right (dvd_add hsum (dvd_mul_of_dvd_right hx (2^(start u))))
  have heq : 2^k+1=1 := (Nat.coprime_self _).mp hd
  have := Nat.two_pow_pos k
  omega


/-- A proper cyclic period of x after reduction modulo 2^T-1. -/
def Short (x T : ℕ) : Prop :=
  ∃ h : ℕ, 0 < h ∧ h < T ∧ h ∣ T ∧ Periodic x T h

def SmoothPowers (B T : ℕ) : Prop :=
  ∀ p : ℕ, p.Prime → ∀ r : ℕ, p^r ∣ T → p^r ≤ B

theorem full_period (hs : SmoothPowers B T) (hr : Retains B T h)
    (hh : 0 < h) (hd : h ∣ T) (hlt : h < T) : False := by
  obtain ⟨t,rfl⟩ := hd
  have ht : 1 < t := by
    by_contra! hn
    have := Nat.mul_le_mul_left h hn
    rw [mul_one] at this
    omega
  have hp := Nat.minFac_prime ht.ne'
  obtain ⟨a,_,_,hd',ha⟩ := obstruction hr hh hp (Nat.minFac_dvd _)
  exact ha.not_ge (hs _ hp _ hd')

theorem all_shifts (hp : Ladder n L) (hs : SmoothPowers (L+1) T) (a : ℕ) :
    ¬ Short (n+2^a) T := by
  rintro ⟨h,hh,hl,hd,hper⟩
  exact full_period hs (minus_retains hp rfl hper) hh hd hl

theorem all_flips (hp : Ladder n L) (hs : SmoothPowers ((L+1)/2) T)
    (he : 2 ∣ T) (hx : Flip n x) : ¬ Short x T := by
  rintro ⟨h,hh,hl,hd,hper⟩
  exact full_period hs (flip_retains hp hx hper he) hh hd hl

theorem proper_half (hT : 0 < T) (hdiv : d ∣ T) (hne : d ≠ T) : 2*d ≤ T := by
  obtain ⟨u,hu⟩ := hdiv
  have h2 : 2 ≤ u := by
    by_contra! h
    interval_cases u <;> simp at hu <;> omega
  rw [Nat.mul_comm]
  exact (Nat.mul_le_mul_left d h2).trans_eq hu.symm

theorem overlap {h' : ℕ} (hsize : T < (B+1)^2) (hh : 0 < h) (hl : h < T)
    (hd : h ∣ T) (hr : Retains B T h) (hh' : 0 < h') (hl' : h' < T)
    (hd' : h' ∣ T) (hr' : Retains B T h') : h ∣ h' ∨ h' ∣ h := by
  obtain ⟨t,ht⟩ := hd
  obtain ⟨u,hu⟩ := hd'
  have ht1 : 1 < t := by
    by_contra! hh
    have := Nat.mul_le_mul_left h hh
    rw [mul_one] at this
    omega
  have hu1 : 1 < u := by
    by_contra! hh
    have := Nat.mul_le_mul_left h' hh
    rw [mul_one] at this
    omega
  obtain ⟨p,a,j,x,hp,hj,he,_,_,hb,_⟩ := one_prime (ht ▸ hr : Retains B (h*t) h)
    hh ht1 (by rwa [← ht])
  obtain ⟨q,b,k,y,hq,hk,hf,_,_,hc,_⟩ := one_prime (hu ▸ hr' : Retains B (h'*u) h')
    hh' hu1 (by rwa [← hu])
  have heq : p=q := by
    by_contra hn
    obtain ⟨l,_,_,hd,hdL⟩ := obstruction (ht ▸ hr : Retains B (h*t) h) hh hp
      (by rw [he]; exact dvd_pow_self p hj.ne')
    obtain ⟨r,_,_,hd',hdR⟩ := obstruction (hu ▸ hr' : Retains B (h'*u) h') hh' hq
      (by rw [hf]; exact dvd_pow_self q hk.ne')
    rw [← ht] at hd
    rw [← hu] at hd'
    have hc' := Nat.coprime_pow_primes (l+1) (r+1) hp hq hn
    have hbd := Nat.le_of_dvd (show 0 < T by omega) (hc'.mul_dvd_of_dvd_of_dvd hd hd')
    rw [pow_two] at hsize
    exact hsize.not_ge ((Nat.mul_le_mul hdL hdR).trans hbd)
  subst q
  rcases le_total j k with hjk|hkj
  · right
    apply Nat.dvd_of_mul_dvd_mul_right ht1.le
    rw [← ht,hu]
    exact Nat.mul_dvd_mul_left _ (by rw [he,hf]; exact Nat.pow_dvd_pow _ hjk)
  left
  apply Nat.dvd_of_mul_dvd_mul_right hu1.le
  rw [← hu,ht]
  exact Nat.mul_dvd_mul_left _ (by rw [he,hf]; exact Nat.pow_dvd_pow _ hkj)


theorem extend (hper : Periodic x T h) (hd : h ∣ k) : Periodic x T k :=
  dvd_trans hper (Nat.mul_dvd_mul_left _ (Nat.pow_sub_one_dvd_pow_sub_one _ hd))

theorem same_period {c : ℕ} (hh : 0 < h) (hl : h < T) (hd : h ∣ T)
    (ha : a < c) (hc : c < T) (h1 : Periodic (n+2^a) T h)
    (h2 : Periodic (n+2^c) T h) : False := by
  let D := 2^T-1
  let F := 2^h-1
  have he : D ∣ (2^c-2^a)*F := by
    have hu := Nat.pow_le_pow_right (by decide : 0 < 2) ha.le
    rw [Nat.sub_mul]
    have h3 := Nat.dvd_sub h2 h1
    unfold Periodic at *
    rw [Nat.add_mul,Nat.add_mul,Nat.add_sub_add_left] at h3
    exact h3
  have ho : Nat.Coprime 2 D := by
    apply Nat.coprime_two_left.mpr
    obtain ⟨r,hr⟩ := Nat.exists_eq_succ_of_ne_zero (show T ≠ 0 by omega)
    refine ⟨2^r-1,?_⟩
    unfold D
    rw [hr,pow_succ]
    have := Nat.two_pow_pos r
    omega
  have he' : D ∣ F*(2^(c-a)-1) := by
    apply (ho.symm.pow_right a).dvd_of_dvd_mul_left
    rw [Nat.mul_left_comm, Nat.mul_sub, ← pow_add,Nat.add_sub_of_le ha.le, mul_one, Nat.mul_comm]
    exact he
  let g := Nat.gcd T (c-a)
  have hg : D ∣ F*(2^g-1) := by
    unfold g
    rw [← Nat.pow_sub_one_gcd_pow_sub_one,← Nat.gcd_mul_left]
    exact Nat.dvd_gcd (dvd_mul_left _ _) he'
  have hg0 : 0 < g := Nat.gcd_pos_of_pos_left _ (by omega)
  have hgt : g < T := by
    have := Nat.le_of_dvd (show 0 < c-a by omega) (Nat.gcd_dvd_right T (c-a))
    unfold g
    omega
  have hh2 := proper_half (by omega : 0 < T) hd hl.ne
  have hg2 := proper_half (by omega : 0 < T) (Nat.gcd_dvd_left T (c-a)) hgt.ne
  have hh' : 1 < 2^h := Nat.one_lt_pow hh.ne' (by decide)
  have hg' : 1 < 2^g := Nat.one_lt_pow hg0.ne' (by decide)
  have hbd := Nat.le_of_dvd (Nat.mul_pos (by omega : 0 < 2^h-1) (by omega : 0 < 2^g-1)) hg
  have htop := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : h+g ≤ T)
  rw [pow_add] at htop
  unfold D at hbd
  have haux : 2^h = (2^h-1)+1 := by omega
  have haux' : 2^g = (2^g-1)+1 := by omega
  rw [haux,haux',Nat.add_mul,Nat.mul_add,one_mul,mul_one] at htop
  omega

theorem unique_shift {c : ℕ} (hp : Ladder n L) (hs : T < (L+2)^2)
    (ha : a < c) (hc : c < T) (h0 : Short (n+2^a) T)
    (h1 : Short (n+2^c) T) : False := by
  obtain ⟨h,hh,hl,hd,hper⟩ := h0
  obtain ⟨k,hk,hkL,hkD,hper'⟩ := h1
  have hh' := minus_retains hp rfl hper
  have hk' := minus_retains hp rfl hper'
  rcases overlap hs hh hl hd hh' hk hkL hkD hk' with ht|ht
  · exact same_period hk hkL hkD ha hc (extend hper ht) hper'
  exact same_period hh hl hd ha hc hper (extend hper' ht)

variable {y C : ℕ}

theorem small_pattern (hp : Ladder n L) (hx : n+2^a=Copies y h t)
    (hy : y ≤ L+2) : ∃ j : ℕ, y=2^j := by
  have hd : y ∣ n+2^a := by
    rw [hx]
    exact Finset.dvd_sum (fun i _ => dvd_mul_right _ _)
  have hy0 : 0 < y := Nat.pos_of_dvd_of_pos hd (Nat.add_pos_right _ (Nat.two_pow_pos a))
  obtain ⟨j,u,hu,he⟩ := Nat.exists_eq_two_pow_mul_odd hy0.ne'
  have hu0 : 0 < u := by
    by_contra! h
    rw [show u=0 by omega,mul_zero] at he
    omega
  by_cases hu1 : u=1
  · exact ⟨j,by rwa [hu1,mul_one] at he⟩
  let p := u.minFac
  have hpr : p.Prime := Nat.minFac_prime hu1
  have hpu : p ∣ u := Nat.minFac_dvd _
  have hpy := hpu.trans (show u ∣ y by rw [he]; exact dvd_mul_left _ _)
  have hpl := Nat.le_of_dvd hy0 hpy
  have hgt : 2 < p := lt_of_le_of_ne hpr.two_le (by
    intro heq
    exact hu.not_two_dvd_nat (heq.symm ▸ hpu))
  have hles : p < n+1 := by
    have := Nat.lt_two_pow_self (n := L+1)
    have := hp.1
    omega
  exact False.elim (backward_rough (b := n+1) (v := 0) (w := n) (by simp)
    (by simpa using hp.2) hpr hgt hles (by omega) a (hpy.trans hd))

theorem coprime_count (hp : Ladder n L) (hx : n+2^a=Copies y h t)
    (hh : 0 < h) (ht : 1 < t) (hsize : h*t < (L+2)^2)
    (hg : h.Coprime t) : t.Prime ∧ L+1 < t := by
  have ht' : Clean L t := by
    intro d h1 hd
    by_contra! hn
    have hdh := minus_retains hp hx (copies_period _ _ _) d (by omega) hn
      (dvd_mul_of_dvd_right hd _)
    exact h1.ne' ((hg.of_dvd_left hdh).eq_one_of_dvd hd)
  exact clean_prime ht' ht
    ((Nat.le_mul_of_pos_left _ hh).trans_lt hsize)

theorem bounded_coprime (hp : Ladder n L) (hx : n+2^a=Copies y h t)
    (hh : 0 < h) (ht : 1 < t) (hy : y < 2^h) (hg : h.Coprime t)
    (hcost : h*t ≤ C*(L+1)) (hC : 2^C ≤ L+3) :
    t.Prime ∧ L+1 < t ∧ h < C ∧ ∃ j : ℕ, j < h ∧ y = 2^j := by
  have hsize : h*t < (L+2)^2 := by
    have := Nat.lt_two_pow_self (n := C)
    nlinarith
  obtain ⟨hprime,hbig⟩ := coprime_count hp hx hh ht hsize hg
  have hlt : h < C := by
    by_contra! hn
    have := Nat.mul_le_mul_right (L+1) hn
    have := Nat.mul_lt_mul_of_pos_left hbig hh
    omega
  have hy' := Nat.pow_le_pow_right (by decide : 0 < 2) hlt.le
  obtain ⟨j,hj⟩ := small_pattern hp hx (by omega)
  refine ⟨hprime,hbig,hlt,j,?_,hj⟩
  rw [hj] at hy
  exact (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp hy

/-- Deleting the bit in copy k of an equally spaced progression. -/
theorem gap (hp : Ladder n L) (hx : n+2^(a+h*k)=Copies (2^a) h t)
    (hh : 0 < h) (hk : k < t) (h1 : 1 < d)
    (hd : d ∣ k+1) (ht : d ∣ t-k) : L+1 < h*d := by
  have he : Periodic (n+2^(a+h*k+1)) (h*d) h := by
    have hm : (n+2^(a+h*k+1))*(2^h-1) =
        2^a*(2^(h*(k+1))-1)+2^(a+h*k)*(2^(h*(t-k))-1) := by
      have hh' := repeat_eq (2^a) h t
      rw [← hx] at hh'
      have hs : n+2^(a+h*k+1) = n+2^(a+h*k)+2^(a+h*k) := by rw [pow_succ]; omega
      rw [hs,Nat.add_mul,hh',pow_add 2 a]
      have hkt : 2^(h*t) = 2^(h*k)*2^(h*(t-k)) := by
        rw [← pow_add,← Nat.mul_add,Nat.add_sub_of_le hk.le]
      have hka : 2^(h*(k+1)) = 2^(h*k)*2^h := by rw [Nat.mul_succ,pow_add]
      zify [Nat.two_pow_pos] at *
      rw [hkt,hka]
      ring
    unfold Periodic
    rw [hm]
    exact dvd_add (dvd_mul_of_dvd_right
      (Nat.pow_sub_one_dvd_pow_sub_one _ (Nat.mul_dvd_mul_left h hd)) _)
      (dvd_mul_of_dvd_right (Nat.pow_sub_one_dvd_pow_sub_one _ (Nat.mul_dvd_mul_left h ht)) _)
  by_contra! hl
  have hle : h*d ≤ h := Nat.le_of_dvd hh
    (minus_retains hp rfl he _ (by positivity) hl (dvd_refl _))
  have := Nat.mul_lt_mul_of_pos_left h1 hh
  omega

theorem even_index (hp : Ladder n L) (hx : n+2^(a+h*k)=Copies (2^a) h t)
    (hh : 0 < h) (hk : k < t) (ht : Odd t) (hL : 2*h ≤ L+1) : 2 ∣ k := by
  obtain ⟨r,hr⟩ := ht
  by_contra hn
  have := gap hp hx hh hk (by decide : 1 < 2) (by omega) (by omega)
  omega

/-- Conditions solely on the endpoint, its binary expressions and the run length. -/
structure Passes (n L : ℕ) : Prop where
  retains : ∀ a T h, Periodic (n+2^a) T h → Retains (L+1) T h
  signed : ∀ x T h, Flip n x → Periodic x T h → 2 ∣ T → Retains ((L+1)/2) T h
  shifts : ∀ a T, SmoothPowers (L+1) T → ¬ Short (n+2^a) T
  unique : ∀ a c T, T < (L+2)^2 → a < c → c < T → Short (n+2^a) T → ¬ Short (n+2^c) T
  erased : ∀ a y h t, n+2^a=Copies y h t → 0 < h → 1 < t → h*t < (L+2)^2 →
    PowerShape (L+1) h t
  edited : ∀ y h t, Flip n (Copies y h t) → 0 < h → 1 < t → 2 ∣ h*t →
    h*t < ((L+1)/2+1)^2 → PowerShape ((L+1)/2) h t
  width : ∀ y h t, Flip n (Copies y h t) → 0 < h → 2 ∣ t → Deep L h
  widths : ∀ (S : Finset ℕ) start width u k r, n = Blocks S start width →
    u ∈ S → 0 < k → width u = k*r → Odd r →
    (∀ i ∈ S, i ≠ u → 2*k ∣ width i) → L+1 < 2*k
  bit : ∀ a y h t, n+2^a=Copies y h t → y ≤ L+2 → ∃ j : ℕ, y=2^j
  index : ∀ a h k t, n+2^(a+h*k)=Copies (2^a) h t → 0 < h → k < t →
    Odd t → 2*h ≤ L+1 → 2 ∣ k

theorem passes (hp : Ladder n L) : Passes n L :=
  ⟨fun _ _ _ => minus_retains hp rfl,fun _ _ _ => flip_retains hp,
   fun a _ hs => all_shifts hp hs a,fun _ _ _ => unique_shift hp,
   fun _ _ _ _ => deletion hp,fun _ _ _ => bit_flip hp,fun _ _ _ => even_count hp,
   fun _ _ _ _ _ _ => isolated_width hp,fun _ _ _ _ => small_pattern hp,
   fun _ _ _ _ => even_index hp⟩

theorem cover {s i D m A : ℕ} (hi : i ≤ s)
    (hpow : 2^s ≤ D) (hsize : 2^s*D < 2^m) (hA : A < D)
    (hb : b.Prime) (hbM : 2^m < b)
    (hbound : D*b < (2^m)^2+2^m) (htop : D*b-A < (2^m)^2) :
    let X := fun j : ℕ => (fun x => x - Nat.gcd D x)^[j] A
    let R := (Finset.Iic s).image X
    let w := fun j : ℕ => Nat.gcd D (X (j+1)) / Nat.gcd D (X j)
    let L := run w i
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    2 ≤ s →
    ¬Passes (productAt w i (s-i) * b - offsetAt w i (s-i) - 1) L →
    Covered D (2^m) b R := by
  intro X R w L hend hcard hnest hs2 hno
  by_contra miss
  obtain ⟨u,a,he,_,hb',hu,ha,_⟩ :=
    chain_of_miss_ratios (by omega) hsize hA hb hbM hbound htop hend hcard hnest miss
  change a = w at he
  rw [he] at ha
  have hs : 2*s < m := by
    apply (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
    rw [two_mul,pow_add]
    exact lt_of_le_of_lt (Nat.mul_le_mul_left _ hpow) hsize
  have hli : L ≤ i := run_le w i
  have hM : 7 ≤ 2^m :=
    le_trans (by decide : 7 ≤ 2^3) (Nat.pow_le_pow_right (by decide) (by omega))
  have hp (j : ℕ) (hj : j ≤ i) : 7 < u j ∧ (u j).Prime :=
    ⟨hM.trans_lt (hu j (hj.trans hi)).1,(hu j (hj.trans hi)).2.2⟩
  have hprime (j : ℕ) (hj : j ≤ L) : (1 + 2^j*(u i - 1)).Prime := by
    rw [← run_value hp (fun t ht => ha t (ht.trans_le hi)) j hj]
    exact (hp _ (Nat.sub_le _ _)).2
  have hl : 2^(L+1)+1 < u i := by
    have := Nat.pow_lt_pow_right (by decide : 1 < 2) (by omega : L+1 < m)
    have := (hu i hi).1
    omega
  have hsec := section_eq (fun j hj => (ha j hj).2.2)
    (i := i) (t := s-i) (by omega)
  rw [Nat.add_sub_of_le hi, hb'] at hsec
  rw [← hsec,Nat.add_sub_cancel] at hno
  exact hno (passes ⟨by omega,hprime⟩)

#print axioms coprime_shift
#print axioms minus_coprime
#print axioms flip_coprime
#print axioms plus_period
#print axioms minus_retains
#print axioms flip_even
#print axioms flip_retains
#print axioms obstruction
#print axioms one_prime
#print axioms repeat_eq
#print axioms copies_period
#print axioms deletion
#print axioms bit_flip
#print axioms even_count
#print axioms isolated_width
#print axioms full_period
#print axioms all_shifts
#print axioms all_flips
#print axioms proper_half
#print axioms overlap
#print axioms extend
#print axioms same_period
#print axioms unique_shift
#print axioms small_pattern
#print axioms coprime_count
#print axioms bounded_coprime
#print axioms gap
#print axioms even_index
#print axioms passes
#print axioms cover

end OrbitChain.Contact.Pattern
