import OrbitDensityIntervals

/- Products in a consecutive cluster of runs of length at least four.
   The base-six digit at r is an integer potential for r modulo 143. -/
namespace OrbitChain.Spacing.LongRuns
open OrbitChain.Contact

variable {i j l r d x y n : ℕ} {L X : ℕ → ℕ} {E : ℕ → ℕ → ℕ}

def wt : ℕ → ℕ
  | 0 => 929714176
  | 1 => 1146228736
  | 2 => 2672928256
  | 3 => 7684668736
  | 4 => 22093422616
  | _ => 63518590021

def weight (r : ℕ) := wt (2912221611734402947073724994008534305148965498214950552218658516782215695126136891046323808903196945609755395 / 6^r % 6)

def live (l r : ℕ) : Bool :=
  (List.range (l+1)).all fun j =>
    decide ((1+2^j*r)%11 ≠ 0 ∧ (1+2^j*r)%13 ≠ 0)

def jumpTo (d l r : ℕ) := (2*d*(2^l*r)+2*(d-1))%143

def testAt (r : ℕ) : Bool :=
  !live 4 r || ((List.range 5).all fun j =>
    !live (4+j) r || [16,46,61,76,91].all fun d =>
      let y := jumpTo d (4+j) r
      !live 4 y || decide (11776 * weight r ≤ d^3 * weight y))

set_option maxHeartbeats 12000000 in
set_option maxRecDepth 8192 in
theorem finite : (List.range 143).all testAt = true := by decide +kernel

theorem limits (r : ℕ) : 929714176 ≤ weight r ∧ weight r ≤ 63518590021 := by
  have hh : ∀ a : Fin 6, 929714176 ≤ wt a.val ∧ wt a.val ≤ 63518590021 := by decide
  exact hh ⟨_,Nat.mod_lt _ (by decide : 0 < 6)⟩

theorem low (h : live 9 (r%143) = true) : weight (r%143) ≤ 22093422616 := by
  have hh : ∀ a : Fin 143, live 9 a.val = true → weight a.val ≤ 22093422616 := by decide +kernel
  exact hh ⟨r%143,by omega⟩ h

theorem survives (hx : x = 1 ∨ Pure l x) (hl : 4 ≤ l) :
    live l ((x-1)%143) = true := by
  apply List.all_eq_true.mpr
  intro j hj
  apply decide_eq_true
  rcases hx with rfl|hx
  · simp
  have h1 := FiniteCost.fifteen hx (by omega)
  have := hx.1
  have h2 := hx.2 j (by have := List.mem_range.mp hj;omega)
  have h3 := Nat.le_mul_of_pos_left (x-1) (Nat.two_pow_pos j)
  have h4 : 15 < 1+2^j*(x-1) := by omega
  have he : 1+2^j*((x-1)%143) ≡ 1+2^j*(x-1) [MOD 143] :=
    ((Nat.mod_modEq _ _).mul_left _).add_left _
  have h5 := he.of_dvd (by decide : 11 ∣ 143)
  have h6 := he.of_dvd (by decide : 13 ∣ 143)
  unfold Nat.ModEq at h5 h6
  rw [h5,h6]
  constructor
  · intro hn
    rcases h2.eq_one_or_self_of_dvd 11 (Nat.dvd_iff_mod_eq_zero.mpr hn) with h|h <;> omega
  · intro hn
    rcases h2.eq_one_or_self_of_dvd 13 (Nat.dvd_iff_mod_eq_zero.mpr hn) with h|h <;> omega


theorem shorten (hx : x = 1 ∨ Pure l x) (hi : i ≤ l) : x = 1 ∨ Pure i x :=
  hx.imp_right (fun h => ⟨h.1,fun j hj => h.2 j (hj.trans hi)⟩)

