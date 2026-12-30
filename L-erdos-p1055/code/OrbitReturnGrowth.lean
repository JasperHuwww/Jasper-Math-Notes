import OrbitMarked
/- A growth lemma for nontrivial return costs. A word begins and
ends with a non-doubling. Intermediate runs may be empty. -/
namespace OrbitChain.Spacing.ReturnGrowth
open OrbitChain.Contact

def V (x d m : ℕ) := 1 + 2^m*(2*d*x-1-1)

inductive Journey (Q : ℕ) : ℕ → ℕ → ℕ → Prop where
  | one {x d : ℕ} (hd : 2 ≤ d) (hu : Nat.Coprime (2*d*x-1) Q) : Journey Q x d (2*d*x-1)
  | more {x d m e z : ℕ} (hd : 2 ≤ d)
      (hu : ∀ i ≤ m, Nat.Coprime (V x d i) Q)
      (tail : Journey Q (V x d m) e z) : Journey Q x (d*e) z

def Price (Q B : ℕ) :=
  ∀ x e y : ℕ, 1 ≤ x → Q ∣ x-1 → Q ∣ y-1 → Journey Q x e y → B ≤ e

def Forced (Q P : ℕ) :=
  ∀ t : ℕ, (∀ i ≤ P-2, Nat.Coprime (1+2^i*t) Q) → Q ∣ t

variable {Q U x y d m e z B P : ℕ}

theorem projection (h : Journey U x e y) (hd : Q ∣ U) : Journey Q x e y := by
  induction h with
  | one hj hu => exact .one hj (hu.of_dvd_right hd)
  | more hj hu _ ih => exact .more hj (fun i hi => (hu i hi).of_dvd_right hd) ih

theorem monotone (h : Price Q B) (hd : Q ∣ U) : Price U B :=
  fun _ _ _ hx h1 h2 ht => h _ _ _ hx (hd.trans h1) (hd.trans h2) (projection ht hd)

theorem forced_of_sweep (S : Finset ℕ) (hS : ∀ p ∈ S, p.Prime ∧ p ≤ P ∧ Sweep p)
    (hQ : Q = ∏ p ∈ S, p) : Forced Q P := by
  intro t ht
  rw [hQ]
  apply Finset.prod_primes_dvd
  · intro p hp;exact Nat.prime_iff.mp (hS p hp).1
  intro p hp
  obtain ⟨h1,h2,h3⟩ := hS p hp
  by_contra hn
  obtain ⟨i,hi⟩ := h3 ⟨t%p,Nat.mod_lt _ h1.pos⟩
    (fun h => hn (Nat.dvd_iff_mod_eq_zero.mpr h))
  have hd : p ∣ 1+2^i.val*t := Nat.modEq_zero_iff_dvd.mp
    ((((Nat.mod_modEq t p).mul_left (2^i.val)).add_left 1).symm.trans
      (Nat.modEq_zero_iff_dvd.mpr hi))
  have hdiv : p ∣ Q := by rw [hQ];exact Finset.dvd_prod_of_mem _ hp
  have hc := (ht i.val (by omega)).of_dvd_right hdiv
  exact h1.coprime_iff_not_dvd.mp hc.symm hd

