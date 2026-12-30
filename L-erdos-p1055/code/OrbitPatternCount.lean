import OrbitPattern
import Mathlib.NumberTheory.Chebyshev

/- One exceptional set of cyclic lengths works for all prime ladders
   of a given length. -/
namespace OrbitChain.Contact.Pattern
open Finset Filter
variable {B X L T C : ℕ}

def Seeds (B X : ℕ) := X.primesLE.filter fun p => B < p^(Nat.log p X)
def Bad (B X : ℕ) : Finset ℕ :=
  (Seeds B X ×ˢ Icc 1 (X/(B+1))).image fun z => z.1^(Nat.log z.1 B+1)*z.2

theorem smooth (hB : 0 < B) (hT : 0 < T) (hX : T ≤ X) (hn : T ∉ Bad B X) :
    SmoothPowers B T := by
  intro p hp a ha
  by_contra! h
  have ht := Nat.le_of_dvd hT ha
  have ha0 : 0 < a := by
    by_contra! he
    rw [show a=0 by omega,pow_zero] at h
    omega
  have hpX := (Nat.le_of_dvd (pow_pos hp.pos a) (dvd_pow_self p ha0.ne')).trans (ht.trans hX)
  have he := Nat.pow_le_pow_right hp.pos (Nat.le_log_of_pow_le hp.one_lt (ht.trans hX))
  have hs : p ∈ Seeds B X := mem_filter.mpr ⟨Nat.mem_primesLE.mpr ⟨hpX,hp⟩,h.trans_le he⟩
  let r := p^(Nat.log p B+1)
  have hr : B < r := Nat.lt_pow_succ_log_self hp.one_lt _
  have hd : r ∣ T := dvd_trans (Nat.pow_dvd_pow p (Nat.log_lt_of_lt_pow hB.ne' h)) ha
  obtain ⟨j,hj⟩ := hd
  have hj0 : 0 < j := by
    by_contra! he
    rw [show j=0 by omega,mul_zero] at hj
    omega
  have hjX : j ≤ X/(B+1) := by
    apply (Nat.le_div_iff_mul_le (by omega : 0 < B+1)).mpr
    rw [Nat.mul_comm]
    exact (Nat.mul_le_mul_right _ hr).trans (hj ▸ hX)
  exact hn (mem_image.mpr ⟨(p,j),mem_product.mpr ⟨hs,mem_Icc.mpr ⟨hj0,hjX⟩⟩,hj.symm⟩)

theorem seeds_log (B X : ℕ) :
    ((Seeds B X).card : ℝ) * Real.log (B+1 : ℝ) ≤ Chebyshev.psi X := by
  rw [Chebyshev.psi_eq_sum_mul_log_prime]
  calc
    _ = ∑ _p ∈ Seeds B X, Real.log (B+1 : ℝ) := by simp
    _ ≤ ∑ p ∈ Seeds B X, (Nat.log p X : ℝ)*Real.log p := by
      apply sum_le_sum
      intro p hp
      have hh := (mem_filter.mp hp).2
      rw [← Real.log_pow]
      apply Real.log_le_log (by positivity)
      exact_mod_cast hh
    _ ≤ _ := by
      apply sum_le_sum_of_subset_of_nonneg (filter_subset _ _)
      intro p hp _
      have h := (Nat.mem_primesLE.mp hp).2.one_lt
      exact mul_nonneg (by positivity) (Real.log_nonneg (by exact_mod_cast h.le))

theorem bad_log (B X : ℕ) :
    ((Bad B X).card : ℝ)*Real.log (B+1 : ℝ) ≤
      (X/(B+1) : ℕ)*(Real.log 4 + 4)*(X : ℝ) := by
  have hcard : (Bad B X).card ≤ (Seeds B X).card * (X/(B+1)) := by
    unfold Bad
    refine card_image_le.trans ?_
    rw [card_product,Nat.card_Icc]
    simp
  have hl := Real.log_nonneg (show (1:ℝ) ≤ B+1 by simp)
  have hh := (seeds_log B X).trans (Chebyshev.psi_le_const_mul_self (by positivity))
  calc
    _ ≤ ((Seeds B X).card : ℝ)*(X/(B+1) : ℕ)*Real.log (B+1 : ℝ) :=
      mul_le_mul_of_nonneg_right (by exact_mod_cast hcard) hl
    _ = ((X/(B+1) : ℕ) : ℝ)*((Seeds B X).card*Real.log (B+1 : ℝ)) := by ring
    _ ≤ _ := by rw [mul_assoc]; exact mul_le_mul_of_nonneg_left hh (by positivity)

def Exceptions (C L : ℕ) := Bad ((L+1)/2) (C*(L+1))

theorem uniform (hL : 0 < L) (hT : 0 < T) (hX : T ≤ C*(L+1))
    (hn : T ∉ Exceptions C L) :
    ∀ n : ℕ, Ladder n L → (∀ a : ℕ, ¬ Short (n+2^a) T) ∧
      (2 ∣ T → ∀ x : ℕ, Flip n x → ¬ Short x T) := by
  intro n hp
  have hs := smooth (by omega : 0 < (L+1)/2) hT hX hn
  have hs' : SmoothPowers (L+1) T := by
    intro p hpr a hd
    exact (hs p hpr a hd).trans (by omega)
  exact ⟨all_shifts hp hs',fun he _ hx => all_flips hp hs he hx⟩

theorem exceptions_log (C L : ℕ) :
    ((Exceptions C L).card : ℝ)*Real.log (((L+1)/2 : ℕ)+1 : ℝ) ≤
      2*C*(Real.log 4 + 4)*(C : ℝ)*(L+1 : ℝ) := by
  let B := (L+1)/2
  have hh : C*(L+1)/(B+1) ≤ 2*C := by
    have hu := Nat.mul_div_le (C*(L+1)) (B+1)
    have hhalf : L+1 ≤ 2*(B+1) := by unfold B; omega
    apply Nat.le_of_mul_le_mul_left _ (Nat.succ_pos B)
    nlinarith
  apply (bad_log B (C*(L+1))).trans
  push_cast
  have hl := Real.log_nonneg (by norm_num : (1:ℝ) ≤ 4)
  have hc : ((C*(L+1)/(B+1) : ℕ) : ℝ) ≤ 2*C := by exact_mod_cast hh
  nlinarith [mul_le_mul_of_nonneg_right hc (by positivity : 0 ≤ (Real.log 4+4)*C*(L+1 : ℝ))]

theorem sparse_exceptions (C A : ℕ) :
    ∃ L₀ : ℕ, ∀ L ≥ L₀, A*(Exceptions C L).card ≤ L+1 := by
  let R : ℝ := A * (2*C*(Real.log 4+4)*(C : ℝ))
  have ht : Tendsto (fun n : ℕ => Real.log (n : ℝ)) atTop atTop :=
    Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  obtain ⟨N,hN⟩ := eventually_atTop.mp (ht.eventually (eventually_ge_atTop (R+1)))
  refine ⟨2*N,?_⟩
  intro L hL
  let B := (L+1)/2
  have hlog : R+1 ≤ Real.log (B+1 : ℝ) := by
    simpa using hN (B+1) (by unfold B; omega)
  have hR : 0 ≤ R := by
    have := Real.log_nonneg (by norm_num : (1:ℝ) ≤ 4)
    unfold R
    positivity
  have hp := mul_le_mul_of_nonneg_left (exceptions_log C L)
    (by positivity : (0:ℝ) ≤ A)
  have hq : (A : ℝ)*(Exceptions C L).card ≤ (L+1 : ℝ) := by
    apply le_of_mul_le_mul_right _ (show 0 < Real.log (B+1 : ℝ) by linarith)
    rw [mul_assoc]
    refine hp.trans ?_
    have hh := mul_le_mul_of_nonneg_left (show R ≤ Real.log (B+1 : ℝ) by linarith)
      (by positivity : 0 ≤ (L+1 : ℝ))
    unfold R at hh
    convert hh using 1
    ring
  exact_mod_cast hq

variable {S n h k : ℕ}

theorem piece (hn : 0 < n) (hN : n < 2^T) (hh : 0 < h) (hl : h < T)
    (hp : Periodic n T h) :
    ∃ a : ℕ, 0 < a ∧ a < 2^h ∧ n*(2^h-1) = (2^T-1)*a ∧ n ≡ a [MOD 2^h] := by
  obtain ⟨a,ha⟩ := hp
  have hh' : 1 < 2^h := Nat.one_lt_pow hh.ne' (by decide)
  have ht' : 1 < 2^T := Nat.one_lt_pow (by omega : T ≠ 0) (by decide)
  have ha0 : 0 < a := by
    by_contra! h0
    rw [show a=0 by omega,mul_zero] at ha
    have := Nat.mul_pos hn (by omega : 0 < 2^h-1)
    omega
  have ha' : a < 2^h := by
    apply Nat.lt_of_mul_lt_mul_left (a := 2^T-1)
    rw [← ha]
    exact lt_of_le_of_lt (Nat.mul_le_mul_right _ (show n ≤ 2^T-1 by omega))
      (Nat.mul_lt_mul_of_pos_left (by omega) (by omega))
  refine ⟨a,ha0,ha',ha,?_⟩
  have hh0 : n + 2^T*a = a+n*2^h := by
    rw [Nat.mul_sub,Nat.sub_mul,mul_one,one_mul] at ha
    have := Nat.le_mul_of_pos_right n (Nat.two_pow_pos h)
    have := Nat.le_mul_of_pos_left a (Nat.two_pow_pos T)
    omega
  have h1 := Nat.modEq_zero_iff_dvd.mpr
    (dvd_mul_of_dvd_left (Nat.pow_dvd_pow 2 hl.le) a)
  have h2 := Nat.modEq_zero_iff_dvd.mpr (dvd_mul_left (2^h) n)
  simpa only [add_zero] using ((h1.symm.add_left n).trans
    ((show n+2^T*a ≡ a+n*2^h [MOD 2^h] from hh0 ▸ Nat.ModEq.refl _).trans (h2.add_left a)))

theorem one_length (hn : 0 < n) (hN : n < 2^T) (hTS : T < S)
    (hp : Short n T) (hq : Short n S) : False := by
  obtain ⟨h,hh,hl,hd,hper⟩ := hp
  obtain ⟨k,hk,hk',hkd,hper'⟩ := hq
  have ht : 0 < T := by omega
  have hs : 0 < S := by omega
  have hh2 := proper_half ht hd hl.ne
  have hk2 := proper_half hs hkd hk'.ne
  have hhigh := Nat.pow_lt_pow_right (by decide : 1 < 2) hTS
  obtain ⟨a,ha,ha',he,hna⟩ := piece hn hN hh hl hper
  obtain ⟨b,hb,hb',hf,hnb⟩ := piece hn (hN.trans hhigh) hk hk' hper'
  have hu : (2^T-1)*(a*(2^k-1)) = (2^S-1)*(b*(2^h-1)) := by
    rw [← Nat.mul_assoc,← he,← Nat.mul_assoc (2^S-1),← hf]
    ring
  have hmod : a*(2^k-1) ≡ b*(2^h-1) [MOD 2^T] := by
    let x := a*(2^k-1)
    let y := b*(2^h-1)
    change (2^T-1)*x=(2^S-1)*y at hu
    rw [Nat.sub_mul,Nat.sub_mul,one_mul,one_mul] at hu
    have := Nat.le_mul_of_pos_left x (Nat.two_pow_pos T)
    have := Nat.le_mul_of_pos_left y (Nat.two_pow_pos S)
    have heq : x + 2^S*y = y+2^T*x := by omega
    have h1 := Nat.modEq_zero_iff_dvd.mpr
      (dvd_mul_of_dvd_left (Nat.pow_dvd_pow 2 hTS.le) y)
    have h2 := Nat.modEq_zero_iff_dvd.mpr (dvd_mul_right (2^T) x)
    simpa only [add_zero] using ((h1.symm.add_left x).trans
      ((show x+2^S*y ≡ y+2^T*x [MOD 2^T] from heq ▸ Nat.ModEq.refl _).trans (h2.add_left y)))
  by_cases hsmall : h+k ≤ T
  · have hprod := Nat.pow_le_pow_right (by decide : 0 < 2) hsmall
    rw [pow_add] at hprod
    have h1 : a*(2^k-1) < 2^T :=
      lt_of_le_of_lt (Nat.mul_le_mul_left _ (Nat.sub_le _ _)) ((Nat.mul_lt_mul_of_pos_right ha' (Nat.two_pow_pos _)).trans_le hprod)
    have h2 : b*(2^h-1) < 2^T := by
      rw [Nat.mul_comm] at hprod
      exact lt_of_le_of_lt (Nat.mul_le_mul_left _ (Nat.sub_le _ _))
        ((Nat.mul_lt_mul_of_pos_right hb' (Nat.two_pow_pos _)).trans_le hprod)
    rw [hmod.eq_of_lt_of_lt h1 h2] at hu
    have hpos := Nat.mul_pos hb (by have := Nat.one_lt_pow hh.ne' (by decide : 1 < 2); omega : 0 < 2^h-1)
    exact (Nat.mul_lt_mul_of_pos_right (by omega : 2^T-1 < 2^S-1) hpos).ne hu
  have hhK : h < k := by omega
  have hmul := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : T+k ≤ S+h)
  rw [pow_add,pow_add] at hmul
  have hbsmall : b < 2^h := by
    by_contra! hle
    have h1 := Nat.mul_le_mul_left (2^S-1) hle
    have h2 := Nat.mul_le_mul_right (2^k) (show n ≤ 2^T-1 by omega)
    have h4 := Nat.mul_le_mul_left n (Nat.sub_le (2^k) 1)
    rw [Nat.sub_mul,one_mul] at h1
    rw [Nat.sub_mul,one_mul] at h2
    have h5 := Nat.le_mul_of_pos_left (2^k) (Nat.two_pow_pos T)
    have h3 := Nat.pow_lt_pow_right (by decide : 1 < 2) hhK
    omega
  have heq := (hna.symm.trans (hnb.of_dvd (Nat.pow_dvd_pow 2 hhK.le))).eq_of_lt_of_lt ha' hbsmall
  subst b
  have hc : a*2^h ≡ a*2^k [MOD 2^T] := by
    have h1 := hmod.symm.add_right a
    rwa [show a*(2^h-1)+a=a*2^h by rw [Nat.mul_sub,mul_one,Nat.sub_add_cancel (Nat.le_mul_of_pos_right _ (Nat.two_pow_pos _))],
      show a*(2^k-1)+a=a*2^k by rw [Nat.mul_sub,mul_one,Nat.sub_add_cancel (Nat.le_mul_of_pos_right _ (Nat.two_pow_pos _))]] at h1
  have hdiv := (Nat.modEq_iff_dvd' (Nat.mul_le_mul_left a
    (Nat.pow_le_pow_right (by decide : 0 < 2) hhK.le))).mp hc
  have hsub : a*2^k-a*2^h=a*2^h*(2^(k-h)-1) := by
    rw [Nat.mul_sub,mul_one,Nat.mul_assoc,← pow_add,Nat.add_sub_of_le hhK.le]
  rw [hsub] at hdiv
  have ho : Nat.Coprime 2 (2^(k-h)-1) := by
    obtain ⟨i,hi⟩ := Nat.exists_eq_succ_of_ne_zero (show k-h ≠ 0 by omega)
    apply Nat.coprime_two_left.mpr
    refine ⟨2^i-1,?_⟩
    rw [hi,pow_succ]
    have := Nat.two_pow_pos i
    omega
  have hx := Nat.le_of_dvd (Nat.mul_pos ha (Nat.two_pow_pos h))
    ((ho.pow_left T).dvd_of_dvd_mul_right hdiv)
  have hm := Nat.pow_le_pow_right (by decide : 0 < 2) hh2
  rw [two_mul,pow_add] at hm
  exact (Nat.mul_lt_mul_of_pos_right ha' (Nat.two_pow_pos _)).not_ge (hm.trans hx)

/-- Multiples of this stride have two coprime divisors of size ≥ 2C. -/
def stride (C : ℕ) := 2*C*(2*C+1)

theorem stride_good (hC : 0 < C) (hT : 0 < T) (hX : T ≤ C*(L+1))
    (hd : stride C ∣ T) : SmoothPowers ((L+1)/2) T := by
  intro p hp a ha
  have he : 2*C ∣ T := dvd_trans (dvd_mul_right _ (2*C+1)) hd
  have hf : 2*C+1 ∣ T := dvd_trans (dvd_mul_left _ (2*C)) hd
  have bound : 2*C*p^a ≤ T := by
    by_cases h : p ∣ 2*C
    · have h' : ¬ p ∣ 2*C+1 := by
        intro h1
        exact hp.not_dvd_one ((Nat.dvd_add_iff_right h).mpr h1)
      have := (hp.coprime_pow_of_not_dvd h').mul_dvd_of_dvd_of_dvd hf ha
      exact le_trans (Nat.mul_le_mul_right _ (Nat.le_succ (2*C))) (Nat.le_of_dvd hT this)
    exact Nat.le_of_dvd hT ((hp.coprime_pow_of_not_dvd h).mul_dvd_of_dvd_of_dvd he ha)
  have := Nat.le_of_mul_le_mul_left (by nlinarith : C*(2*p^a) ≤ C*(L+1)) hC
  omega

def Robust (n T : ℕ) : Prop :=
  ¬ Short n T ∧ ∀ x, Flip n x → ¬ Short x T

theorem pad {M : ℕ} (hC : 0 < C) (hL : Ladder n L) (hN : n < 2^M)
    (hroom : M + 2*stride C ≤ C*(L+1)) :
    ∃ T : ℕ, M < T ∧ T ≤ M + 2*stride C ∧ Robust n T := by
  let D := stride C
  have hd : 0 < D := by unfold D stride; positivity
  let V := (M/D+1)*D
  have hv : M < V := (Nat.div_lt_iff_lt_mul hd).mp (Nat.lt_succ_self _)
  have hv' : V ≤ M+D := by
    have := Nat.div_mul_le_self M D
    unfold V
    rw [Nat.succ_mul]
    omega
  have hdv : D ∣ V := dvd_mul_left _ _
  have hn0 : 0 < n := (Nat.two_pow_pos _).trans hL.1
  have hN' := hN.trans_le (Nat.pow_le_pow_right (by decide : 0 < 2) hv.le)
  have hrob (T : ℕ) (ht : M < T) (hh : T ≤ M+2*D) (he : D ∣ T) (hf : ¬ Short n T) :
      Robust n T := by
    have hs := stride_good hC (by omega : 0 < T) (hh.trans hroom) he
    have h2 : 2 ∣ T := dvd_trans (dvd_mul_of_dvd_left (dvd_mul_right 2 C) (2*C+1)) he
    exact ⟨hf,fun _ hx => all_flips hL hs h2 hx⟩
  by_cases h : Short n V
  · have hh : ¬ Short n (V+D) := one_length hn0 hN' (by omega : V < V+D) h
    exact ⟨V+D,by omega,by omega,hrob _ (by omega) (by omega)
      (dvd_add hdv (dvd_refl _)) hh⟩
  exact ⟨V,hv,by omega,hrob _ hv (by omega) hdv h⟩

/-- The excluded widths for the edited values form one common set.
    For the unedited value we add at most one more length for each n. -/
theorem many_robust (hL : 0 < L) (hp : Ladder n L) (C : ℕ) :
    ∃ E : Finset ℕ, E.card ≤ (Exceptions C L).card+1 ∧
      ∀ T : ℕ, 0 < T → T ≤ C*(L+1) → n < 2^T → 2 ∣ T → T ∉ E → Robust n T := by
  classical
  let F := (Icc 1 (C*(L+1))).filter fun T => n < 2^T ∧ Short n T
  have hn0 : 0 < n := (Nat.two_pow_pos _).trans hp.1
  have hcard : F.card ≤ 1 := by
    apply Finset.card_le_one.mpr
    intro i hi j hj
    have hi' := (mem_filter.mp hi).2
    have hj' := (mem_filter.mp hj).2
    rcases lt_trichotomy i j with h|h|h
    · exact (one_length hn0 hi'.1 h hi'.2 hj'.2).elim
    · exact h
    exact (one_length hn0 hj'.1 h hj'.2 hi'.2).elim
  refine ⟨Exceptions C L ∪ F,(card_union_le _ _).trans (by omega),?_⟩
  intro T ht ht' hN he hn
  have hu := mt mem_union.mpr hn
  have hg := uniform hL ht ht' (fun h => hu (Or.inl h))
  exact ⟨fun h => hu (Or.inr (mem_filter.mpr ⟨mem_Icc.mpr ⟨ht,ht'⟩,hN,h⟩)),
    (hg n hp).2 he⟩

#print axioms smooth
#print axioms seeds_log
#print axioms bad_log
#print axioms uniform
#print axioms exceptions_log
#print axioms sparse_exceptions
#print axioms piece
#print axioms one_length
#print axioms stride_good
#print axioms pad
#print axioms many_robust

end OrbitChain.Contact.Pattern