theorem jump_mod (hd : 2 ≤ d) (he : y = 2*d*(1+2^l*(x-1))-1) :
    jumpTo d l ((x-1)%143) = (y-1)%143 := by
  have hh : y-1 = 2*d*(2^l*(x-1))+2*(d-1) := by
    rw [he,Nat.mul_add,Nat.mul_one];omega
  rw [hh]
  exact (((Nat.mod_modEq _ 143).mul_left (2^l)).mul_left (2*d)).add_right _

theorem gap (hx : x = 1 ∨ Pure l x) (hy : Pure r y) (hl : 4 ≤ l)
    (hr : 4 ≤ r) (hd : 2 ≤ d) (he : y = 2*d*(1+2^l*(x-1))-1) :
    d=16 ∨ d=46 ∨ d=61 ∨ d=76 ∨ d=91 ∨ 106 ≤ d := by
  have hx' : 15 ∣ x-1 := hx.elim (by rintro rfl;simp)
    (fun h => FiniteCost.fifteen h (by omega))
  have hy' := FiniteCost.fifteen hy (by omega)
  have hz := dvd_mul_of_dvd_right (dvd_mul_of_dvd_right hx' (2^l)) (2*d)
  have h1 : y-1 = 2*d*(2^l*(x-1))+2*(d-1) := by
    rw [he,Nat.mul_add,Nat.mul_one];omega
  suffices d ≠ 31 by omega
  rintro rfl
  have hp := hy.2 4 hr
  have hh : 31 ∣ 1+2^4*(y-1) := by rw [he];omega
  rcases hp.eq_one_or_self_of_dvd 31 hh with ha|ha <;> omega

theorem after_long (hx : x = 1 ∨ Pure l x) (hy : Pure r y) (hl : 9 ≤ l)
    (hr : 4 ≤ r) (hd : 2 ≤ d) (he : y = 2*d*(1+2^l*(x-1))-1) : 76 ≤ d := by
  have hx' : 11 ∣ x-1 := by
    rcases hx with rfl|hx
    · simp
    have := FiniteCost.fifteen hx (by omega)
    have := hx.1
    exact sweep_dvd (by decide) (by omega) (by decide +kernel) (by omega) hx.2
  have hz := dvd_mul_of_dvd_right hx' (2^l)
  have ha (j : ℕ) (hj : j ≤ 4) : ¬ 11 ∣ 1+2^j*(y-1) := by
    intro ht
    have := hy.1
    have := FiniteCost.fifteen hy (by omega)
    have := Nat.le_mul_of_pos_left (y-1) (Nat.two_pow_pos j)
    rcases (hy.2 j (by omega)).eq_one_or_self_of_dvd 11 ht with h|h <;> omega
  rcases gap hx hy (by omega) hr hd he with rfl|rfl|rfl|h|h|h
  · have := ha 2 (by decide);omega
  · have := ha 4 (by decide);omega
  · have := ha 0 (by decide);omega
  · omega
  · omega
  · omega


theorem price (hx : x = 1 ∨ Pure l x) (hy : Pure r y) (hl : 4 ≤ l)
    (hr : 4 ≤ r) (hd : 2 ≤ d) (he : y = 2*d*(1+2^l*(x-1))-1) :
    11776 * weight ((x-1)%143) ≤ d^3 * weight ((y-1)%143) := by
  have ht := Nat.mul_le_mul_left (d^3) (limits ((y-1)%143)).1
  by_cases hu : 9 ≤ l
  · have hh := low (survives (shorten hx hu) (by decide))
    have hg := Nat.pow_le_pow_left (after_long hx hy hu hr hd he) 3
    omega
  by_cases hh : 106 ≤ d
  · have hg := Nat.pow_le_pow_left hh 3
    have := (limits ((x-1)%143)).2
    omega
  have hmem : d ∈ [16,46,61,76,91] := by
    simp only [List.mem_cons,List.not_mem_nil,or_false]
    have := gap hx hy hl hr hd he
    omega
  have htest := List.all_eq_true.mp finite ((x-1)%143)
    (List.mem_range.mpr (by omega))
  simp only [testAt,survives (shorten hx hl) le_rfl,Bool.not_true,Bool.false_or] at htest
  have htest' := List.all_eq_true.mp htest (l-4) (List.mem_range.mpr (by omega))
  simp only [Nat.add_sub_of_le hl,survives hx hl,Bool.not_true,Bool.false_or] at htest'
  have hfinal := List.all_eq_true.mp htest' d hmem
  have hy' : y = 1 ∨ Pure r y := Or.inr hy
  simpa only [jump_mod hd he,survives (shorten hy' hr) le_rfl,Bool.not_true,Bool.false_or,
    decide_eq_true_eq] using hfinal


/-- The subinterval can begin or end inside a longer path. -/
theorem segment (hi : i < j)
    (hx : ∀ a, i ≤ a → a ≤ j → X a = 1 ∨ Pure (L a) (X a))
    (hy : ∀ a, i < a → a ≤ j → Pure (L a) (X a))
    (hl : ∀ a, i ≤ a → a ≤ j → 4 ≤ L a)
    (he : ∀ a, i ≤ a → a < j → 2 ≤ E a (a+1) ∧
      X (a+1) = 2*E a (a+1)*(1+2^L a*(X a-1))-1)
    (hm' : ∀ a b, i < a → a < b → b ≤ j → E i b = E i a * E a b) :
    11776^(j-i) * weight ((X i-1)%143) ≤ E i j^3 * weight ((X j-1)%143) ∧
    (E i j = 16^(j-i) ∨ 2*16^(j-i) ≤ E i j) := by
  induction j with
  | zero => omega
  | succ j ih =>
    have h1 := hx j (by omega) (by omega)
    have h2 := hy (j+1) hi le_rfl
    have h3 := hl j (by omega) (by omega)
    have h4 := hl (j+1) hi.le le_rfl
    obtain ⟨hd,hlink⟩ := he j (by omega) (by omega)
    have hp := price h1 h2 h3 h4 hd hlink
    have hgap := gap h1 h2 h3 h4 hd hlink
    have hd' : E j (j+1) = 16 ∨ 2*16 ≤ E j (j+1) := by omega
    rcases (show i ≤ j by omega).eq_or_lt with rfl|hij
    · simpa only [show i+1-i=1 by omega,pow_one] using And.intro hp hd'
    obtain ⟨hleft,hright⟩ := ih hij
      (fun a ha hb => hx a ha (by omega))
      (fun a ha hb => hy a ha (by omega))
      (fun a ha hb => hl a ha (by omega))
      (fun a ha hb => he a ha (by omega))
      (fun a b ha hb hc => hm' a b ha hb (by omega))
    rw [hm' j _ hij (by omega) le_rfl,show j+1-i=j-i+1 by omega,pow_succ,pow_succ 16]
    constructor
    · rw [mul_pow,Nat.mul_right_comm, Nat.mul_assoc (E i j^3)]
      calc
        _ ≤ E i j^3 * weight ((X j-1)%143) * 11776 := Nat.mul_le_mul_right _ hleft
        _ = E i j^3 * (11776 * weight ((X j-1)%143)) := by ring
        _ ≤ _ := Nat.mul_le_mul_left _ hp
    · rcases hright with ha|ha
      · rw [ha]
        rcases hd' with hb|hb
        · exact Or.inl (by rw [hb])
        right
        rw [Nat.mul_left_comm 2]
        exact Nat.mul_le_mul_left _ hb
      right
      rw [← Nat.mul_assoc]
      exact Nat.mul_le_mul ha (by omega)



def Bound (n e : ℕ) : Prop :=
  4096 * 11776^n ≤ 279841 * e^3 ∧ (e < 2^(4*n+1) → n ≤ 4)

theorem estimate {e a b : ℕ} (h : 11776^n * weight a ≤ e^3 * weight b)
    (hg : e = 16^n ∨ 2*16^n ≤ e) : Bound n e := by
  have hh := (Nat.mul_le_mul_left _ (limits a).1).trans
    (h.trans (Nat.mul_le_mul_left _ (limits b).2))
  have hl : 4096 * 11776^n ≤ 279841 * e^3 := by omega
  refine ⟨hl,?_⟩
  intro hc
  rw [pow_succ',pow_mul] at hc
  have he := hg.resolve_right hc.not_ge
  rw [he,← pow_mul,Nat.mul_comm n,pow_mul] at hl
  change 4096 * 11776^n ≤ 279841 * 4096^n at hl
  by_contra! h5
  obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le (show 5 ≤ n by omega)
  rw [hk,pow_add,pow_add] at hl
  have := Nat.pow_le_pow_left (show 4096 ≤ 11776 by decide) k
  have := Nat.pow_pos (by decide : 0 < 4096) (n:=k)
  omega

theorem real (h : Runs n L X E) (hi : i < j) (hj : j ≤ n)
    (hl : ∀ a, i ≤ a → a ≤ j → 4 ≤ L a) : Bound (j-i) (E i j) := by
  have hs := segment hi (X:=X) (E:=E)
    (fun a _ hb => Or.inr (h.pure a (by omega)))
    (fun a _ hb => h.pure a (by omega)) hl
    (fun a _ hb => h.link a (by omega))
    (fun a b ha hb hc => h.mult i a b ha hb (by omega))
  exact estimate hs.1 hs.2

theorem marked (h : Marked n L X E) (hi : i < j) (hj : j ≤ n)
    (hl : ∀ a, i ≤ a → a ≤ j → 4 ≤ L a) : Bound (j-i) (E i j) := by
  have hs := segment hi (X:=X) (E:=E)
    (fun a _ hb => by
      by_cases ha : a=0
      · exact Or.inl (ha.symm ▸ h.first)
      exact Or.inr (h.pure a (by omega) (by omega)))
    (fun a ha hb => h.pure a (by omega) (by omega)) hl
    (fun a _ hb => h.link a (by omega))
    (fun a b ha hb hc => h.mult i a b ha hb (by omega))
  exact estimate hs.1 hs.2

theorem eight {e : ℕ} (h : Bound 8 e) : 2^34 < e := by
  by_contra! ht
  have := Nat.pow_le_pow_left ht 3
  have := h.1
  omega


/-- This periodic walk attains the exponential rate of the two-modulus
    test. It asserts no primality of a lifted path. -/
theorem local_cycle :
    live 7 18 ∧ live 6 113 ∧ live 4 80 ∧
    jumpTo 16 7 18 = 113 ∧ jumpTo 16 6 113 = 80 ∧ jumpTo 46 4 80 = 18 ∧
    16*16*46 = 11776 := by decide +kernel

/-- Only steps touching a short run incur a correction. -/
def factor (l r : ℕ) :=
  if 4 ≤ r then (if 4 ≤ l then 1 else 1472) else 69*1472

def value (l x : ℕ) := if 4 ≤ l then weight ((x-1)%143) else 929714176

def losses (L : ℕ → ℕ) (n : ℕ) :=
  ∏ i ∈ Finset.range n, factor (L i) (L (i+1))

theorem extremes (l x : ℕ) :
    929714176 ≤ value l x ∧ value l x ≤ 63518590021 := by
  unfold value
  split
  · exact limits _
  · decide

theorem any_edge (hx : Pure l x) (hy : Pure r y) (hd : 2 ≤ d)
    (he : y = 2*d*(1+2^l*(x-1))-1) :
    11776 * value l x ≤ (d^3*factor l r) * value r y := by
  have hh := Nat.mul_le_mul (Nat.pow_le_pow_left hd 3) (extremes r y).1
  have h1 := (extremes l x).2
  rw [Nat.mul_right_comm (d^3)]
  by_cases hr : 4 ≤ r
  · by_cases hl : 4 ≤ l
    · simpa only [factor,value,ite_eq_left hr,ite_eq_left hl,Nat.mul_one] using
        price (.inr hx) hy hl hr hd he
    simp only [factor,ite_eq_left hr,ite_eq_right hl]
    rw [show value l x = 929714176 by simp [value,hl]]
    omega
  simp only [factor,ite_eq_right hr]
  omega

theorem path (h : Runs n L X E) (he : E 0 0 = 1) (hj : j ≤ n) :
    4096 * 11776^j ≤ 279841 * (E 0 j^3 * losses L j) := by
  have H (k : ℕ) (hk : k ≤ n) :
      11776^k * value (L 0) (X 0) ≤ (E 0 k^3 * losses L k) * value (L k) (X k) := by
    induction k with
    | zero => simp [he,losses]
    | succ k ih =>
      have hh := ih (by omega)
      obtain ⟨hd,hlink⟩ := h.link k hk
      have hp := any_edge (h.pure k (by omega)) (h.pure _ hk) hd hlink
      have heq : E 0 (k+1) = E 0 k * E k (k+1) := by
        by_cases h0 : k=0
        · simp [h0,he]
        exact h.mult 0 k _ (by omega) (by omega) hk
      have hl : losses L (k+1) = losses L k * factor (L k) (L (k+1)) :=
        Finset.prod_range_succ _ _
      rw [pow_succ,Nat.mul_right_comm,heq,hl,mul_pow]
      apply (Nat.mul_le_mul_right _ hh).trans
      rw [show E 0 k^3 * E k (k+1)^3 * (losses L k * factor (L k) (L (k+1))) =
        (E 0 k^3 * losses L k) * (E k (k+1)^3 * factor (L k) (L (k+1))) by ac_rfl,
        Nat.mul_assoc,Nat.mul_assoc (E 0 k^3 * losses L k), Nat.mul_comm _ 11776]
      exact Nat.mul_le_mul_left _ hp
  have hh := (Nat.mul_le_mul_left _ (extremes (L 0) (X 0)).1).trans
    ((H j hj).trans (Nat.mul_le_mul_left _ (extremes (L j) (X j)).2))
  omega

theorem miss {m s b P A : ℕ} (hm : 2 ≤ m)
    (h : Uncovered (2^m) (2^m) s b P A) :
    ∃ (n : ℕ) (L X : ℕ → ℕ) (E : ℕ → ℕ → ℕ), Runs n L X E ∧
      X 0 = b ∧ s = n + totals L n ∧ 2^s*E 0 n ≤ P ∧
      (2^s)^3 * (4096 * 11776^n) ≤ 279841 * (P^3 * losses L n) := by
  obtain ⟨_,y,e,he,hlim,_⟩ := Density.real_path hm h
  obtain ⟨n,L,X,E,hr,h0,he',hx,hs,_⟩ := ReturnCost.Flank.Plans.pack_range he
  rw [← he'] at hlim
  refine ⟨n,L,X,E,hr,hx,hs,hlim,?_⟩
  apply (Nat.mul_le_mul_left _ (path hr h0 le_rfl)).trans
  apply le_trans _ (Nat.mul_le_mul_left 279841
    (Nat.mul_le_mul_right _ (Nat.pow_le_pow_left hlim 3)))
  rw [mul_pow]
  exact le_of_eq (by ac_rfl)

#print axioms finite
#print axioms limits
#print axioms low
#print axioms survives
#print axioms shorten
#print axioms jump_mod
#print axioms gap
#print axioms after_long
#print axioms price
#print axioms segment
#print axioms estimate
#print axioms real
#print axioms marked
#print axioms eight
#print axioms local_cycle
#print axioms extremes
#print axioms any_edge
#print axioms path
#print axioms miss

end OrbitChain.Spacing.LongRuns