theorem split (hs : Forced Q P) (hP : 3 ≤ P) (hx : 1 ≤ x) (h : Journey Q x e y) :
    y < x*e^(P-1) ∨ ∃ u v t t', e = u*v ∧ 1 ≤ t' ∧ Q ∣ t-1 ∧ Q ∣ t'-1 ∧ Journey Q x u t ∧ Journey Q t' v y := by
  induction h with
  | @one x d hd hu =>
    have h1 := Nat.pow_le_pow_right (by omega : 0 < d) (by omega : 2 ≤ P-1)
    have h2 := Nat.mul_le_mul_right d hd
    rw [sq] at h1
    have h3 := Nat.mul_le_mul_right x (h2.trans h1)
    left
    have h4 : 0 < 2*d*x := Nat.mul_pos (by omega) hx
    rw [Nat.mul_comm x]
    omega
  | @more x d m e z hd hu tail ih =>
    have hp : 1 ≤ V x d m := by unfold V;omega
    by_cases hm : P-2 ≤ m
    · have hq := hs (2*d*x-1-1) (fun i hi => hu i (by omega))
      have hc : Nat.Coprime (2*d*x-1) Q := by
        have h1 := hu 0 (Nat.zero_le _)
        have h2 := Nat.le_mul_of_pos_right (2*d) hx
        simpa [V,show 1+(2*d*x-1-1)=2*d*x-1 by omega] using h1
      have hq' : Q ∣ V x d m-1 := by
        unfold V
        rw [Nat.add_sub_cancel_left]
        exact dvd_mul_of_dvd_right hq _
      exact Or.inr ⟨d,e,_,_,rfl,hp,hq,hq',Journey.one hd hc,tail⟩
    rcases ih hp with hh|⟨u,v,t,t',he,ht,hq,hq',h1,h2⟩
    · left
      have h3 := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : m+1 ≤ P-2)
      have h4 := Nat.pow_le_pow_left hd (P-2)
      have h5 : V x d m ≤ 2^m*(2*d*x) := by
        unfold V
        have h6 := Nat.le_mul_of_pos_right (2*d) hx
        have h7 := Nat.two_pow_pos m
        have h8 := Nat.mul_le_mul_left (2^m) (show 2 ≤ 2*d*x by omega)
        rw [Nat.mul_sub,Nat.mul_sub,Nat.mul_one]
        omega
      have h6 : V x d m ≤ x*d^(P-1) := by
        rw [show P-1=P-2+1 by omega,pow_succ]
        exact h5.trans (by have := Nat.mul_le_mul_right (d*x) (h3.trans h4);rw [pow_succ] at this;nlinarith)
      rw [mul_pow,← Nat.mul_assoc]
      exact hh.trans_le (Nat.mul_le_mul_right _ h6)
    · exact Or.inr ⟨d*u,v,t,t',by rw [he,Nat.mul_assoc],ht,hq,hq',.more hd hu h1,h2⟩


theorem larger (h : Journey Q x e y) (hx : 1 ≤ x) : 1 < y := by
  induction h with
  | @one x d hd _ => have := Nat.le_mul_of_pos_right (2*d) hx; omega
  | more _ _ _ ih => exact ih (by unfold V;omega)

theorem translate (h : Journey Q x e y) (hx : 1 ≤ x) (hz : 1 ≤ z) (he : x ≡ z [MOD Q]) :
    ∃ t, Journey Q z e t ∧ y ≡ t [MOD Q] ∧ 1 < t := by
  induction h generalizing z with
  | @one x d hd hu =>
    have h1 := Nat.le_mul_of_pos_right (2*d) hx
    have h2 := Nat.le_mul_of_pos_right (2*d) hz
    have hg := Nat.ModEq.sub_right (by omega : 1 ≤ 2*d*x) (by omega : 1 ≤ 2*d*z) (he.mul_left (2*d))
    exact ⟨_, .one hd (by rw [Nat.coprime_iff_gcd_eq_one,← hg.gcd_eq];exact hu),hg,by omega⟩
  | @more x d m e y hd hu tail ih =>
    have h1 := Nat.le_mul_of_pos_right (2*d) hx
    have h2 := Nat.le_mul_of_pos_right (2*d) hz
    have hg := Nat.ModEq.sub_right (by omega : 1 ≤ 2*d*x) (by omega : 1 ≤ 2*d*z) (he.mul_left (2*d))
    have hv (i : ℕ) : V x d i ≡ V z d i [MOD Q] :=
      ((Nat.ModEq.sub_right (by omega) (by omega) hg).mul_left (2^i)).add_left 1
    obtain ⟨t,ht,ht',ht0⟩ := ih (by unfold V;omega) (by unfold V;omega) (hv m)
    refine ⟨t,.more hd ?_ ht,ht',ht0⟩
    intro i hi
    rw [Nat.coprime_iff_gcd_eq_one,← (hv i).gcd_eq]
    exact hu i hi

/-- Either a word splits into two returns at the previous modulus,
    or its entire lifted endpoint is too small to return at U. -/
