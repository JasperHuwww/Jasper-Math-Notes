import OrbitDyadic
import OrbitGrowth
import Mathlib.Data.Nat.Factorial.Basic

/- A test for dyadic lengths on arithmetic progressions of logarithms.
   Only ordinary primes congruent to three modulo four are needed. -/
namespace OrbitChain.Contact.Fold
open OrbitChain.Contact.Pattern OrbitChain.Contact.Dyadic

variable {p y w n L v t h N i a c q r T S R m K : ℕ}

theorem three_factor (hy : y % 4 = 3) : ∃ p : ℕ, p.Prime ∧ p % 4 = 3 ∧ p ∣ y := by
  induction y using Nat.strong_induction_on with
  | ind y ih =>
    obtain ⟨p,hp,hd⟩ := Nat.exists_prime_and_dvd (by omega : y ≠ 1)
    by_cases h : p%4 = 3
    · exact ⟨p,hp,h,hd⟩
    obtain ⟨u,hu⟩ := hd
    have hu' : 0 < u := Nat.pos_of_ne_zero (by intro hz; rw [hz,mul_zero] at hu; omega)
    have hlt : u < y := by
      have := Nat.mul_le_mul_right u hp.two_le
      omega
    rw [hu,Nat.mul_mod] at hy
    have ht : u%4 = 3 := by
      have hp' : p ≠ 2 := by
        intro he
        rw [he] at hy
        norm_num at hy
        omega
      have ho := Nat.odd_iff.mp (hp.odd_of_ne_two hp')
      rw [show p%4=1 by omega,one_mul,Nat.mod_mod] at hy
      exact hy
    obtain ⟨l,hl,hl',hl''⟩ := ih u hlt ht
    exact ⟨l,hl,hl',by rw [hu]; exact dvd_mul_of_dvd_right hl'' p⟩

def Agree (N w y : ℕ) : Prop :=
  ∀ p : ℕ, p.Prime → p%4 = 3 → p ≤ N → w ≡ y [MOD p]

theorem agrees (N y : ℕ) : Agree N y y := fun _ _ _ _ => Nat.ModEq.refl _

theorem Agree.add {w' y' : ℕ} (a : Agree N w y) (b : Agree N w' y') :
    Agree N (w+w') (y+y') :=
  fun p hp hc hn => (a p hp hc hn).add (b p hp hc hn)

theorem Agree.mul {w' y' : ℕ} (a : Agree N w y) (b : Agree N w' y') :
    Agree N (w*w') (y*y') :=
  fun p hp hc hn => (a p hp hc hn).mul (b p hp hc hn)

theorem Agree.sub {w' y' : ℕ} (a : Agree N w y) (b : Agree N w' y')
    (h : w' ≤ w ↔ y' ≤ y) : Agree N (w-w') (y-y') :=
  fun p hp hc hn => Nat.ModEq.sub' h (a p hp hc hn) (b p hp hc hn)

theorem Agree.pow (a : Agree N w y) (k : ℕ) : Agree N (w^k) (y^k) :=
  fun p hp hc hn => (a p hp hc hn).pow _

theorem reject (hp : Ladder (2^v*w) L) (hn : N ≤ L) (hy : Odd y)
    (hs : y+4 ≤ N) (ha : Agree N w y) : False := by
  obtain ⟨i,hi,hi'⟩ : ∃ i : ℕ, (y+2^i)%4=3 ∧ 2^i≤4 := by
    have := Nat.odd_iff.mp hy
    by_cases h : y%4=1
    · exact ⟨1,by omega,by decide⟩
    · exact ⟨2,by omega,by decide⟩
  obtain ⟨p,hpr,h3,hd⟩ := three_factor hi
  have hpn := (Nat.le_of_dvd (by have := Nat.two_pow_pos i; omega) hd).trans
    (show y+2^i ≤ N by omega)
  have he := (ha p hpr h3 hpn).add_right (2^i)
  have hd' := Nat.modEq_zero_iff_dvd.mp (he.trans (Nat.modEq_zero_iff_dvd.mpr hd))
  have hb : (2^v*w+1)-1=2^v*w := by omega
  have hbig := hp.1
  have := Nat.lt_two_pow_self (n := L+1)
  exact backward_rough hb (by rw [hb];exact hp.2) hpr (by omega) (by omega) (by omega) i hd'

theorem base (hh : 1 ≤ h) (he : t ≡ h [MOD N.factorial]) (ht : h ≤ t) :
    Agree N (2^(2^t)) (2^(2^h)) := by
  intro p hp h3 hn
  let d := (p-1)/2
  have hd : 0 < d := by unfold d; omega
  have hc : Nat.Coprime 2 d := Nat.coprime_two_left.mpr (Nat.odd_iff.mpr (by unfold d; omega))
  have hph : d.totient ∣ N.factorial :=
    Nat.dvd_factorial (Nat.totient_pos.mpr hd) ((Nat.totient_le d).trans (by unfold d; omega))
  have hev : 2^(t-1) ≡ 2^(h-1) [MOD d] :=
    powers (Nat.ModEq.pow_totient hc) (Nat.ModEq.sub_right (by omega) hh (he.of_dvd hph))
  have h2 := hev.mul_left' 2
  rw [← pow_succ',← pow_succ',Nat.sub_add_cancel hh,Nat.sub_add_cancel (hh.trans ht),
    show 2*d=p-1 by unfold d; omega] at h2
  exact powers (Nat.ModEq.pow_card_sub_one_eq_one hp
    ((Nat.coprime_primes Nat.prime_two hp).mpr (by omega))) h2

theorem power_agree (ha : Agree N (2^T) (2^S)) (q : ℕ) :
    Agree N (2^(T*q)) (2^(S*q)) := by
  rw [pow_mul,pow_mul]
  exact ha.pow _

theorem lower_bit (ht : 2 ≤ T) (hs : 2 ≤ S) (ha : Agree N (2^T) (2^S)) (q : ℕ) :
    Agree N (2^(T*q-1)) (2^(S*q-1)) := by
  by_cases h : q=0
  · subst q
    simp only [mul_zero]
    exact agrees _ _
  have hx : 1 ≤ T*q := by have := Nat.le_mul_of_pos_right T (by omega : 0 < q); omega
  have hy : 1 ≤ S*q := by have := Nat.le_mul_of_pos_right S (by omega : 0 < q); omega
  intro p hp h3 hn
  apply Nat.ModEq.cancel_left_of_coprime ((Nat.coprime_primes hp Nat.prime_two).mpr (by omega)).gcd_eq_one
  rw [← pow_succ',← pow_succ',Nat.sub_add_cancel hx,Nat.sub_add_cancel hy]
  exact power_agree ha q p hp h3 hn

theorem compare (ht : 2 ≤ T) (hr : 1 ≤ r) (q : ℕ) :
    (2^(T*q+1) < 2^(T*r)+1 ↔ q < r) ∧
    (2^(T*r)+1 < 2^(T*q+1) ↔ r ≤ q) := by
  by_cases h : q < r
  · have hh := Nat.mul_le_mul_left T (show q+1 ≤ r from h)
    rw [Nat.mul_add,mul_one] at hh
    have := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : T*q+1 ≤ T*r)
    omega
  have hh := Nat.pow_le_pow_right (by decide : 0 < 2)
    (Nat.mul_le_mul_left T (by omega : r ≤ q))
  have hm := Nat.le_mul_of_pos_right T hr
  have := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : 1 ≤ T*r)
  rw [pow_succ]
  omega

