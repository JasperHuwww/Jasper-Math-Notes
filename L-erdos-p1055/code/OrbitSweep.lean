import OrbitReset
import Mathlib.Data.Nat.ChineseRemainder

/- The terminal run forces congruences at all moduli with a full
   orbit under doubling on their nonzero residues. -/
namespace OrbitChain.Contact

abbrev Sweep (p : ℕ) : Prop :=
  ∀ r : Fin p, r.val ≠ 0 → ∃ j : Fin (p-1), p ∣ 1 + 2^j.val * r.val

theorem sweep_dvd {p b L : ℕ} (hp : 1 < p) (hpb : p < b)
    (hs : Sweep p) (hl : p ≤ L+2)
    (h : ∀ j ≤ L, (1 + 2^j * (b-1)).Prime) : p ∣ b-1 := by
  by_contra hn
  obtain ⟨j,hj⟩ := hs ⟨(b-1)%p,Nat.mod_lt _ (by omega)⟩
    (fun h => hn (Nat.dvd_iff_mod_eq_zero.mpr h))
  have hd : p ∣ 1 + 2^j.val * (b-1) := Nat.modEq_zero_iff_dvd.mp
    ((((Nat.mod_modEq (b-1) p).mul_left (2^j.val)).add_left 1).symm.trans
      (Nat.modEq_zero_iff_dvd.mpr hj))
  have hu := Nat.le_mul_of_pos_left (b-1) (Nat.two_pow_pos j.val)
  rcases (h _ (show j.val ≤ L by omega)).eq_one_or_self_of_dvd _ hd with h'|h' <;> omega

theorem sweep_product {b L : ℕ} (S : Finset ℕ)
    (hs : ∀ p ∈ S, p.Prime ∧ p < b ∧ p ≤ L+2 ∧ Sweep p)
    (h : ∀ j ≤ L, (1 + 2^j * (b-1)).Prime) :
    (∏ p ∈ S, p) ∣ b-1 := by
  induction S using Finset.induction_on with
  | empty => simp
  | @insert p S hn ih =>
    rw [Finset.prod_insert hn]
    obtain ⟨hp,hpb,hl,hsp⟩ := hs p (Finset.mem_insert_self _ _)
    have hS (q : ℕ) (hq : q ∈ S) := hs q (Finset.mem_insert_of_mem hq)
    have hc : p.Coprime (∏ q ∈ S, q) := Nat.Coprime.prod_right fun q hq =>
      (Nat.coprime_primes hp (hS q hq).1).mpr (by rintro rfl; contradiction)
    exact hc.mul_dvd_of_dvd_of_dvd (sweep_dvd hp.one_lt hpb hsp hl h) (ih hS)

/- Certificate with eight primes. The factor 2 uses j = 0. -/
set_option maxHeartbeats 3000000 in
theorem terminal35 {b L : ℕ} (hpb : 37 < b) (hl : 35 ≤ L)
    (h : ∀ j ≤ L, (1 + 2^j * (b-1)).Prime) : 87460230 ∣ b-1 := by
  let S : Finset ℕ := {2,3,5,11,13,19,29,37}
  have hs : ∀ p ∈ S, p.Prime ∧ p < b ∧ p ≤ L+2 ∧ Sweep p := by
    intro p hp
    simp only [S, Finset.mem_insert, Finset.mem_singleton] at hp
    rcases hp with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;>
      exact ⟨by decide +kernel,by omega,by omega,by decide +kernel⟩
  have he : (∏ p ∈ S, p) = 87460230 := by decide +kernel
  rw [← he]
  exact sweep_product S hs h

/-- This yields the original conclusion, with no projection or sum assumptions. -/
theorem cover_of_budget {w m M s D A b : ℕ} {t : ℕ → ℕ}
    (hm : 37 ≤ M) (hlim : M ≤ 2^m) (hsize : 2^s*D < M)
    (hA : A < D) (hb : b.Prime) (hbM : M < b)
    (hbound : D*b < M^2+M) (htop : D*b-A < M^2)
    (hmargin : m + (∑ i ∈ Finset.range s, t i) + w * 34 ≤ (w+2)*s)
    (hres : ¬ 87460230 ∣ b-1) :
    let X := fun i : ℕ => (fun x => x - Nat.gcd D x)^[i] A
    let R := (Finset.Iic s).image X
    let c := fun i : ℕ => Nat.gcd D (X (i+1)) / Nat.gcd D (X i)
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    (∀ i < s, Pays w (t i) (c i)) → Covered D M b R := by
  intro X R c hend hcard hnest hpay
  by_contra miss
  obtain ⟨hcost,hprime,_⟩ := missed_budget (by omega : 7 ≤ M) hlim hsize hA hb hbM
    hbound htop hend hcard hnest hpay miss
  apply hres
  apply terminal35 (hm.trans_lt hbM) _ hprime
  change 35 ≤ run c s
  by_contra! h
  have hx := Nat.mul_le_mul_left w (show run c s ≤ 34 from by omega)
  change (w+2)*s < m + (∑ i ∈ Finset.range s, t i) + w * run c s at hcost
  omega

/-- A concrete class of arbitrary mixed words, with no bound on
    the number of occurrences of 6 or 12 except via the global budget. -/
def shortfall (x : ℕ) : ℕ := if x = 6 then 2 else if x = 12 then 1 else 0

theorem k1_family {x : ℕ} (he : 2 ∣ x) (h : x = 2 ∨ (3 ∣ x ∧ 6 ≤ x) ∨
    (7 ∣ x ∧ 128 ≤ x) ∨ (5 ∣ x ∧ 1024 ≤ x)) : Pays 3 (shortfall x) x := by
  rcases h with h|⟨hd,hx⟩|⟨hd,hx⟩|⟨hd,hx⟩
  · exact Or.inl h
  · refine Or.inr ⟨1,fun hc => ?_,?_⟩
    · exact (by decide : ¬ Nat.Coprime 3 (2^(1+1)-1)) (hc.of_dvd_left hd)
    · by_cases h6 : x = 6
      · subst x; decide
      by_cases h12 : x = 12
      · subst x; decide
      have hh : 16 ≤ x := by omega
      simp only [shortfall, ite_eq_right h6, ite_eq_right h12, pow_zero, mul_one]
      omega
  · refine Or.inr ⟨2,fun hc => ?_,?_⟩
    · exact (by decide : ¬ Nat.Coprime 7 (2^(2+1)-1)) (hc.of_dvd_left hd)
    · exact hx.trans (Nat.le_mul_of_pos_right x (Nat.two_pow_pos _))
  · refine Or.inr ⟨3,fun hc => ?_,?_⟩
    · exact (by decide : ¬ Nat.Coprime 5 (2^(3+1)-1)) (hc.of_dvd_left hd)
    · exact hx.trans (Nat.le_mul_of_pos_right x (Nat.two_pow_pos _))

#print axioms k1_family
#print axioms sweep_product
#print axioms terminal35
#print axioms cover_of_budget
end OrbitChain.Contact