theorem lift_price (hs : Forced Q P) (hP : 3 ≤ P) (hb : Price Q B)
    (hu : Q ∣ U) {C : ℕ} (hC : C ≤ B^2) (hbig : (C-1)^(P-1) ≤ U) : Price U C := by
  intro x e y hx h1 h2 h
  obtain ⟨t,ht,he,ht1⟩ := translate h hx (le_refl 1) ((Nat.modEq_iff_dvd' hx).mpr h1).symm
  have hy := larger h hx
  have ht2 : U ∣ t-1 := ((Nat.ModEq.sub_right (by omega : 1 ≤ y) ht1.le he).dvd_iff (dvd_refl _)).mp h2
  rcases split hs hP (le_refl 1) (projection ht hu) with hlt | ⟨u,v,z,z',heq,hz',hd,hd',h3,h4⟩
  · rw [one_mul] at hlt
    by_contra! hsmall
    have hh := Nat.le_of_dvd (by omega : 0 < t-1) ht2
    have hbound := (Nat.pow_le_pow_left (by omega : e ≤ C-1) (P-1)).trans hbig
    omega
  · have hleft := hb _ _ _ (le_refl 1) (by simp) hd h3
    have hright := hb _ _ _ hz' hd' (hu.trans ht2) h4
    rw [heq]
    rw [sq] at hC
    exact hC.trans (Nat.mul_le_mul hleft hright)

theorem price_two (Q : ℕ) : Price Q 2 := by
  intro x e y _ _ _ h
  clear * - h
  induction h with
  | one hd _ => exact hd
  | more hd _ _ ih => exact hd.trans (Nat.le_mul_of_pos_right _ (by omega))

theorem upper (h : Price Q B) (hQ : 1 ≤ Q) : B ≤ Q+1 := by
  have he : 2*(Q+1)*1-1 = 2*Q+1 := by omega
  have hm : 1 ≡ 2*(Q+1)*1-1 [MOD Q] := by
    rw [he]
    apply (Nat.modEq_iff_dvd' (by omega)).mpr
    rw [Nat.add_sub_cancel]
    exact dvd_mul_left _ _
  have hu : Nat.Coprime (2*(Q+1)*1-1) Q := by
    rw [Nat.coprime_iff_gcd_eq_one,← hm.gcd_eq];simp
  exact h _ _ _ (le_refl 1) (by simp) ((Nat.modEq_iff_dvd' (by omega)).mp hm) (.one (by omega) hu)

/-- Unbounded minimum return cost is equivalent to unbounded moduli for
a divisibility chain in which each modulus has a finite sweeping length. -/
theorem unbounded_iff (q : ℕ → ℕ) (hq : ∀ i, 1 ≤ q i)
    (hdiv : ∀ i j, i ≤ j → q i ∣ q j)
    (hs : ∀ i, ∃ p, 3 ≤ p ∧ Forced (q i) p) :
    (∀ B, ∃ i, Price (q i) B) ↔ (∀ M, ∃ i, M ≤ q i) := by
  constructor
  · intro h M
    obtain ⟨i,hi⟩ := h (M+1)
    have := upper hi (hq i)
    exact ⟨i,by omega⟩
  · intro h B
    suffices he : ∃ i, Price (q i) (B+2) by
      obtain ⟨i,hi⟩ := he
      exact ⟨i,fun x e y hx h1 h2 ht => (Nat.le_add_right B 2).trans (hi x e y hx h1 h2 ht)⟩
    induction B with
    | zero => exact ⟨0,price_two _⟩
    | succ B ih =>
      obtain ⟨i,hi⟩ := ih
      obtain ⟨p,hp,hf⟩ := hs i
      obtain ⟨j,hj⟩ := h ((B+2)^(p-1))
      have ht := Nat.le_of_dvd (hq (max i j)) (hdiv j _ (le_max_right i j))
      exact ⟨max i j,lift_price hf hp hi (hdiv i _ (le_max_left i j))
        (by nlinarith) (by simpa [show B+1+2-1=B+2 by omega] using hj.trans ht)⟩

#print axioms projection
#print axioms monotone
#print axioms forced_of_sweep
#print axioms split
#print axioms larger
#print axioms translate
#print axioms lift_price
#print axioms price_two
#print axioms upper
#print axioms unbounded_iff

end OrbitChain.Spacing.ReturnGrowth
