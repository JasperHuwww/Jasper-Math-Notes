import OrbitChain
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Finset.Union

/- Finite parts of the contact resolution test. Analytic supply of primes
   in almost all short progressions is NOT assumed in any closed theorem. -/
namespace OrbitChain.Resolution

theorem packet_bound {E F : ℕ} (S bad : Finset ℕ)
    (hF : ∀ b ∈ S, F ≤ E*b)
    (h : ∀ b ∈ S, ∀ i < E, E*b-F+i ∈ bad) :
    S.card * E ≤ bad.card := by
  let f := fun t : ℕ × ℕ => E*t.1-F+t.2
  rw [← Finset.card_range E, ← Finset.card_product]
  apply Finset.card_le_card_of_injOn f
  · intro t ht
    obtain ⟨hb,hi⟩ := Finset.mem_product.mp ht
    exact h _ hb _ (Finset.mem_range.mp hi)
  · rintro ⟨a,i⟩ ha ⟨b,j⟩ hb he
    obtain ⟨ha',hi⟩ := Finset.mem_product.mp ha
    obtain ⟨hb',hj⟩ := Finset.mem_product.mp hb
    have hua := hF _ ha'
    have hub := hF _ hb'
    rw [Finset.mem_range] at hi hj
    dsimp only at hi hj hua hub
    change E*a-F+i = E*b-F+j at he
    have hab : a = b := by
      rcases lt_trichotomy a b with hl|hl|hl
      · have hk := Nat.mul_le_mul_left E (show a+1 ≤ b from hl)
        rw [Nat.mul_succ] at hk
        omega
      · exact hl
      · have hk := Nat.mul_le_mul_left E (show b+1 ≤ a from hl)
        rw [Nat.mul_succ] at hk
        omega
    subst b
    exact Prod.ext rfl (Nat.add_left_cancel he)

theorem avoid_multiple {q M X W : ℕ} (S : Finset ℕ) (hm : 0 < M) (hq : M < q)
    (h : ∀ p ∈ S, X < p ∧ p ≤ X+W) (hc : W/M + 1 < S.card) :
    ∃ p ∈ S, ¬ q ∣ p+1 := by
  by_contra! hdiv
  have hb : S.card ≤ W/M + 1 := by
    let f := fun p : ℕ => (p-X)/q
    rw [← Finset.card_range (W/M + 1)]
    apply Finset.card_le_card_of_injOn f
    · intro p hp
      have hh := h p hp
      apply Finset.mem_range.mpr
      apply (Nat.div_lt_iff_lt_mul (hm.trans hq)).mpr
      have hh' := Nat.lt_mul_div_succ W hm
      rw [Nat.mul_comm] at hh'
      exact lt_of_le_of_lt (by omega : p-X ≤ W) (hh'.trans_le (Nat.mul_le_mul_left _ hq.le))
    · intro p hp r hr he
      have hu := (h _ hp).1
      have hv := (h _ hr).1
      have heq := (Nat.modEq_zero_iff_dvd.mpr (hdiv p hp)).trans
        (Nat.modEq_zero_iff_dvd.mpr (hdiv r hr)).symm
      have hu' := Nat.ModEq.add_right_cancel' 1 heq
      have ht : p-X ≡ r-X [MOD q] :=
        hu'.sub hu.le hv.le (Nat.ModEq.refl X)
      change (p-X)/q = (r-X)/q at he
      have hd : p-X = r-X := by
        rw [← Nat.div_add_mod (p-X) q, ← Nat.div_add_mod (r-X) q, he, show (p-X)%q = (r-X)%q from ht]
      omega
  omega

/-- Prime choices can keep all the stated labels without a single divisibility.
    Edge i runs upwards from position i to i+1. -/
theorem approximate {M Q s : ℕ} (hm : 0 < M) (T W a : ℕ → ℕ)
    (ht : ∀ i ≤ s, M < T i ∧ T i + W i < M^2)
    (hb : (T 0).Prime) (he : ∀ i < s, T (i+1) + 1 = a i * T i)
    (S : ℕ → Finset ℕ)
    (supply : ∀ i < s, W (i+1)/M+1 < (S (i+1)).card)
    (terms : ∀ i < s, ∀ p ∈ S (i+1),
      p.Prime ∧ T (i+1) < p ∧ p ≤ T (i+1)+W (i+1) ∧ p ≡ T (i+1) [MOD Q]) :
    ∃ P : ℕ → ℕ, P 0 = T 0 ∧
      (∀ i ≤ s, (P i).Prime ∧ M < P i ∧ P i < M^2 ∧ P i ≡ T i [MOD Q] ∧
        T i ≤ P i ∧ P i ≤ T i + W i) ∧
      ∀ i < s, P (i+1) + 1 ≡ a i * P i [MOD Q] ∧ ¬ P i ∣ P (i+1) + 1 := by
  induction s with
  | zero =>
    refine ⟨T,rfl,?_,fun i hi => by omega⟩
    intro i hi
    have := ht i hi
    have : i = 0 := by omega
    subst i
    exact ⟨hb,(ht 0 le_rfl).1,by omega,Nat.ModEq.refl _,le_rfl,by omega⟩
  | succ s ih =>
    obtain ⟨P,hP,hval,hstep⟩ := ih (fun i hi => ht i (by omega))
      (fun i hi => he i (by omega)) (fun i hi => supply i (by omega))
      (fun i hi => terms i (by omega))
    have hz := terms s (by omega)
    obtain ⟨p,hp,havoid⟩ := avoid_multiple (X := T (s+1)) (S (s+1)) hm
      (hval s le_rfl).2.1 (fun r hr => ⟨(hz r hr).2.1,(hz r hr).2.2.1⟩)
      (supply s (by omega))
    obtain ⟨hprime,hlo,hhi,hres⟩ := hz p hp
    let V := fun i : ℕ => if i = s+1 then p else P i
    have hv (i : ℕ) (hi : i ≤ s) : V i = P i := by
      unfold V; rw [ite_eq_right (by omega)]
    have hv' : V (s+1) = p := by simp [V]
    refine ⟨V,(hv 0 (by omega)).trans hP,?_,?_⟩
    · intro i hi
      rcases hi.eq_or_lt with rfl | h
      · rw [hv']
        have hu := ht (s+1) le_rfl
        exact ⟨hprime,by omega,by omega,hres,hlo.le,hhi⟩
      · rw [hv i (by omega)]
        exact hval i (by omega)
    · intro i hi
      by_cases h : i = s
      · subst i
        rw [hv',hv s le_rfl]
        refine ⟨(hres.add_right 1).trans ?_,havoid⟩
        rw [he s (by omega)]
        exact ((hval s le_rfl).2.2.2.1.mul_left _).symm
      · rw [hv i (by omega),hv (i+1) (by omega)]
        exact hstep i (by omega)

theorem exact_at_resolution {x y a Q : ℕ} (h : x+1 ≡ a*y [MOD Q])
    (hl : a*y < x+1+Q) (hu : x+1 < a*y+Q) : x+1 = a*y := by
  rcases lt_trichotomy (x+1) (a*y) with he|he|he
  · have := Nat.le_of_dvd (by omega : 0 < a*y-(x+1)) ((Nat.modEq_iff_dvd' he.le).mp h)
    omega
  · exact he
  · have := Nat.le_of_dvd (by omega : 0 < x+1-a*y) ((Nat.modEq_iff_dvd' he.le).mp h.symm)
    omega

#print axioms packet_bound
#print axioms approximate
#print axioms exact_at_resolution
end OrbitChain.Resolution
