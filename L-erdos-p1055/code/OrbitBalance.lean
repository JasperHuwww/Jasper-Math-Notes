import OrbitExcursion
import OrbitRuns

/- Turning bounded lengths for nonnegative prefixes into a strict cost
   improvement. The finite enumeration is a separate input. -/
namespace OrbitChain.Balance
open OrbitChain.Excursion

variable {l : ℕ → ℕ} {a b c d e h i j r s H m : ℕ}

/-- Only windows of at most c whole blocks are tested. -/
def Check (l : ℕ → ℕ) (h c H : ℕ) : Prop :=
  ∀ i j, i ≤ j → j ≤ h → j ≤ i+c →
    (∀ t, i < t → t ≤ j → gaps l i + t ≤ gaps l t + i) →
    j < i+c ∧ gaps l j + i ≤ gaps l i + j + H

def potential (l : ℕ → ℕ) (c j : ℕ) : ℤ :=
  (c : ℤ) * ((gaps l j : ℤ) - j) + j

theorem until_c (hc : 0 < c) (hij : j ≤ i+c)
    (hp : potential l c i < potential l c j) :
    gaps l i + j ≤ gaps l j + i := by
  by_contra! h
  have hh : (gaps l j : ℤ) - j + 1 ≤ (gaps l i : ℤ) - i := by omega
  have hh' := mul_le_mul_of_nonneg_left hh (show 0 ≤ (c : ℤ) by omega)
  unfold potential at hp
  rw [mul_add,mul_one] at hh'
  omega

theorem strict_prefix (hc : 0 < c) (test : Check l h c H) :
    PrefixBound (potential l c) h (c*H+(c-1)) := by
  intro i hi hp
  have bound (j : ℕ) (hij : i ≤ j) (hj : j ≤ h) (hj' : j ≤ i+c) :=
    test i j hij hj hj' (fun t ht ht' => until_c hc (by omega) (hp t ht (by omega)))
  have hh : h < i+c := by
    by_contra! he
    exact (bound (i+c) (by omega) he le_rfl).1.false
  have hn := (bound h hi le_rfl hh.le).2
  have hlep : (gaps l h : ℤ) - h ≤ (gaps l i : ℤ) - i + H := by omega
  have hmul := mul_le_mul_of_nonneg_left hlep (show 0 ≤ (c : ℤ) by omega)
  rw [mul_add] at hmul
  unfold potential
  push_cast
  omega

theorem compression (hc : 0 < c) (test : Check l h c H) :
    c * gaps l h + h + 1 ≤ c*h + c*H + c := by
  have hr := total (strict_prefix hc test)
  rw [show potential l c 0 = 0 by simp [potential,gaps],zero_add] at hr
  unfold potential at hr
  rw [mul_sub] at hr
  push_cast at hr
  omega

/-- The three transition letters and the two boundary strips, together
    with the initial ungrouped twos, account for at most 142 letters. -/
structure Account (l : ℕ → ℕ) (h a r e s b : ℕ) : Prop where
  phase : a ≤ 6*r+5
  ends : e ≤ 142
  count : s = a + e + h + gaps l h
  cost : 3*a + 4*r + e + 5*h + gaps l h ≤ b

