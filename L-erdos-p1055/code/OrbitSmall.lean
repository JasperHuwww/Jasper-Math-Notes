import Mathlib.Data.Nat.Prime.Basic

/- Finite residue sieve for descending prime paths. Terms are indexed from the
   largest prime, so u(i)+1 = a(i)*u(i+1). The finite checks run in the kernel.
   This theorem is restricted to the alphabet {2,4,6}. -/

namespace OrbitChain.Small

-- B p records forbidden residues of the negative starting term modulo p.
def mark (B : ℕ → ℕ) (c p : ℕ) : ℕ := B p ||| (2 ^ (c % p))

def full (B : ℕ → ℕ) : Bool :=
  B 5 == 31 || B 7 == 127 || B 11 == 2047 || B 13 == 8191 ||
  B 17 == 131071 || B 19 == 524287

-- At a residue-1 term modulo 3, the next ratio is 2 or 4.
-- At a residue-2 term it must be 6, after which both residues are possible.
def survives : ℕ → ℕ → ℕ → ℕ → (ℕ → ℕ) → Bool
  | 0, _, _, _, _ => true
  | n+1, r, d, c, B =>
    let B' := mark B (c+d)
    if full B' then false
    else if r == 1 then
      survives n 1 (d*2) (c+d) B' || survives n 2 (d*4) (c+d) B'
    else
      survives n 1 (d*6) (c+d) B' || survives n 2 (d*6) (c+d) B'

def initial : ℕ → ℕ := fun _ => 1

set_option maxHeartbeats 2400000 in
theorem no_four : survives 47 2 4 1 (mark initial 1) = false := by decide +kernel

set_option maxHeartbeats 2400000 in
theorem no_six : survives 51 2 1 0 initial = false := by decide +kernel


def Safe (T : ℕ) (B : ℕ → ℕ) : Prop :=
  ∀ p : ℕ, p.Prime → 5 ≤ p → p ≤ 19 →
    ∃ r : ℕ, r < p ∧ p ∣ T+r ∧ (B p).testBit r = false

theorem safe_initial {T : ℕ} (ht : T.Prime) (hl : 19 < T) : Safe T initial := by
  intro p h hp hq
  have hn : T % p ≠ 0 := by
    intro he
    have := (Nat.prime_dvd_prime_iff_eq h ht).mp (Nat.dvd_iff_mod_eq_zero.mpr he)
    omega
  have := Nat.mod_lt T h.pos
  refine ⟨p - T%p, by omega, ?_, ?_⟩
  · rw [Nat.dvd_iff_mod_eq_zero, ← Nat.mod_add_mod, Nat.add_sub_of_le this.le, Nat.mod_self]
  · change ((2:ℕ)^0).testBit _ = false
    rw [Nat.testBit_two_pow, decide_eq_false_iff_not]
    omega

theorem safe_mark {T d u c : ℕ} {B : ℕ → ℕ}
    (hs : Safe T B) (hd : ∀ p : ℕ, p.Prime → 5 ≤ p → p ≤ 19 → ¬ p ∣ d)
    (hu : u.Prime) (hl : 19 < u) (he : T+c = d*u) : Safe T (mark B c) := by
  intro p h hp hq
  obtain ⟨r, hr, hdiv, hb⟩ := hs p h hp hq
  have hnr : c%p ≠ r := by
    intro heq
    have hpc : p ∣ T+c := by
      rw [Nat.dvd_iff_mod_eq_zero, ← Nat.add_mod_mod, heq]
      exact Nat.dvd_iff_mod_eq_zero.mp hdiv
    rw [he] at hpc
    have := (Nat.prime_dvd_prime_iff_eq h hu).mp ((h.dvd_mul.mp hpc).resolve_left (hd p h hp hq))
    omega
  exact ⟨r, hr, hdiv, by simp [mark, Nat.testBit_or, hb, hnr]⟩

theorem safe_open {T : ℕ} {B : ℕ → ℕ} (hs : Safe T B) : full B = false := by
  have h (p : ℕ) (hp : p.Prime) (h1 : 5 ≤ p) (h2 : p ≤ 19) : B p ≠ 2^p-1 := by
    obtain ⟨r, hr, _, hfalse⟩ := hs p hp h1 h2
    intro he
    rw [he, Nat.testBit_two_pow_sub_one, decide_eq_true hr] at hfalse
    contradiction
  simp only [full, Bool.or_eq_false_iff, beq_eq_false_iff_ne]
  exact ⟨⟨⟨⟨⟨h 5 (by decide) (by decide) (by decide), h 7 (by decide) (by decide) (by decide)⟩,
    h 11 (by decide) (by decide) (by decide)⟩, h 13 (by decide) (by decide) (by decide)⟩,
    h 17 (by decide) (by decide) (by decide)⟩, h 19 (by decide) (by decide) (by decide)⟩