theorem fold_forms (ht : 2 ≤ T) (hs : 2 ≤ S) (hr : 1 ≤ r)
    (ha : Agree N (2^T) (2^S)) (hw : Odd w) (hf : w ∈ forms T r q) :
    ∃ y ∈ forms S r q, Odd y ∧ Agree N w y := by
  have h1 := (power_agree ha r).add (agrees _ 1)
  have h2 : Agree N (2^(T*q+1)) (2^(S*q+1)) := by
    rw [pow_succ,pow_succ]
    exact (power_agree ha q).mul (agrees _ _)
  have h3 := lower_bit ht hs ha q
  have he := (compare ht hr q)
  have he' := (compare hs hr q)
  have hd : 2 ∣ 2^(S*r) := dvd_pow_self _ (by have := Nat.le_mul_of_pos_right S hr; omega)
  have hd' : 2 ∣ 2^(S*q+1) := dvd_pow_self _ (by omega)
  simp only [forms,Finset.mem_insert,Finset.mem_singleton] at hf ⊢
  rw [Nat.odd_iff] at hw
  rcases hf with h|h|h
  · subst w
    refine ⟨_,Or.inl rfl, Nat.odd_iff.mpr (by omega), h1.sub h2 (by omega)⟩
  · subst w
    refine ⟨_,Or.inr (Or.inl rfl), Nat.odd_iff.mpr (by omega), h2.sub h1 (by omega)⟩
  subst w
  have hq : 1 ≤ q := by
    by_contra! h
    have := dvd_pow_self 2 (show T*r ≠ 0 by have := Nat.le_mul_of_pos_right T hr; omega)
    simp only [show q=0 by omega,mul_zero,Nat.zero_sub,pow_zero,one_mul] at hw
    omega
  have hdiv := dvd_mul_of_dvd_left
    (dvd_pow_self 2 (show S*q-1 ≠ 0 by have := Nat.le_mul_of_pos_right S hq; omega))
    (2^(S*r)+1)
  have pos (j : ℕ) : 1 ≤ 2^(j*q-1)*(2^(j*r)+1) :=
    Nat.mul_pos (Nat.two_pow_pos _) (Nat.succ_pos _)
  have := pos S
  refine ⟨_,Or.inr (Or.inr rfl), Nat.odd_iff.mpr (by omega), ?_⟩
  exact (h3.mul h1).sub (agrees N 1) (iff_of_true (pos T) (pos S))