theorem cost (hc : 2 ≤ c) (test : Check l h c H) (acc : Account l h a r e s b) :
    6*c*s + b ≤ 2*c*b + s + 4*c*(H+143) + 6 := by
  have hh := compression (by omega) test
  obtain ⟨ha,he,hs,hb⟩ := acc
  have hi := Nat.mul_le_mul_left c he
  have hr := Nat.mul_le_mul_right r hc
  have hb' := Nat.mul_le_mul_left (2*c-1) hb
  have hc' : 2*c-1+1 = 2*c := by omega
  rw [hs]
  nlinarith only [hh,ha,hi,hr,hb',congrArg (· * b) hc',
    congrArg (· * (3*a+4*r+e+5*h+gaps l h)) hc']

theorem density (hc : 2 ≤ c) (test : Check l h c H) (acc : Account l h a r e s b)
    (hd : d ≤ e + gaps l h) :
    2*c*d + s + 1 ≤ c*s + d + c*(H+143) := by
  have hh := compression (by omega) test
  obtain ⟨ha,he,hs,hb⟩ := acc
  have hi := Nat.mul_le_mul_left c he
  have hn := Nat.mul_le_mul_right a (show 1 ≤ c by omega)
  have hd' := Nat.mul_le_mul_left (2*c-1) hd
  have hc' : 2*c-1+1 = 2*c := by omega
  rw [hs]
  nlinarith only [hh,hi,hn,hd',congrArg (· * d) hc',congrArg (· * (e+gaps l h)) hc']

theorem short (hc : 2 ≤ c) (test : Check l h c H) (acc : Account l h a r e s b)
    (hb : b < 3*s) : s ≤ 2*c*(H+142)+4 := by
  have hh := compression (by omega) test
  obtain ⟨ha,he,hs,hle⟩ := acc
  have hg : h + 2*r + 1 ≤ e + gaps l h := by omega
  have hi := Nat.mul_le_mul_left c he
  have hr := Nat.mul_le_mul_right r hc
  have hg' := Nat.mul_le_mul_left (2*c-1) hg
  have hc' : 2*c-1+1 = 2*c := by omega
  rw [hs]
  nlinarith only [hh,ha,hi,hr,hg',congrArg (· * (h+2*r+1)) hc',
    congrArg (· * (e+gaps l h)) hc']

theorem short_of_budget (hc : 2 ≤ c) (test : Check l h c H) (acc : Account l h a r e s b)
    (hm : m ≤ 4*s) (hsize : 2^s*2^b < (2:ℕ)^m) : s ≤ 2*c*(H+142)+4 := by
  rw [← pow_add] at hsize
  have := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp hsize
  exact short hc test acc (by omega)

def heavy (w : ℕ → ℕ) (n : ℕ) :=
  ∑ i ∈ Finset.range n, if w i = 128 then 1 else 0

/-- A run of six 8's costs seven nonzero positions modulo 7. -/
theorem phase {u w : ℕ → ℕ}
    (hu : ∀ i ≤ a, 7 < u i ∧ (u i).Prime)
    (hw : ∀ i < a, (w i = 8 ∨ w i = 128) ∧ u i + 1 = w i * u (i+1)) :
    a ≤ 6*heavy w a + 5 := by
  have hn (i : ℕ) (hi : i ≤ a) : u i%7 ≠ 0 := by
    intro he
    rcases (hu i hi).2.eq_one_or_self_of_dvd 7 (Nat.dvd_iff_mod_eq_zero.mpr he) with h|h <;>
      have := (hu i hi).1 <;> omega
  have aux (n : ℕ) (h : n ≤ a) : n + u 0%7 ≤ 6*heavy w n + u n%7 := by
    induction n with
    | zero => simp [heavy]
    | succ n ih =>
      have h0 := ih (by omega)
      have h1 := hn (n+1) h
      obtain ⟨hl,he⟩ := hw n h
      rw [show heavy w (n+1) = heavy w n + (if w n=128 then 1 else 0) from
        Finset.sum_range_succ _ _]
      rcases hl with h8|h128
      · rw [h8] at he ⊢
        rw [ite_eq_right (by decide : (8:ℕ) ≠ 128)]
        omega
      · rw [ite_eq_left h128]
        omega
  have := aux a le_rfl
  have := hn 0 (Nat.zero_le _)
  omega

def Allowed (x : ℕ) := x = 2 ∨ x = 4 ∨ x = 8 ∨ x = 16 ∨
    x = 32 ∨ x = 64 ∨ x = 128 ∨ x = 256

theorem classes {u w : ℕ → ℕ} (p : Phases.Path s u w)
    (hw : ∀ i < s, Allowed (w i)) (hi : i+1 < s) :
    (w i = 8 ∨ w i = 128) ∨ ((w i = 2 ∨ w i = 32) ∧ w i%15=2) := by
  have hx := Phases.edge p hi
  have hl := hw i (by omega)
  unfold Phases.Edge at hx
  unfold Allowed at hl
  omega

theorem phases {u w : ℕ → ℕ} (p : Phases.Path s u w)
    (hw : ∀ i < s, Allowed (w i)) :
    ∃ a ≤ s, a ≤ 6*heavy w a + 5 ∧
      (∀ i < a, w i = 8 ∨ w i = 128) ∧
      ∀ i, a+2 ≤ i → i+1 < s → w i = 2 ∨ w i = 32 := by
  classical
  have get (a : ℕ) (ha : a ≤ s) (h : ∀ i < a, w i = 8 ∨ w i = 128) :
      a ≤ 6*heavy w a + 5 :=
    phase (fun i hi => p.primes i (hi.trans ha))
      (fun i hi => ⟨h i hi,(p.ratios i (hi.trans_le ha)).2.2⟩)
  by_cases hh : ∃ i, i+1 < s ∧ w i%15=2
  · let a := Nat.find hh
    have hc : a+1 < s ∧ w a%15=2 := Nat.find_spec hh
    have h (i : ℕ) (hi : i < a) : w i = 8 ∨ w i = 128 := by
      exact (classes p hw (i := i) (by omega)).resolve_right
        (fun h => Nat.find_min hh hi ⟨by omega,h.2⟩)
    refine ⟨a,by omega,get a (by omega) h,h,?_⟩
    intro i hi he
    have h2 := Phases.two_phase p hi he hc.2
    have := classes p hw he
    omega
  · have h (i : ℕ) (hi : i < s-1) : w i = 8 ∨ w i = 128 :=
      (classes p hw (i := i) (by omega)).resolve_right (fun h => hh ⟨i,by omega,h.2⟩)
    exact ⟨s-1,by omega,get _ (by omega) h,h,by omega⟩

/-- The arithmetic interval from an actual run at an interior vertex. -/
def Pure (m L y : ℕ) : Prop :=
  2*L < m ∧ ∀ j ≤ L,
    2^m < 1+2^j*(y-1) ∧ 1+2^j*(y-1) < (2^m)^2 ∧ (1+2^j*(y-1)).Prime

open OrbitChain.Contact

theorem extract {u w : ℕ → ℕ} {L : ℕ} (hm : 7 ≤ 2^m) (hs : 2*s < m)
    (hu : ∀ i ≤ s, 2^m < u i ∧ u i < (2^m)^2 ∧ (u i).Prime)
    (hw : ∀ i < s, 2 ∣ w i ∧ 2 ≤ w i ∧ u i + 1 = w i * u (i+1))
    (hi : i ≤ s) (hL : L ≤ run w i) : Pure m L (u i) := by
  have := run_le w i
  refine ⟨by omega,?_⟩
  have hp (j : ℕ) (hj : j ≤ i) : 7 < u j ∧ (u j).Prime :=
    ⟨hm.trans_lt (hu j (hj.trans hi)).1,(hu j (hj.trans hi)).2.2⟩
  intro j hj
  rw [← run_value hp (fun t ht => hw t (ht.trans_le hi)) j (hj.trans hL)]
  exact hu _ ((Nat.sub_le _ _).trans hi)

theorem pure_chain {L y : ℕ} (hp : Pure m L y) : Chain (2^m) L y := by
  let v (i : ℕ) := 1+2^(L-i)*(y-1)
  have hy : 1 < 1+2^0*(y-1) := lt_of_le_of_lt (by exact Nat.two_pow_pos m)
    (hp.2 0 (Nat.zero_le _)).1
  refine ⟨v,fun _ => 2,?_,fun i hi => hp.2 _ (Nat.sub_le _ _),?_,?_⟩
  · simp only [v,Nat.sub_self,pow_zero,one_mul] at *
    omega
  · intro j hj
    refine ⟨dvd_refl 2,le_rfl,?_⟩
    change v j + 1 = 2*v (j+1)
    unfold v
    rw [show L-j=L-(j+1)+1 by omega,pow_succ,Nat.mul_assoc,Nat.mul_left_comm _ 2]
    omega
  · simp only [Finset.prod_const, Finset.card_range, ← pow_add]
    exact (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mpr (by have := hp.1; omega)

theorem pure_miss {L y : ℕ} (hp : Pure m L y) : Miss (2^m) L y :=
  miss_of_chain (pure_chain hp)

/-- The accounting side of the finite dichotomy, including a lower bound
    on the actual product. -/
def Certificate (w : ℕ → ℕ) (s c H : ℕ) : Prop :=
  ∃ (l : ℕ → ℕ) (h a r e b : ℕ), Check l h c H ∧ Account l h a r e s b ∧
    2^b ≤ ∏ i ∈ Finset.range s, w i

/-- Two alternatives supplied by the finite computations on the restricted
    alphabet. The external computation is not an axiom in this file. -/
def Alternatives (w : ℕ → ℕ) (s c H : ℕ) : Prop :=
  Certificate w s c H ∨ ∃ i ≤ s, i ≤ run w i + 23 ∧ s ≤ i+23

theorem isolate {w u : ℕ → ℕ} (hm : 7 ≤ 2^m) (hs : 2*s < m) (hk : m ≤ 4*s)
    (hu : ∀ i ≤ s, 2^m < u i ∧ u i < (2^m)^2 ∧ (u i).Prime)
    (hw : ∀ i < s, 2 ∣ w i ∧ 2 ≤ w i ∧ u i + 1 = w i * u (i+1))
    (hprod : 2^s * (∏ i ∈ Finset.range s, w i) < 2^m)
    (hc : 2 ≤ c) (hl : 2*c*(H+142)+4 < s) (hcases : Alternatives w s c H) :
    ∃ i ≤ s, let L := run w i
             i ≤ L+23 ∧ s ≤ i+23 ∧ s ≤ L+46 ∧ m ≤ 4*L+184 ∧
             Pure m L (u i) ∧ Miss (2^m) L (u i) := by
  rcases hcases with ⟨l,h,a,r,e,b,test,acc,hb⟩|⟨i,hi,h1,h2⟩
  · have hs' := short_of_budget hc test acc hk
      ((Nat.mul_le_mul_left _ hb).trans_lt hprod)
    omega
  · have hp := extract hm hs hu hw hi (le_refl _)
    exact ⟨i,hi,h1,h2,by omega,by omega,hp,pure_miss hp⟩

theorem cover_of_pure {D A y : ℕ} (hm : 7 ≤ 2^m) (hk : m ≤ 4*s)
    (hc : 2 ≤ c) (hl : 2*c*(H+142)+4 < s)
    (hpow : 2^s ≤ D) (hsize : 2^s*D < 2^m) (hA : A < D)
    (hb : y.Prime) (hbM : 2^m < y)
    (hbound : D*y < (2^m)^2+2^m) (htop : D*y-A < (2^m)^2)
    (hpure : ∀ L z, s ≤ L+46 → m ≤ 4*L+184 → ¬Pure m L z) :
    let X := fun j : ℕ => (fun x => x - Nat.gcd D x)^[j] A
    let V := (Finset.Iic s).image X
    let w := fun j : ℕ => Nat.gcd D (X (j+1)) / Nat.gcd D (X j)
    X s = 0 → V.card = s+1 →
    (∀ x ∈ V, ∀ z ∈ V, x < z → 2*Nat.gcd D z ∣ Nat.gcd D x) →
    Alternatives w s c H → Covered D (2^m) y V := by
  intro X V w hend hcard hnest cases
  by_contra miss
  obtain ⟨u,w',he,_,_,hu,hw,hprod⟩ :=
    chain_of_miss_ratios (by omega) hsize hA hb hbM hbound htop hend hcard hnest miss
  change w' = w at he
  rw [he] at hw hprod
  have hs : 2*s < m := by
    apply (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
    rw [two_mul,pow_add]
    exact lt_of_le_of_lt (Nat.mul_le_mul_left _ hpow) hsize
  obtain ⟨i,_,_,_,hs',hm',hp,_⟩ := isolate hm hs hk hu hw hprod hc hl cases
  exact hpure _ _ hs' hm' hp


/-- Consequences of the computed reverse bounds, reading complete blocks
    in the opposite order from the original forward scan. -/
theorem numerical (test : Check l h 161 63) (acc : Account l h a r e s b) :
    965*s ≤ 321*b+132670 ∧
    (∀ d, d ≤ e + gaps l h → 321*d ≤ 160*s+33165) ∧
    (b < 3*s → s ≤ 66014) := by
  refine ⟨?_,?_,?_⟩
  · have := cost (by decide) test acc
    omega
  · intro d hd
    have := density (by decide) test acc hd
    omega
  · intro hb
    exact short (by decide) test acc hb

/-- All short sections obey the computed cost bound. For a section
    containing a chosen run, allow up to 534 letters outside it. -/
def Section (n b g : ℕ) : Prop :=
  (g = 0 ∧ 965*n ≤ 321*b+132670) ∨ (n ≤ g+534 ∧ n ≤ b)

theorem section_loss {g : ℕ} (hh : Section s b g) :
    965*s ≤ 321*b + 644*g + 343896 := by
  unfold Section at hh
  omega

theorem piecewise {n : ℕ} {len bits run : ℕ → ℕ}
    (hp : ∀ i < n, Section (len i) (bits i) (run i)) :
    965 * (∑ i ∈ Finset.range n, len i) ≤ 321 * (∑ i ∈ Finset.range n, bits i) +
      644 * (∑ i ∈ Finset.range n, run i) + 343896*n := by
  induction n with
  | zero => simp
  | succ n ih =>
    have := section_loss (hp n (by omega))
    have h := ih (fun i hi => hp i (by omega))
    simp only [Finset.sum_range_succ]
    omega

theorem exceptional {J : ℕ} {len bits run : ℕ → ℕ}
    (hp : ∀ i < J+1, Section (len i) (bits i) (run i))
    (hl : (∑ i ∈ Finset.range (J+1), len i) + J = s)
    (hb : (∑ i ∈ Finset.range (J+1), bits i) + J < 3*s) :
    s < 322*((∑ i ∈ Finset.range (J+1), run i) + 535*J + 534) := by
  have := piecewise hp
  omega

#print axioms numerical
#print axioms section_loss
#print axioms piecewise
#print axioms exceptional
#print axioms until_c
#print axioms strict_prefix
#print axioms compression
#print axioms cost
#print axioms density
#print axioms short
#print axioms short_of_budget
#print axioms phase
#print axioms phases
#print axioms extract
#print axioms pure_chain
#print axioms pure_miss
#print axioms isolate
#print axioms cover_of_pure
end OrbitChain.Balance