def Terms (u a : ℕ → ℕ) (s : ℕ) : Prop :=
  (∀ i ≤ s, (u i).Prime ∧ 19 < u i) ∧
  ∀ i < s, (a i = 2 ∨ a i = 4 ∨ a i = 6) ∧ u i + 1 = a i * u (i+1)

theorem mod3 {x : ℕ} (h : x.Prime ∧ 19 < x) : x % 3 = 1 ∨ x % 3 = 2 := by
  have hn : ¬ 3 ∣ x := by
    intro hd
    have := (Nat.prime_dvd_prime_iff_eq Nat.prime_three h.1).mp hd
    omega
  omega

-- At depth i the invariant is u(0)+c = d*u(i). All factors of d are 2 and 3.
theorem extend {u a : ℕ → ℕ} {s : ℕ} (h : Terms u a s) (n i d c : ℕ)
    (B : ℕ → ℕ) (hi : i+n ≤ s)
    (hd : ∀ p : ℕ, p.Prime → 5 ≤ p → p ≤ 19 → ¬ p ∣ d)
    (he : u 0 + c = d * u i) (hs : Safe (u 0) B) :
    survives n (u i % 3) d c B = true := by
  induction n generalizing i d c B with
  | zero => rfl
  | succ n ih =>
    obtain ⟨ha, heq⟩ := h.2 i (by omega)
    have hnext : u 0 + (c+d) = d*a i*u (i+1) := by
      rw [← Nat.add_assoc, Nat.mul_assoc, ← heq, Nat.mul_add, Nat.mul_one, ← he]
    have hd' (p : ℕ) (hp : p.Prime) (h1 : 5 ≤ p) (h2 : p ≤ 19) : ¬p ∣ d*a i := by
      intro hx
      have hh := (hp.dvd_mul.mp hx).resolve_left (hd p hp h1 h2)
      have := Nat.le_of_dvd (show 0 < a i by omega) hh
      have h6 : p ≠ 6 := by rintro rfl; exact (by decide : ¬ Nat.Prime 6) hp
      have : p = 5 := by omega
      subst p
      omega
    have hn := h.1 (i+1) (by omega)
    have hs' := safe_mark hs hd' hn.1 hn.2 hnext
    have ht := ih (i+1) (d*a i) (c+d) (mark B (c+d)) (by omega) hd' hnext hs'
    have h1 := mod3 (h.1 i (by omega))
    have h2 := mod3 hn
    rw [survives, safe_open hs']
    rcases ha with ha|ha|ha <;> rw [ha] at heq ht
    · rw [show u (i+1)%3 = 1 by omega] at ht
      simp [show u i % 3 = 1 by omega, ht]
    · rw [show u (i+1)%3 = 2 by omega] at ht
      simp [show u i % 3 = 1 by omega, ht]
    · rcases h2 with h2|h2 <;> rw [h2] at ht <;> simp [show u i % 3 = 2 by omega, ht]

theorem head_two {u a : ℕ → ℕ} {s : ℕ} (h : Terms u a s) (hl : 48 ≤ s)
    (hr : 51 ≤ s ∨ u 0 % 3 = 1) :
    a 0 = 2 := by
  obtain ⟨ha, he⟩ := h.2 0 (by omega)
  have hi := h.1 0 (by omega)
  have hs := safe_initial hi.1 hi.2
  have hn := h.1 1 (by omega)
  have h0 := mod3 hi
  have h1 := mod3 hn
  change u 0+1 = a 0 * u 1 at he
  rcases ha with ha|ha|ha
  · exact ha
  · rw [ha] at he
    have hd (p : ℕ) (_ : p.Prime) (hp : 5 ≤ p) (_ : p ≤ 19) : ¬ p ∣ 4 :=
      fun hd => by have := Nat.le_of_dvd (by decide : 0 < 4) hd; omega
    have hh := extend h 47 1 4 1 (mark initial 1) (by omega) hd he
      (safe_mark hs hd hn.1 hn.2 he)
    rw [show u 1 % 3 = 2 by omega, no_four] at hh
    contradiction
  · rw [ha] at he
    have hh := extend h 51 0 1 0 initial (by omega)
      (fun p hp _ _ => hp.not_dvd_one) (by simp) hs
    rw [show u 0 % 3 = 2 by omega, no_six] at hh
    contradiction


theorem after_double {x y : ℕ} (h : x.Prime ∧ 19 < x) (h' : y.Prime ∧ 19 < y)
    (he : x+1=2*y) : y%3=1 := by
  have hh := congrArg (· % 3) he
  rw [Nat.add_mod, Nat.mul_mod] at hh
  rcases mod3 h with h | h <;> rcases mod3 h' with hy | hy <;> omega

-- After two doubles, 224 cannot extend to five edges. Only 3 and 5 are needed.
theorem next_two {u a : ℕ → ℕ} {s : ℕ} (h : Terms u a s) (i : ℕ) (hi : i+5 ≤ s)
    (h0 : a i = 2) (h1 : a (i+1) = 2) : a (i+2) = 2 := by
  have he := (h.2 i (by omega)).2
  have hf := (h.2 (i+1) (by omega)).2
  rw [h0] at he
  rw [h1] at hf
  obtain ⟨ha, hg⟩ := h.2 (i+2) (by omega)
  have hx := after_double (h.1 _ (by omega)) (h.1 _ (by omega)) hf
  change u (i+2)%3 = 1 at hx
  rcases ha with ha|ha|ha
  · exact ha
  · rw [ha] at hg
    have ht : Terms (fun j => u (i+j)) (fun j => a (i+j)) 5 := by
      exact ⟨fun j hj => h.1 _ (by omega), fun j hj => h.2 _ (by omega)⟩
    have hs := safe_initial (h.1 i (by omega)).1 (h.1 i (by omega)).2
    have hd {p : ℕ} (hp : p.Prime) (hp' : 5 ≤ p) (e : ℕ) : ¬ p ∣ 2^e := by
      intro hx
      have := Nat.le_of_dvd (by decide : 0 < 2) (hp.dvd_of_dvd_pow hx)
      omega
    have hd' (e p : ℕ) (hp : p.Prime) (hp' : 5 ≤ p) (_ : p ≤ 19) := hd hp hp' e
    have hsafe {d c j : ℕ} {B : ℕ → ℕ} (hj : j ≤ s) (hB : Safe (u i) B)
        (hd : ∀ p : ℕ, p.Prime → 5 ≤ p → p ≤ 19 → ¬ p ∣ d)
        (he : u i + c = d*u j) := safe_mark hB hd (h.1 j hj).1 (h.1 j hj).2 he
    have he2 : u i + 3 = 4 * u (i+2) := by change u (i+1) + 1 = 2*u (i+2) at hf; omega
    change u (i+2)+1 = 4*u (i+3) at hg
    have he3 : u i + 7 = 16 * u (i+3) := by omega
    have hs1 := hsafe (by omega) hs (hd' 1) he
    have hs2 := hsafe (by omega) hs1 (hd' 2) he2
    have hs3 := hsafe (by omega) hs2 (hd' 4) he3
    have ht' := extend ht 2 3 16 7 _ (by decide) (hd' 4) he3 hs3
    change survives 2 (u (i+3)%3) 16 7 (mark (mark (mark initial 1) 3) 7) = true at ht'
    have hmod := congrArg (· % 3) hg
    rw [Nat.add_mod, Nat.mul_mod] at hmod
    have h3 := mod3 (h.1 (i+3) (by omega))
    rw [show u (i+3)%3=2 by omega] at ht'
    exact False.elim ((by decide : ¬survives 2 2 16 7 (mark (mark (mark initial 1) 3) 7) = true) ht')
  · rw [ha] at hg
    have hy : 3 ∣ u (i+2)+1 := by rw [hg]; exact dvd_mul_of_dvd_left (by decide) _
    omega

theorem rigid {u a : ℕ → ℕ} {s : ℕ} (h : Terms u a s) (hl : 51 ≤ s) :
    ∀ i : ℕ, i+3 ≤ s → a i = 2 := by
  have ha := head_two h (by omega) (.inl hl)
  have hb : a 1 = 2 := by
    have ht : Terms (fun i => u (1+i)) (fun i => a (1+i)) (s-1) := by
      exact ⟨fun i hi => h.1 _ (by omega), fun i hi => h.2 _ (by omega)⟩
    have hh := (h.2 0 (by omega)).2
    rw [ha] at hh
    exact head_two ht (by omega) (.inr (after_double (h.1 0 (by omega)) (h.1 1 (by omega)) hh))
  intro i
  induction i using Nat.strong_induction_on with
  | ind i ih =>
    intro hi
    match i with
    | 0 => exact ha
    | 1 => exact hb
    | k+2 => exact next_two h k hi (ih k (by omega) (by omega)) (ih (k+1) (by omega) (by omega))

#print axioms rigid

end OrbitChain.Small