theorem fold_candidates (ht : 2 ≤ T) (hs : 2 ≤ S) (ha : Agree N (2^T) (2^S))
    (hw : Odd w) (hf : w ∈ candidates T R) :
    ∃ y ∈ candidates S R, Odd y ∧ Agree N w y := by
  obtain ⟨⟨r,q⟩,hm,hf⟩ := Finset.mem_biUnion.mp hf
  have hr := (Finset.mem_Icc.mp (Finset.mem_product.mp hm).1).1
  obtain ⟨y,hy,ho,h⟩ := fold_forms ht hs hr ha hw hf
  exact ⟨y,Finset.mem_biUnion.mpr ⟨(r,q),hm,hy⟩,ho,h⟩

theorem normalize {d u z : ℕ} (hd : 0 < d) (hs : Signed n d u z)
    (h15 : 15 ∣ n) :
    ∃ v w : ℕ, n=2^v*w ∧ Odd w ∧ Sparse w := by
  have hne : u ≠ z := by
    rintro rfl
    have hh := OrbitChain.Phases.power (u+d)
    unfold OrbitChain.Phases.Letter at hh
    rw [pow_add] at hh
    rw [Nat.dvd_iff_mod_eq_zero] at h15
    simp only [Signed,Nat.mul_add,mul_one] at hs
    have := Nat.mul_pos (Nat.two_pow_pos u) (Nat.two_pow_pos d)
    omega
  let v := min u z
  have hu : v ≤ u := min_le_left _ _
  have hz : v ≤ z := min_le_right _ _
  have hl : 2^v ∣ 2^z := Nat.pow_dvd_pow _ hz
  have hr : 2^v ∣ 2^u*(2^d+1) := dvd_mul_of_dvd_left (Nat.pow_dvd_pow _ hu) _
  have hn : 2^v ∣ n := by
    rcases hs with h|h
    · exact (Nat.dvd_add_left hl).mp (h.symm ▸ hr)
    · exact (Nat.dvd_add_left hr).mp (h.symm ▸ hl)
  obtain ⟨w,he⟩ := hn
  have hw : Signed w d (u-v) (z-v) := by
    unfold Signed at hs
    rw [he,show 2^z=2^v*2^(z-v) by rw [← pow_add,Nat.add_sub_of_le hz],
      show 2^u=2^v*2^(u-v) by rw [← pow_add,Nat.add_sub_of_le hu],Nat.mul_assoc] at hs
    rcases hs with h|h
    · exact Or.inl (Nat.mul_left_cancel (Nat.two_pow_pos v) (by rwa [Nat.mul_add]))
    · exact Or.inr (Nat.mul_left_cancel (Nat.two_pow_pos v) (by rwa [Nat.mul_add]))
  refine ⟨v,w,he,?_,Or.inr (Or.inr (Or.inr ⟨_,_,_,hd,hw⟩))⟩
  apply Nat.odd_iff.mpr
  have := dvd_pow_self 2 hd.ne'
  unfold Signed at hw
  rcases lt_or_gt_of_ne hne with h|h
  · have := dvd_pow_self 2 (show z-v ≠ 0 by unfold v;omega)
    rw [show u-v=0 by unfold v;omega,pow_zero,one_mul] at hw
    omega
  · have := dvd_mul_of_dvd_left (dvd_pow_self 2 (show u-v ≠ 0 by unfold v;omega)) (2^d+1)
    rw [show z-v=0 by unfold v;omega,pow_zero] at hw
    omega

def cap (K h : ℕ) :=
  max 2129 ((candidates (2^h*B) ((16*K+4)/B)).sup id + 4)

theorem at_level (hp : Ladder n L) (hm : m ≤ 4*K*L) (hsize : n < 2^(2*m))
    (hh : 1 ≤ h) (hle : h ≤ Nat.log 2 (L+1)) (hN : cap K h ≤ N) (hn : N ≤ L)
    (ht : Nat.log 2 (L+1) ≡ h [MOD N.factorial]) :
    ¬ ThreePowers n := by
  intro h3
  have hl := (le_max_left 2129 _).trans (hN.trans hn)
  have h15 := fifteen_div hp (by omega)
  obtain ⟨d,u,z,hd,hs⟩ := sparse_signed
    (three_sparse ((Nat.two_pow_pos _).trans hp.1) h15 h3) h15
  obtain ⟨v,w,he,ho,hw⟩ := normalize hd hs h15
  subst n
  have hf := list_odd hp hl hm hsize ho hw
  have ha : Agree N (2^(Dyadic.step L)) (2^(2^h*B)) := power_agree (base hh ht hle) B
  have hB (j : ℕ) : 2 ≤ 2^j*B :=
    (show 2 ≤ B by decide).trans (Nat.le_mul_of_pos_left B (Nat.two_pow_pos _))
  obtain ⟨y,hy,hodd,heq⟩ := fold_candidates (hB _) (hB _) ha ho hf
  have hy' := Finset.le_sup (f := id) hy
  exact reject hp hn hodd ((Nat.add_le_add_right hy' 4).trans
    ((le_max_right _ _).trans hN)) heq

def cutoff (K H : ℕ) := (Finset.Iic H).sup (cap K)

def strideSize (K H : ℕ) := (cutoff K H).factorial

theorem stride_positive (K H : ℕ) : 0 < strideSize K H := Nat.factorial_pos _

def Block (K H a L : ℕ) :=
  a*strideSize K H < Nat.log 2 (L+1) ∧ Nat.log 2 (L+1) ≤ a*strideSize K H + H

variable {H : ℕ}

theorem block (hp : Ladder n L) (hm : m ≤ 4*K*L) (hsize : n < 2^(2*m))
    (ha : 1 ≤ a) (hb : Block K H a L) : ¬ ThreePowers n := by
  let F := strideSize K H
  let h := Nat.log 2 (L+1) - a*F
  change a*F < _ ∧ _ ≤ a*F+H at hb
  have hh : 1 ≤ h := by unfold h;omega
  have hH : h ≤ H := by unfold h;omega
  have hN : cap K h ≤ cutoff K H := Finset.le_sup (f := cap K) (Finset.mem_Iic.mpr hH)
  have hc : cutoff K H ≤ L := by
    have := (Nat.self_le_factorial (cutoff K H)).trans (Nat.le_mul_of_pos_left F ha)
    have := Nat.log_le_self 2 (L+1)
    omega
  apply at_level hp hm hsize hh (Nat.sub_le _ _) hN hc
  change Nat.log 2 (L+1) ≡ h [MOD F]
  have he := Nat.modEq_zero_iff_dvd.mpr (dvd_mul_left F a)
  simpa only [show a*F+h=Nat.log 2 (L+1) by unfold h;omega,zero_add] using he.add_right h

theorem three_scale (h : ThreePowers n) (v : ℕ) : ThreePowers (2^v*n) := by
  rcases h with ⟨i,hi⟩|⟨i,j,hij⟩|⟨i,j,k,hijk⟩
  · exact Or.inl ⟨v+i,by rw [hi,pow_add]⟩
  · refine Or.inr (Or.inl ⟨v+i,v+j,?_⟩)
    simp only [pow_add,← Nat.mul_add]
    exact hij.imp (congrArg (2^v * ·)) (congrArg (2^v * ·))
  refine Or.inr (Or.inr ⟨v+i,v+j,v+k,?_⟩)
  simp only [pow_add,← Nat.mul_add]
  exact hijk.imp (congrArg (2^v * ·)) (Or.imp (congrArg (2^v * ·)) (congrArg (2^v * ·)))

/-- The window-free lower bound holds across entire intervals of lengths.
    There is no lower size hypothesis on the initial vertex. -/
theorem growth (C : ℕ) (ha : 1 ≤ a) (hL : 2 ≤ L)
    (hb : Block (C+1) H a L) (hr : 2*L+2 ≤ r) (hr' : r ≤ 4*L)
    (hp : OrbitChain.Balance.Ladder n r) (h3 : ThreePowers n) :
    2^(C*r) ≤ n := by
  by_contra! hsmall
  let w := 2^(L+2)*n
  have hn := (hp 0 (Nat.zero_le _)).two_le
  simp only [pow_zero,one_mul] at hn
  have hw : Ladder w L := by
    refine ⟨?_,fun j hj => ?_⟩
    · exact (Nat.pow_lt_pow_right (by decide : 1 < 2) (show L+1<L+2 by omega)).trans_le
        (Nat.le_mul_of_pos_right _ (by omega : 0 < n))
    · unfold w
      rw [← Nat.mul_assoc,← pow_add]
      exact hp _ (by omega)
  have hm : L+2+C*r ≤ 4*(C+1)*L := by
    have := Nat.mul_le_mul_left C hr'
    nlinarith
  have hsize : w < 2^(2*(L+2+C*r)) := by
    have hh := Nat.mul_lt_mul_of_pos_left hsmall (Nat.two_pow_pos (L+2))
    rw [← pow_add] at hh
    exact hh.trans_le (Nat.pow_le_pow_right (by decide) (by omega))
  exact block hw hm hsize ha hb (three_scale h3 _)

theorem bands (C : ℕ) (ha : 1 ≤ a)
    (lo : 2^(a*strideSize (C+1) H+2) ≤ r)
    (hi : r < 2^(a*strideSize (C+1) H+H+2))
    (hp : OrbitChain.Balance.Ladder n r) (h3 : ThreePowers n) :
    2^(C*r) ≤ n := by
  have hx := Nat.le_log_of_pow_le (by decide : 1 < 2) lo
  have hr : 8 ≤ r := by
    have := Nat.mul_pos ha (stride_positive (C+1) H)
    exact (Nat.pow_le_pow_right (by decide : 0 < 2)
      (by omega : 3 ≤ a*strideSize (C+1) H+2)).trans lo
  have hy := Nat.log_lt_of_lt_pow (by omega : r ≠ 0) hi
  apply growth C ha (H := H) (L := r/2-1) (by omega) _ (by omega) (by omega) hp h3
  unfold Block
  rw [Nat.sub_add_cancel (by omega : 1 ≤ r/2),Nat.log_div_base]
  omega

theorem long_intervals (C H N : ℕ) :
    ∃ B₀ ≥ N, ∀ r : ℕ, B₀ ≤ r → r < B₀ * 2^H → ∀ n : ℕ,
      OrbitChain.Balance.Ladder n r → ThreePowers n → 2^(C*r) ≤ n := by
  let a := N+1
  let j := a*strideSize (C+1) H
  have hj : N < j := Nat.lt_of_succ_le (Nat.le_mul_of_pos_right _ (stride_positive _ _))
  refine ⟨2^(j+2),by have := Nat.lt_two_pow_self (n := j+2); omega,?_⟩
  intro r hlo hhi n hp hs
  rw [← pow_add,show j+2+H = j+H+2 by omega] at hhi
  exact bands C (by unfold a;omega : 1 ≤ a) hlo hhi hp hs

open OrbitChain.Period

theorem cover {s i D m A b : ℕ} (hi : i ≤ s) (ha' : 1 ≤ a)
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
    m ≤ 4*K*L → Block K H a L →
    ThreePowers (productAt w i (s-i) * b - offsetAt w i (s-i) - 1) →
    Covered D (2^m) b R := by
  intro X R w L hend hcard hnest hs2 hm hblock hno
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
  apply block (n := u i-1) ⟨by omega,hprime⟩ hm _ ha' hblock hno
  rw [Nat.mul_comm 2 m,pow_mul]
  exact (Nat.sub_le _ _).trans_lt (hu i hi).2.1

#print axioms three_factor
#print axioms agrees
#print axioms Agree.add
#print axioms Agree.mul
#print axioms Agree.sub
#print axioms Agree.pow
#print axioms reject
#print axioms base
#print axioms power_agree
#print axioms lower_bit
#print axioms compare
#print axioms fold_forms
#print axioms fold_candidates
#print axioms normalize
#print axioms at_level
#print axioms stride_positive
#print axioms block
#print axioms three_scale
#print axioms growth
#print axioms bands
#print axioms long_intervals
#print axioms cover

end OrbitChain.Contact.Fold
